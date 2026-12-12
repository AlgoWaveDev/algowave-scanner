# -*- coding: utf-8 -*-
"""دریافت OHLCV از ccxt و MT5. خروجی: DataFrame با ستون‌های time, open, high, low, close, volume."""
import logging
import threading
from datetime import timezone

import pandas as pd

import config

log = logging.getLogger("data")

COLUMNS = ["time", "open", "high", "low", "close", "volume"]
_ccxt_tf = {"1m": "1m", "5m": "5m", "15m": "15m", "1h": "1h", "4h": "4h", "1D": "1d"}

_exchange = None
_exchange_lock = threading.Lock()
_mt5 = None
_mt5_ready = False


class DataError(Exception):
    """خطای قابل‌فهم دریافت داده (بدون کرش کردن برنامه)."""


def source_name(symbol):
    if symbol in config.CRYPTO_SYMBOLS:
        return "ccxt:" + config.EXCHANGE_ID
    return "mt5"


# ---------------- MT5 ----------------
def init_mt5():
    """MT5 را راه‌اندازی می‌کند. در صورت نبود یا باز نبودن، False برمی‌گرداند و برنامه ادامه می‌دهد."""
    global _mt5, _mt5_ready
    if not config.ENABLE_MT5:
        log.info("MT5 غیرفعال است (ENABLE_MT5=0).")
        return False
    try:
        import MetaTrader5 as mt5
    except Exception as e:
        log.warning("ماژول MetaTrader5 در دسترس نیست (%s). نمادهای MT5 کار نخواهند کرد.", e)
        return False
    try:
        if not mt5.initialize():
            log.warning("MT5 راه‌اندازی نشد (ترمینال باز نیست؟): %s", mt5.last_error())
            return False
    except Exception as e:
        log.warning("خطا در راه‌اندازی MT5: %s", e)
        return False
    _mt5 = mt5
    _mt5_ready = True
    log.info("MT5 متصل شد.")
    return True


def shutdown_mt5():
    global _mt5_ready
    if _mt5 is not None and _mt5_ready:
        try:
            _mt5.shutdown()
            log.info("MT5 بسته شد.")
        except Exception as e:
            log.warning("خطا در بستن MT5: %s", e)
    _mt5_ready = False


def _mt5_timeframe(base):
    m = _mt5
    table = {"1m": m.TIMEFRAME_M1, "5m": m.TIMEFRAME_M5, "15m": m.TIMEFRAME_M15,
             "1h": m.TIMEFRAME_H1, "4h": m.TIMEFRAME_H4, "1D": m.TIMEFRAME_D1}
    if base not in table:
        raise DataError("تایم‌فریم پایه %s در MT5 پشتیبانی نمی‌شود." % base)
    return table[base]


def _fetch_mt5(symbol, base, count):
    if not _mt5_ready:
        raise DataError("MT5 در دسترس نیست (ترمینال باز نیست یا نصب نیست)؛ نماد %s رد شد." % symbol)
    if not _mt5.symbol_select(symbol, True):
        raise DataError("نماد %s در MT5 پیدا نشد (نام نماد بروکر را در config بررسی کنید)." % symbol)
    rates = _mt5.copy_rates_from_pos(symbol, _mt5_timeframe(base), 0, count)
    if rates is None or len(rates) == 0:
        raise DataError("MT5 برای %s/%s داده‌ای نداد: %s" % (symbol, base, _mt5.last_error()))
    df = pd.DataFrame(rates)
    df["time"] = pd.to_datetime(df["time"], unit="s")
    df["volume"] = df["tick_volume"]
    return df[COLUMNS]


# ---------------- ccxt ----------------
def _get_exchange():
    global _exchange
    with _exchange_lock:
        if _exchange is None:
            try:
                import ccxt
            except Exception as e:
                raise DataError("ماژول ccxt نصب نیست (pip install ccxt): %s" % e)
            cls = getattr(ccxt, config.EXCHANGE_ID, None)
            if cls is None:
                raise DataError("صرافی %s در ccxt وجود ندارد." % config.EXCHANGE_ID)
            _exchange = cls({"enableRateLimit": True})
        return _exchange


def close_exchange():
    global _exchange
    with _exchange_lock:
        if _exchange is not None:
            try:
                if hasattr(_exchange, "close"):
                    _exchange.close()
            except Exception as e:
                log.warning("خطا در بستن ccxt: %s", e)
            _exchange = None


def _fetch_ccxt(symbol, base, count):
    ex = _get_exchange()
    tf = _ccxt_tf.get(base)
    if tf is None or (getattr(ex, "timeframes", None) and tf not in ex.timeframes):
        raise DataError("صرافی %s تایم‌فریم %s را پشتیبانی نمی‌کند." % (config.EXCHANGE_ID, base))
    try:
        raw = ex.fetch_ohlcv(symbol, timeframe=tf, limit=count)
    except Exception as e:
        raise DataError("دریافت %s/%s از %s ناموفق بود: %s" % (symbol, base, config.EXCHANGE_ID, e))
    if not raw:
        raise DataError("صرافی برای %s/%s داده‌ای نداد." % (symbol, base))
    df = pd.DataFrame(raw, columns=COLUMNS)
    df["time"] = pd.to_datetime(df["time"], unit="ms")
    return df


# ---------------- تجمیع ----------------
def _aggregate(df, group):
    """تجمیع کندل‌های روزانه به گروه‌های group روزه، با مبدأ ثابت epoch تا کندل‌ها پایدار بمانند."""
    s = df.set_index("time")
    agg = s.resample("%dD" % group, origin="epoch").agg(
        {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"})
    agg = agg.dropna(subset=["open", "close"]).reset_index()
    return agg[COLUMNS]


def get_ohlcv(symbol, timeframe, limit=None):
    """آخرین کندل ممکن است هنوز در حال تشکیل باشد؛ indicators.py آن را حذف می‌کند."""
    if timeframe not in config.TIMEFRAMES:
        raise DataError("تایم‌فریم نامعتبر: %s. مجاز: %s" % (timeframe, ", ".join(config.TIMEFRAMES)))
    if symbol not in config.ALL_SYMBOLS:
        raise DataError("نماد نامعتبر: %s" % symbol)
    spec = config.TIMEFRAMES[timeframe]
    group = spec["group"]
    count = (limit or config.CANDLES) * group
    fetch = _fetch_ccxt if symbol in config.CRYPTO_SYMBOLS else _fetch_mt5
    df = fetch(symbol, spec["base"], count)
    df = df.drop_duplicates("time").sort_values("time").reset_index(drop=True)
    if group > 1:
        df = _aggregate(df, group)
    return df

# -*- coding: utf-8 -*-
"""RSI (Wilder) و MACD روی کندل‌های بسته‌شده."""
import pandas as pd

import config


def rsi(close, period):
    delta = close.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.ewm(alpha=1.0 / period, adjust=False, min_periods=period).mean()
    avg_loss = loss.ewm(alpha=1.0 / period, adjust=False, min_periods=period).mean()
    rs = avg_gain / avg_loss.replace(0, float("nan"))
    out = 100 - 100 / (1 + rs)
    out = out.where(avg_loss != 0, 100.0)
    return out


def macd(close, fast, slow, signal):
    line = close.ewm(span=fast, adjust=False).mean() - close.ewm(span=slow, adjust=False).mean()
    sig = line.ewm(span=signal, adjust=False).mean()
    return line, sig, line - sig


def prepare(df):
    """آخرین کندل (در حال تشکیل) را حذف و اندیکاتورها را اضافه می‌کند."""
    closed = df.iloc[:-1].reset_index(drop=True).copy()
    if len(closed) < config.MIN_CANDLES:
        raise ValueError("کندل بسته‌شده کافی نیست: %d از %d" % (len(closed), config.MIN_CANDLES))
    closed["rsi"] = rsi(closed["close"], config.RSI_PERIOD)
    closed["macd"], closed["signal"], closed["hist"] = macd(
        closed["close"], config.MACD_FAST, config.MACD_SLOW, config.MACD_SIGNAL)
    return closed.dropna().reset_index(drop=True)

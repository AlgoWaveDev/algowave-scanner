# -*- coding: utf-8 -*-
"""نقطه ورود: python main.py"""
import logging
import signal
import sys
import threading
import time

import config
import data_provider
import i18n
import indicators
from bot_engine import BotEngine, POLL_TIMEOUT
from divergence import DivergenceTracker

log = logging.getLogger("main")
stop_event = threading.Event()


def monitor_loop(engine):
    log.info("ترد پایش شروع شد (هر %d ثانیه).", config.MONITOR_INTERVAL)
    trackers = {}   # (chat, symbol, tf, mode) -> DivergenceTracker
    cycle = 0
    while not stop_event.is_set():
        cycle += 1
        jobs = engine.snapshot_jobs()
        groups = {}
        for cid, sym, tf, mode in jobs:
            groups.setdefault((sym, tf), []).append((cid, mode))
        live = {(cid, s, t, m) for cid, s, t, m in jobs}
        for k in [k for k in trackers if k not in live]:
            del trackers[k]           # انتخاب حذف شده؛ وضعیت ریست شود

        log.info("چرخه %d: %d ترکیب نماد/تایم‌فریم برای %d اشتراک", cycle, len(groups), len(jobs))
        for (sym, tf), subs in groups.items():
            if stop_event.is_set():
                break
            src = data_provider.source_name(sym)
            log.info("بررسی %s | %s | منبع: %s | کاربران: %d", sym, tf, src, len(subs))
            try:
                raw = data_provider.get_ohlcv(sym, tf)
                frame = indicators.prepare(raw)
            except data_provider.DataError as e:
                log.warning("%s | %s | %s: %s", sym, tf, src, e)
                continue
            except Exception:
                log.exception("خطای غیرمنتظره در %s | %s", sym, tf)
                continue
            for cid, mode in subs:
                tr = trackers.setdefault((cid, sym, tf, mode), DivergenceTracker())
                try:
                    for sig in tr.update(frame, mode, sym, tf):
                        log.info("هشدار ارسال شد: %s -> chat %s", sig.key, cid)
                        engine.send(cid, i18n.render_signal(engine.lang(cid), sig.info))
                except Exception:
                    log.exception("خطا در تحلیل %s | %s | %s", sym, tf, mode)
        stop_event.wait(config.MONITOR_INTERVAL)
    log.info("ترد پایش متوقف شد.")


def main():
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(levelname)s [%(name)s] %(message)s")
    if not config.BOT_TOKEN or config.BOT_TOKEN == "PUT_YOUR_BOT_TOKEN_HERE":
        log.error("BOT_TOKEN تنظیم نشده است (متغیر محیطی یا config.py).")
        sys.exit(1)

    signal.signal(signal.SIGTERM, lambda *_: stop_event.set())
    data_provider.init_mt5()          # بدون کرش اگر MT5 نباشد
    engine = BotEngine(config.BOT_TOKEN, stop_event)
    threads = [
        threading.Thread(target=engine.run, name="telegram", daemon=True),
        threading.Thread(target=monitor_loop, args=(engine,), name="monitor", daemon=True),
    ]
    for t in threads:
        t.start()
    log.info("سیستم اجرا شد. برای خروج Ctrl+C بزنید.")
    try:
        while not stop_event.is_set():
            time.sleep(0.5)
    except KeyboardInterrupt:
        log.info("درخواست خروج دریافت شد...")
    finally:
        stop_event.set()
        for t in threads:
            t.join(timeout=POLL_TIMEOUT + 5)
        engine.close()
        data_provider.close_exchange()
        data_provider.shutdown_mt5()
        log.info("همه منابع بسته شد.")


if __name__ == "__main__":
    main()

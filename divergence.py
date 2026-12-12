# -*- coding: utf-8 -*-
"""تشخیص واگرایی RSI (معمولی/مخفی)، تایید MACD و جلوگیری از هشدار تکراری."""
from collections import deque
from dataclasses import dataclass

import config

SEEN_LIMIT = 300


@dataclass(frozen=True)
class Signal:
    key: tuple          # شناسه یکتای رخداد
    info: dict          # داده خام؛ متن در i18n.render_signal به زبان کاربر ساخته می‌شود


# ---------------- پیوت‌ها ----------------
def find_pivots(values, k, kind):
    """kind='low' یا 'high'. اندیس پیوت‌های تاییدشده (k کندل چپ و راست) را برمی‌گرداند."""
    out = []
    n = len(values)
    for i in range(k, n - k):
        v = values[i]
        left = values[i - k:i]
        right = values[i + 1:i + k + 1]
        if kind == "low":
            if all(v < x for x in left) and all(v <= x for x in right):
                out.append(i)
        else:
            if all(v > x for x in left) and all(v >= x for x in right):
                out.append(i)
    return out


def _find_local_rsi_extremum(rsi_v, idx, kind, win=2):
    """بهترین کف یا سقف RSI را در پنجره مجاور اندیس پیوت قیمت پیدا می‌کند."""
    n = len(rsi_v)
    start = max(0, idx - win)
    end = min(n, idx + win + 1)
    window = rsi_v[start:end]
    if len(window) == 0:
        return idx, float(rsi_v[idx])
    if kind == "low":
        rel = int(window.argmin())
    else:
        rel = int(window.argmax())
    abs_idx = start + rel
    return abs_idx, float(rsi_v[abs_idx])


def detect_rsi_divergences(df):
    """لیست دیکشنری واگرایی‌های تازه: direction=bull/bear، subtype=regular/hidden."""
    k = getattr(config, "PIVOT_STRENGTH", 5)
    min_gap = getattr(config, "PIVOT_MIN_GAP", 5)
    max_gap = getattr(config, "PIVOT_MAX_GAP", 80)
    recent_bars = getattr(config, "RECENT_BARS", 5)
    min_rsi_diff = getattr(config, "MIN_RSI_DIFF", 2.0)
    rsi_win = getattr(config, "RSI_PIVOT_WINDOW", 2)

    n = len(df)
    rsi_v = df["rsi"].values
    found = []

    for kind, col in (("low", "low"), ("high", "high")):
        prices = df[col].values
        piv = find_pivots(prices, k, kind)
        if len(piv) < 2:
            continue

        a, b = piv[-2], piv[-1]
        if b < n - 1 - k - recent_bars:
            continue  # قدیمی است
        gap = b - a
        if not (min_gap <= gap <= max_gap):
            continue

        pa, pb = float(prices[a]), float(prices[b])
        if pa == pb:
            continue

        _, ra = _find_local_rsi_extremum(rsi_v, a, kind, win=rsi_win)
        _, rb = _find_local_rsi_extremum(rsi_v, b, kind, win=rsi_win)

        if abs(rb - ra) < min_rsi_diff:
            continue

        direction = subtype = None
        if kind == "low":
            if pb < pa and rb > ra:
                direction, subtype = "bull", "regular"
            elif pb > pa and rb < ra:
                direction, subtype = "bull", "hidden"
        else:
            if pb > pa and rb < ra:
                direction, subtype = "bear", "regular"
            elif pb < pa and rb > ra:
                direction, subtype = "bear", "hidden"

        if direction:
            found.append({
                "direction": direction,
                "subtype": subtype,
                "a": a,
                "b": b,
                "price_a": pa,
                "price_b": pb,
                "rsi_a": ra,
                "rsi_b": rb,
            })
    return found


# ---------------- MACD ----------------
def macd_confirms(df, direction):
    hist = df["hist"].values
    line = df["macd"].values
    sig = df["signal"].values
    m = getattr(config, "MACD_CONFIRM_BARS", 2)
    lookback = getattr(config, "MACD_CROSS_LOOKBACK", 3)
    if len(hist) < max(m, lookback) + 2:
        return False, None

    if direction == "bull":
        rising = all(hist[-i] > hist[-i - 1] for i in range(1, m + 1))
    else:
        rising = all(hist[-i] < hist[-i - 1] for i in range(1, m + 1))

    if rising:
        return True, "hist"

    for i in range(1, lookback + 1):
        prev = line[-i - 1] - sig[-i - 1]
        cur = line[-i] - sig[-i]
        if direction == "bull" and prev <= 0 < cur:
            return True, "cross"
        if direction == "bear" and prev >= 0 > cur:
            return True, "cross"
    return False, None


def detect_macd_cross(df):
    """کراس MACD/Signal روی آخرین کندل بسته‌شده."""
    if len(df) < 2:
        return None
    prev = df["macd"].iloc[-2] - df["signal"].iloc[-2]
    cur = df["macd"].iloc[-1] - df["signal"].iloc[-1]
    if prev <= 0 < cur:
        return "bull"
    if prev >= 0 > cur:
        return "bear"
    return None


class DivergenceTracker:
    """برای هر (کاربر، نماد، تایم‌فریم، حالت) یک نمونه. هر رخداد فقط یک‌بار گزارش می‌شود."""

    def __init__(self):
        self._seen = set()
        self._order = deque()
        self._primed = False

    def _mark(self, key):
        if key in self._seen:
            return False
        self._seen.add(key)
        self._order.append(key)
        while len(self._order) > SEEN_LIMIT:
            self._seen.discard(self._order.popleft())
        return True

    def update(self, df, mode, symbol, tf):
        """df خروجی indicators.prepare است. لیست Signalهای جدید را برمی‌گرداند.
        در اولین فراخوانی رخدادهای موجود بی‌صدا ثبت می‌شوند."""
        cands = []
        times = df["time"]
        base = {"symbol": symbol, "tf": tf}

        if mode in (config.MODE_RSI, config.MODE_COMBO):
            for d in detect_rsi_divergences(df):
                info = dict(
                    base,
                    kind="rsi",
                    direction=d["direction"],
                    subtype=d["subtype"],
                    price_a=d["price_a"],
                    price_b=d["price_b"],
                    rsi_a=float(d["rsi_a"]),
                    rsi_b=float(d["rsi_b"]),
                    pivot_time=str(times.iloc[d["b"]]),
                    combo=False,
                    confirm=None,
                )
                key = ("rsi", d["direction"], d["subtype"], info["pivot_time"])
                if mode == config.MODE_COMBO:
                    ok, why = macd_confirms(df, d["direction"])
                    if not ok:
                        continue
                    info["combo"] = True
                    info["confirm"] = why
                    key = ("combo",) + key[1:]
                cands.append((key, info))

        if mode == config.MODE_MACD:
            c = detect_macd_cross(df)
            if c:
                info = dict(
                    base,
                    kind="macd",
                    direction=c,
                    close=float(df["close"].iloc[-1]),
                    time=str(times.iloc[-1]),
                )
                cands.append((("macd", c, info["time"]), info))

        new = [Signal(k, i) for k, i in cands if self._mark(k)]
        if not self._primed:
            self._primed = True
            return []
        return new

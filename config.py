# -*- coding: utf-8 -*-
import os

# --- Telegram Settings ---
BOT_TOKEN = os.environ.get(
    "BOT_TOKEN",
    "REPLACE_WITH_YOUR_TELEGRAM_BOT_TOKEN"
)
ADMIN_IDS = []

# --- Crypto Symbols ---
CRYPTO_SYMBOLS = [
    "BTC/USDT",
    "ETH/USDT",
    "BNB/USDT",
    "SOL/USDT",
    "XRP/USDT",
    "TRX/USDT",
    "ADA/USDT",
    "AVAX/USDT",
    "LINK/USDT",
    "DOT/USDT",
]

# --- MetaTrader Symbols ---
MT5_SYMBOLS = [
    "EURUSD",
    "USDJPY",
    "GBPUSD",
    "USDCHF",
    "XAUUSD",
    "XAGUSD",
]

ALL_SYMBOLS = CRYPTO_SYMBOLS + MT5_SYMBOLS

# --- Market Settings ---
EXCHANGE_ID = os.environ.get("EXCHANGE_ID", "kucoin")  # kucoin / binance / bybit
ENABLE_MT5 = os.environ.get("ENABLE_MT5", "1") == "1"
CANDLES = 300
MIN_CANDLES = 80

# --- Timeframes ---
TIMEFRAMES = {
    "1m":  {"base": "1m",  "group": 1},
    "5m":  {"base": "5m",  "group": 1},
    "15m": {"base": "15m", "group": 1},
    "1h":  {"base": "1h",  "group": 1},
    "4h":  {"base": "4h",  "group": 1},
    "1D":  {"base": "1D",  "group": 1},
    "4D":  {"base": "1D",  "group": 4},
}

# --- Market Monitoring ---
MONITOR_INTERVAL = 120

# --- Indicators ---
RSI_PERIOD = 14
MACD_FAST = 12
MACD_SLOW = 26
MACD_SIGNAL = 9

# --- Divergence Settings ---
PIVOT_STRENGTH = 3
PIVOT_MIN_GAP = 5
PIVOT_MAX_GAP = 60
RECENT_BARS = 4
PIVOT_LOOKBACK = 4
RSI_WIN = 4
MIN_RSI_DIFF = 1.0

# --- MACD Confirmation ---
MACD_CONFIRM_BARS = 2
MACD_CROSS_LOOKBACK = 3

# --- Monitoring Modes ---
MODE_RSI = "RSI"
MODE_MACD = "MACD"
MODE_COMBO = "RSI+MACD"
MODES = [MODE_RSI, MODE_MACD, MODE_COMBO]
DEFAULT_MODE = MODE_COMBO

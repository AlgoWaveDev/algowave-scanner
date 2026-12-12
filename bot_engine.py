# -*- coding: utf-8 -*-
"""ربات تلگرام با عضویت اجباری و ذخیره وضعیت در SQLite."""
import json
import logging
import os
import sqlite3
import threading
import requests
import config
import i18n

log = logging.getLogger("bot")
API = "https://api.telegram.org/bot{}/{}"
POLL_TIMEOUT = 25
DB_PATH = os.environ.get("BOT_DB_PATH", "bot_state.db")

class BotEngine:
    def __init__(self, token, stop_event, db_path=DB_PATH):
        self.token = token
        self.stop_event = stop_event
        self.session = requests.Session()
        self.lock = threading.Lock()
        self.db_path = db_path
        self._init_db()
        self.users = {}
        self._load_users()

    def _connect(self):
        conn = sqlite3.connect(self.db_path, check_same_thread=False)
        conn.execute("PRAGMA journal_mode=WAL;")
        return conn

    def _init_db(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    chat_id INTEGER PRIMARY KEY,
                    lang TEXT,
                    symbols_json TEXT NOT NULL,
                    tfs_json TEXT NOT NULL,
                    mode TEXT NOT NULL,
                    stage TEXT
                )
            """)
            conn.commit()

    def _load_users(self):
        with self._connect() as conn:
            rows = conn.execute("SELECT chat_id, lang, symbols_json, tfs_json, mode, stage FROM users").fetchall()
        with self.lock:
            for chat_id, lang, syms_j, tfs_j, mode, stage in rows:
                try:
                    syms = {s for s in json.loads(syms_j) if s in config.ALL_SYMBOLS}
                except Exception:
                    syms = set()
                try:
                    tfs = {x for x in json.loads(tfs_j) if x in config.TIMEFRAMES}
                except Exception:
                    tfs = set()
                valid_mode = mode if mode in config.MODES else config.DEFAULT_MODE
                self.users[int(chat_id)] = {
                    "lang": lang, "symbols": syms, "tfs": tfs,
                    "mode": valid_mode, "stage": stage
                }

    def _save_user_locked(self, chat_id):
        u = self.users.get(chat_id)
        if not u:
            return
        with self._connect() as conn:
            conn.execute("""
                INSERT INTO users (chat_id, lang, symbols_json, tfs_json, mode, stage)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(chat_id) DO UPDATE SET
                    lang = excluded.lang,
                    symbols_json = excluded.symbols_json,
                    tfs_json = excluded.tfs_json,
                    mode = excluded.mode,
                    stage = excluded.stage
            """, (
                int(chat_id), u["lang"],
                json.dumps(sorted(u["symbols"]), ensure_ascii=False),
                json.dumps(sorted(u["tfs"]), ensure_ascii=False),
                u["mode"], u["stage"]
            ))
            conn.commit()

    def api(self, method, **params):
        try:
            r = self.session.post(API.format(self.token, method), json=params, timeout=POLL_TIMEOUT + 10)
            data = r.json()
        except Exception as e:
            log.warning("خطای شبکه در %s: %s", method, e)
            return None
        if not data.get("ok"):
            log.warning("خطای تلگرام در %s: %s", method, data.get("description", data))
            return None
        return data["result"]

    def is_member(self, chat_id):
        if not config.CHANNEL_USERNAME:
            return True
        res = self.api("getChatMember", chat_id=config.CHANNEL_USERNAME, user_id=chat_id)
        if not res:
            return False
        return res.get("status") in ["member", "administrator", "creator"]

    def send(self, chat_id, text, keyboard=None):
        p = {"chat_id": chat_id, "text": text}
        if keyboard is not None:
            p["reply_markup"] = {"keyboard": keyboard, "resize_keyboard": True}
        return self.api("sendMessage", **p)

    def close(self):
        self.session.close()

    def _user(self, chat_id):
        with self.lock:
            is_new = chat_id not in self.users
            u = self.users.setdefault(chat_id, {
                "lang": None, "symbols": set(), "tfs": set(),
                "mode": config.DEFAULT_MODE, "stage": None})
            if is_new:
                self._save_user_locked(chat_id)
            return u

    def lang(self, chat_id):
        return self._user(chat_id)["lang"] or i18n.DEFAULT_LANG

    @staticmethod
    def _grid(items, back, per_row=3):
        rows = [list(items[i:i + per_row]) for i in range(0, len(items), per_row)]
        rows.append([back])
        return rows

    def _main_menu(self, L):
        T = lambda k: i18n.t(L, k)
        return [[T("btn_symbol"), T("btn_tf")], [T("btn_mode"), T("btn_status")],
                [T("btn_stop"), T("btn_lang")]]

    def _lang_menu(self):
        names = [n for _, n in i18n.LANGS]
        return [names[i:i + 3] for i in range(0, len(names), 3)]

    def status_text(self, chat_id):
        u = self._user(chat_id)
        L = self.lang(chat_id)
        with self.lock:
            syms = ", ".join(s for s in config.ALL_SYMBOLS if s in u["symbols"]) or "-"
            tfs = ", ".join(x for x in config.TIMEFRAMES if x in u["tfs"]) or "-"
            active = bool(u["symbols"] and u["tfs"])
            mode = u["mode"]
        return "%s: %s\n%s: %s\n%s: %s\n%s: %s" % (
            i18n.t(L, "st_symbols"), syms, i18n.t(L, "st_tfs"), tfs,
            i18n.t(L, "st_mode"), mode,
            i18n.t(L, "st_mon"), i18n.t(L, "st_on" if active else "st_off"))

    def snapshot_jobs(self):
        with self.lock:
            return [(cid, s, x, u["mode"]) for cid, u in self.users.items()
                    for s in u["symbols"] for x in u["tfs"]]

    def _toggle(self, chat_id, key, value):
        u = self._user(chat_id)
        with self.lock:
            if value in u[key]:
                u[key].discard(value)
                added = False
            else:
                u[key].add(value)
                added = True
            self._save_user_locked(chat_id)
            return added

    def handle_message(self, msg):
        chat_id = (msg.get("chat") or {}).get("id")
        text = (msg.get("text") or "").strip()
        if chat_id is None or not text:
            return

        if not self.is_member(chat_id):
            join_text = f"لطفاً ابتدا عضو کانال ما شوید تا بتوانید از ربات استفاده کنید:\n{config.CHANNEL_USERNAME}"
            join_keyboard = [[{"text": "عضویت در کانال", "url": f"https://t.me/{config.CHANNEL_USERNAME.replace('@', '')}"}]]
            self.api("sendMessage", chat_id=chat_id, text=join_text, 
                     reply_markup={"inline_keyboard": join_keyboard})
            return

        u = self._user(chat_id)

        if text.startswith("/stats") and str(chat_id) in config.ADMIN_IDS:
            with self.lock:
                total_users = len(self.users)
            self.send(chat_id, f"تعداد کل کاربران ربات: {total_users}")
            return

        if text in i18n.LANG_BY_NAME:
            with self.lock:
                u["lang"] = i18n.LANG_BY_NAME[text]
                u["stage"] = None
                self._save_user_locked(chat_id)
            L = u["lang"]
            self.send(chat_id, i18n.t(L, "lang_set") + "\n" + i18n.t(L, "welcome"), self._main_menu(L))
            return
        if u["lang"] is None or text.startswith("/start") or i18n.ACTIONS.get(text) == "btn_lang":
            with self.lock:
                u["stage"] = None
                self._save_user_locked(chat_id)
            self.send(chat_id, i18n.t("en", "choose_lang"), self._lang_menu())
            return

        L = u["lang"]
        action = i18n.ACTIONS.get(text)
        stage = u["stage"]
        menu = self._main_menu(L)
        back = i18n.t(L, "btn_back")

        if action == "btn_symbol":
            with self.lock:
                u["stage"] = "symbol"
                self._save_user_locked(chat_id)
            self.send(chat_id, i18n.t(L, "pick_symbol"), self._grid(config.ALL_SYMBOLS, back, 2))
        elif action == "btn_tf":
            with self.lock:
                u["stage"] = "tf"
                self._save_user_locked(chat_id)
            self.send(chat_id, i18n.t(L, "pick_tf"), self._grid(list(config.TIMEFRAMES), back, 4))
        elif action == "btn_mode":
            with self.lock:
                u["stage"] = "mode"
                self._save_user_locked(chat_id)
            self.send(chat_id, i18n.t(L, "pick_mode"), self._grid(config.MODES, back, 3))
        elif action == "btn_status":
            self.send(chat_id, self.status_text(chat_id), menu)
        elif action == "btn_stop":
            with self.lock:
                u["symbols"].clear()
                u["tfs"].clear()
                u["stage"] = None
                self._save_user_locked(chat_id)
            self.send(chat_id, i18n.t(L, "stopped"), menu)
        elif action == "btn_back":
            with self.lock:
                u["stage"] = None
                self._save_user_locked(chat_id)
            self.send(chat_id, i18n.t(L, "main"), menu)
        elif stage == "symbol" and text in config.ALL_SYMBOLS:
            added = self._toggle(chat_id, "symbols", text)
            self.send(chat_id, "%s %s" % (text, i18n.t(L, "added" if added else "removed")))
        elif stage == "tf" and text in config.TIMEFRAMES:
            added = self._toggle(chat_id, "tfs", text)
            self.send(chat_id, "%s %s" % (text, i18n.t(L, "added" if added else "removed")))
        elif stage == "mode" and text in config.MODES:
            with self.lock:
                u["mode"] = text
                u["stage"] = None
                self._save_user_locked(chat_id)
            self.send(chat_id, i18n.t(L, "mode_set", m=text), menu)
        else:
            self.send(chat_id, i18n.t(L, "invalid"), menu)

    def run(self):
        log.info("ترد تلگرام شروع شد.")
        offset = None
        while not self.stop_event.is_set():
            params = {"timeout": POLL_TIMEOUT, "allowed_updates": ["message"]}
            if offset is not None:
                params["offset"] = offset
            updates = self.api("getUpdates", **params)
            if updates is None:
                self.stop_event.wait(3)
                continue
            for upd in updates:
                offset = upd["update_id"] + 1
                msg = upd.get("message")
                if msg:
                    try:
                        self.handle_message(msg)
                    except Exception:
                        log.exception("خطا در پردازش پیام")
        log.info("ترد تلگرام متوقف شد.")

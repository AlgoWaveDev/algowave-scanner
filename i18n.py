# -*- coding: utf-8 -*-
"""متن‌های چندزبانه. ترتیب زبان‌ها: پرترافیک‌ها اول، فارسی آخر."""

LANGS = [
    ("en", "English"), ("zh", "中文"), ("es", "Español"), ("hi", "हिन्दी"),
    ("pt", "Português"), ("ru", "Русский"), ("ar", "العربية"), ("tr", "Türkçe"),
    ("fa", "فارسی"),
]
LANG_BY_NAME = {name: code for code, name in LANGS}
DEFAULT_LANG = "en"

CHANNEL_TAG = "@AlgoWaveSignals"
SUPPORT_TAG = "@Algowave_dev"

# کلیدها: بخش دکمه‌ها و پیام‌ها
_T = {
"en": {
 "choose_lang": "Please choose your language:",
 "welcome": "Welcome! Choose symbols, timeframes and a monitoring mode.\nNot financial advice.",
 "main": "Main menu",
 "btn_symbol": "🪙 Symbols", "btn_tf": "⏱ Timeframes", "btn_mode": "🎯 Mode",
 "btn_status": "📊 My status", "btn_stop": "⛔ Stop monitoring", "btn_lang": "🌐 Language", "btn_back": "🔙 Back",
 "pick_symbol": "Pick symbols (tap again to remove):", "pick_tf": "Pick timeframes (tap again to remove):",
 "pick_mode": "Choose monitoring mode:",
 "added": "added ✅", "removed": "removed ❌", "mode_set": "Mode set: {m} ✅",
 "stopped": "Monitoring stopped and selections cleared.", "invalid": "Invalid option. Send /start.",
 "lang_set": "Language set: English ✅",
 "st_symbols": "Symbols", "st_tfs": "Timeframes", "st_mode": "Mode", "st_mon": "Monitoring",
 "st_on": "active ✅", "st_off": "inactive (select a symbol and a timeframe)",
 "t_combo": "✅ RSI divergence + MACD confirmation", "t_rsi": "🔔 RSI divergence", "t_macd": "📈 MACD signal",
 "bull": "bullish 🟢", "bear": "bearish 🔴", "regular": "regular", "hidden": "hidden",
 "type": "Type", "price": "Price", "pivot": "Pivot candle", "confirm": "Confirmation",
 "c_hist": "MACD histogram is building momentum in that direction", "c_cross": "recent MACD/signal cross",
 "cross": "Cross", "close": "Close price", "candle": "Candle",
 "disc": "Indicator alert only; not a buy/sell signal or financial advice.",
 "footer": f"Channel: {CHANNEL_TAG} | Support: {SUPPORT_TAG}",
 "custom_bot": f"Custom trading & alert bots: {SUPPORT_TAG}"},
"zh": {
 "choose_lang": "请选择语言：",
 "welcome": "欢迎！请选择交易品种、时间周期和监控模式。\n不构成投资建议。",
 "main": "主菜单",
 "btn_symbol": "🪙 品种", "btn_tf": "⏱ 时间周期", "btn_mode": "🎯 模式",
 "btn_status": "📊 我的状态", "btn_stop": "⛔ 停止监控", "btn_lang": "🌐 语言", "btn_back": "🔙 返回",
 "pick_symbol": "选择品种（再次点击即删除）：", "pick_tf": "选择时间周期（再次点击即删除）：",
 "pick_mode": "选择监控模式：",
 "added": "已添加 ✅", "removed": "已删除 ❌", "mode_set": "模式已设置：{m} ✅",
 "stopped": "监控已停止，选择已清除。", "invalid": "无效选项，请发送 /start。",
 "lang_set": "语言已设置：中文 ✅",
 "st_symbols": "品种", "st_tfs": "时间周期", "st_mode": "模式", "st_mon": "监控",
 "st_on": "运行中 ✅", "st_off": "未启用（请选择品种和周期）",
 "t_combo": "✅ RSI背离 + MACD确认", "t_rsi": "🔔 RSI背离", "t_macd": "📈 MACD信号",
 "bull": "看涨 🟢", "bear": "看跌 🔴", "regular": "常规", "hidden": "隐藏",
 "type": "类型", "price": "价格", "pivot": "枢轴K线", "confirm": "确认",
 "c_hist": "MACD柱状图朝该方向增强", "c_cross": "近期MACD/信号线交叉",
 "cross": "交叉", "close": "收盘价", "candle": "K线",
 "disc": "仅指标提醒，非买卖信号或投资建议。",
 "footer": f"频道：{CHANNEL_TAG} | 联系：{SUPPORT_TAG}",
 "custom_bot": f"定制交易与提醒机器人：{SUPPORT_TAG}"},
"es": {
 "choose_lang": "Elige tu idioma:",
 "welcome": "¡Bienvenido! Elige símbolos, marcos temporales y modo de monitoreo.\nNo es asesoría financiera.",
 "main": "Menú principal",
 "btn_symbol": "🪙 Símbolos", "btn_tf": "⏱ Marcos temporales", "btn_mode": "🎯 Modo",
 "btn_status": "📊 Mi estado", "btn_stop": "⛔ Detener monitoreo", "btn_lang": "🌐 Idioma", "btn_back": "🔙 Volver",
 "pick_symbol": "Elige símbolos (toca de nuevo para quitar):", "pick_tf": "Elige marcos temporales (toca de nuevo para quitar):",
 "pick_mode": "Elige el modo de monitoreo:",
 "added": "añadido ✅", "removed": "eliminado ❌", "mode_set": "Modo: {m} ✅",
 "stopped": "Monitoreo detenido y selección borrada.", "invalid": "Opción inválida. Envía /start.",
 "lang_set": "Idioma: Español ✅",
 "st_symbols": "Símbolos", "st_tfs": "Marcos", "st_mode": "Modo", "st_mon": "Monitoreo",
 "st_on": "activo ✅", "st_off": "inactivo (elige símbolo y marco temporal)",
 "t_combo": "✅ Divergencia RSI + confirmación MACD", "t_rsi": "🔔 Divergencia RSI", "t_macd": "📈 Señal MACD",
 "bull": "alcista 🟢", "bear": "bajista 🔴", "regular": "regular", "hidden": "oculta",
 "type": "Tipo", "price": "Precio", "pivot": "Vela pivote", "confirm": "Confirmación",
 "c_hist": "el histograma MACD gana impulso en esa dirección", "c_cross": "cruce reciente MACD/señal",
 "cross": "Cruce", "close": "Precio de cierre", "candle": "Vela",
 "disc": "Solo alerta de indicador; no es señal de compra/venta ni asesoría financiera.",
 "footer": f"Canal: {CHANNEL_TAG} | Contacto: {SUPPORT_TAG}",
 "custom_bot": f"Bots de trading y alertas a medida: {SUPPORT_TAG}"},
"hi": {
 "choose_lang": "अपनी भाषा चुनें:",
 "welcome": "स्वागत है! सिंबल, टाइमफ्रेम और मॉनिटरिंग मोड चुनें।\nवित्तीय सलाह नहीं।",
 "main": "मुख्य मेनू",
 "btn_symbol": "🪙 सिंबल", "btn_tf": "⏱ टाइमफ्रेम", "btn_mode": "🎯 मोड",
 "btn_status": "📊 मेरी स्थिति", "btn_stop": "⛔ मॉनिटरिंग रोकें", "btn_lang": "🌐 भाषा", "btn_back": "🔙 वापस",
 "pick_symbol": "सिंबल चुनें (हटाने के लिए फिर दबाएँ):", "pick_tf": "टाइमफ्रेम चुनें (हटाने के लिए फिर दबाएँ):",
 "pick_mode": "मॉनिटरिंग मोड चुनें:",
 "added": "जोड़ा गया ✅", "removed": "हटाया गया ❌", "mode_set": "मोड सेट: {m} ✅",
 "stopped": "मॉनिटरिंग रुकी और चयन साफ़ हुआ।", "invalid": "अमान्य विकल्प। /start भेजें।",
 "lang_set": "भाषा सेट: हिन्दी ✅",
 "st_symbols": "सिंबल", "st_tfs": "टाइमफ्रेम", "st_mode": "मोड", "st_mon": "मॉनिटरिंग",
 "st_on": "चालू ✅", "st_off": "बंद (सिंबल और टाइमफ्रेम चुनें)",
 "t_combo": "✅ RSI डायवर्जेंस + MACD पुष्टि", "t_rsi": "🔔 RSI डायवर्जेंस", "t_macd": "📈 MACD सिग्नल",
 "bull": "तेज़ी 🟢", "bear": "मंदी 🔴", "regular": "सामान्य", "hidden": "छिपा",
 "type": "प्रकार", "price": "कीमत", "pivot": "पिवट कैंडल", "confirm": "पुष्टि",
 "c_hist": "MACD हिस्टोग्राम उसी दिशा में गति पकड़ रहा है", "c_cross": "हाल का MACD/सिग्नल क्रॉस",
 "cross": "क्रॉस", "close": "क्लोज़ कीमत", "candle": "कैंडल",
 "disc": "केवल इंडिकेटर अलर्ट; खरीद/बिक्री सिग्नल या वित्तीय सलाह नहीं।",
 "footer": f"चैनल: {CHANNEL_TAG} | संपर्क: {SUPPORT_TAG}",
 "custom_bot": f"कस्टम ट्रेडिंग और अलर्ट बॉट: {SUPPORT_TAG}"},
"pt": {
 "choose_lang": "Escolha seu idioma:",
 "welcome": "Bem-vindo! Escolha símbolos, timeframes e o modo de monitoramento.\nNão é aconselhamento financeiro.",
 "main": "Menu principal",
 "btn_symbol": "🪙 Símbolos", "btn_tf": "⏱ Timeframes", "btn_mode": "🎯 Modo",
 "btn_status": "📊 Meu status", "btn_stop": "⛔ Parar monitoramento", "btn_lang": "🌐 Idioma", "btn_back": "🔙 Voltar",
 "pick_symbol": "Escolha símbolos (toque de novo para remover):", "pick_tf": "Escolha timeframes (toque de novo para remover):",
 "pick_mode": "Escolha o modo de monitoramento:",
 "added": "adicionado ✅", "removed": "removido ❌", "mode_set": "Modo definido: {m} ✅",
 "stopped": "Monitoramento parado e seleção limpa.", "invalid": "Opção inválida. Envie /start.",
 "lang_set": "Idioma: Português ✅",
 "st_symbols": "Símbolos", "st_tfs": "Timeframes", "st_mode": "Modo", "st_mon": "Monitoramento",
 "st_on": "ativo ✅", "st_off": "inativo (escolha símbolo e timeframe)",
 "t_combo": "✅ Divergência RSI + confirmação MACD", "t_rsi": "🔔 Divergência RSI", "t_macd": "📈 Sinal MACD",
 "bull": "altista 🟢", "bear": "baixista 🔴", "regular": "regular", "hidden": "oculta",
 "type": "Tipo", "price": "Preço", "pivot": "Candle pivô", "confirm": "Confirmação",
 "c_hist": "o histograma MACD ganha força nessa direção", "c_cross": "cruzamento recente MACD/sinal",
 "cross": "Cruzamento", "close": "Preço de fechamento", "candle": "Candle",
 "disc": "Apenas alerta de indicador; não é sinal de compra/venda nem aconselhamento financeiro.",
 "footer": f"Canal: {CHANNEL_TAG} | Contato: {SUPPORT_TAG}",
 "custom_bot": f"Bots de trade e alertas personalizados: {SUPPORT_TAG}"},
"ru": {
 "choose_lang": "Выберите язык:",
 "welcome": "Добро пожаловать! Выберите инструменты, таймфреймы и режим мониторинга.\nНе финансовая рекомендация.",
 "main": "Главное меню",
 "btn_symbol": "🪙 Инструменты", "btn_tf": "⏱ Таймфреймы", "btn_mode": "🎯 Режим",
 "btn_status": "📊 Мой статус", "btn_stop": "⛔ Остановить мониторинг", "btn_lang": "🌐 Язык", "btn_back": "🔙 Назад",
 "pick_symbol": "Выберите инструменты (повторное нажатие — удалить):", "pick_tf": "Выберите таймфреймы (повторное нажатие — удалить):",
 "pick_mode": "Выберите режим мониторинга:",
 "added": "добавлено ✅", "removed": "удалено ❌", "mode_set": "Режим: {m} ✅",
 "stopped": "Мониторинг остановлен, выбор очищен.", "invalid": "Неверный вариант. Отправьте /start.",
 "lang_set": "Язык: Русский ✅",
 "st_symbols": "Инструменты", "st_tfs": "Таймфреймы", "st_mode": "Режим", "st_mon": "Мониторинг",
 "st_on": "активен ✅", "st_off": "неактивен (выберите инструмент и таймфрейм)",
 "t_combo": "✅ Дивергенция RSI + подтверждение MACD", "t_rsi": "🔔 Дивергенция RSI", "t_macd": "📈 Сигнал MACD",
 "bull": "бычья 🟢", "bear": "медвежья 🔴", "regular": "классическая", "hidden": "скрытая",
 "type": "Тип", "price": "Цена", "pivot": "Свеча-пивот", "confirm": "Подтверждение",
 "c_hist": "гистограмма MACD набирает силу в этом направлении", "c_cross": "недавнее пересечение MACD/сигнальной",
 "cross": "Пересечение", "close": "Цена закрытия", "candle": "Свеча",
 "disc": "Только индикаторное оповещение; не сигнал к покупке/продаже и не финансовая рекомендация.",
 "footer": f"Канал: {CHANNEL_TAG} | Контакт: {SUPPORT_TAG}",
 "custom_bot": f"Торговые боты и алерты на заказ: {SUPPORT_TAG}"},
"ar": {
 "choose_lang": "اختر لغتك:",
 "welcome": "مرحباً! اختر الرموز والأطر الزمنية ووضع المراقبة.\nليست نصيحة مالية.",
 "main": "القائمة الرئيسية",
 "btn_symbol": "🪙 الرموز", "btn_tf": "⏱ الأطر الزمنية", "btn_mode": "🎯 الوضع",
 "btn_status": "📊 حالتي", "btn_stop": "⛔ إيقاف المراقبة", "btn_lang": "🌐 اللغة", "btn_back": "🔙 رجوع",
 "pick_symbol": "اختر الرموز (اضغط مرة أخرى للحذف):", "pick_tf": "اختر الأطر الزمنية (اضغط مرة أخرى للحذف):",
 "pick_mode": "اختر وضع المراقبة:",
 "added": "تمت الإضافة ✅", "removed": "تم الحذف ❌", "mode_set": "تم ضبط الوضع: {m} ✅",
 "stopped": "تم إيقاف المراقبة ومسح الاختيارات.", "invalid": "خيار غير صالح. أرسل /start.",
 "lang_set": "اللغة: العربية ✅",
 "st_symbols": "الرموز", "st_tfs": "الأطر الزمنية", "st_mode": "الوضع", "st_mon": "المراقبة",
 "st_on": "نشطة ✅", "st_off": "غير نشطة (اختر رمزاً وإطاراً زمنياً)",
 "t_combo": "✅ دايفرجنس RSI + تأكيد MACD", "t_rsi": "🔔 دايفرجنس RSI", "t_macd": "📈 إشارة MACD",
 "bull": "صاعد 🟢", "bear": "هابط 🔴", "regular": "عادي", "hidden": "مخفي",
 "type": "النوع", "price": "السعر", "pivot": "شمعة المحور", "confirm": "التأكيد",
 "c_hist": "هيستوغرام MACD يكتسب زخماً في نفس الاتجاه", "c_cross": "تقاطع حديث بين MACD والإشارة",
 "cross": "تقاطع", "close": "سعر الإغلاق", "candle": "الشمعة",
 "disc": "تنبيه مؤشر فقط؛ ليس إشارة شراء/بيع أو نصيحة مالية.",
 "footer": f"القناة: {CHANNEL_TAG} | التواصل: {SUPPORT_TAG}",
 "custom_bot": f"بوتات تداول وتنبيهات مخصصة: {SUPPORT_TAG}"},
"tr": {
 "choose_lang": "Dilinizi seçin:",
 "welcome": "Hoş geldiniz! Sembolleri, zaman dilimlerini ve izleme modunu seçin.\nYatırım tavsiyesi değildir.",
 "main": "Ana menü",
 "btn_symbol": "🪙 Semboller", "btn_tf": "⏱ Zaman dilimleri", "btn_mode": "🎯 Mod",
 "btn_status": "📊 Durumum", "btn_stop": "⛔ İzlemeyi durdur", "btn_lang": "🌐 Dil", "btn_back": "🔙 Geri",
 "pick_symbol": "Sembolleri seçin (kaldırmak için tekrar dokunun):", "pick_tf": "Zaman dilimlerini seçin (kaldırmak için tekrar dokunun):",
 "pick_mode": "İzleme modunu seçin:",
 "added": "eklendi ✅", "removed": "kaldırıldı ❌", "mode_set": "Mod ayarlandı: {m} ✅",
 "stopped": "İzleme durduruldu, seçimler temizlendi.", "invalid": "Geçersiz seçenek. /start gönderin.",
 "lang_set": "Dil: Türkçe ✅",
 "st_symbols": "Semboller", "st_tfs": "Zaman dilimleri", "st_mode": "Mod", "st_mon": "İzleme",
 "st_on": "aktif ✅", "st_off": "pasif (sembol ve zaman dilimi seçin)",
 "t_combo": "✅ RSI uyumsuzluğu + MACD onayı", "t_rsi": "🔔 RSI uyumsuzluğu", "t_macd": "📈 MACD sinyali",
 "bull": "yükseliş 🟢", "bear": "düşüş 🔴", "regular": "normal", "hidden": "gizli",
 "type": "Tür", "price": "Fiyat", "pivot": "Pivot mum", "confirm": "Onay",
 "c_hist": "MACD histogramı bu yönde ivme kazanıyor", "c_cross": "yakın zamanda MACD/sinyal kesişimi",
 "cross": "Kesişim", "close": "Kapanış fiyatı", "candle": "Mum",
 "disc": "Yalnızca indikatör uyarısıdır; al/sat sinyali veya yatırım tavsiyesi değildir.",
 "footer": f"Kanal: {CHANNEL_TAG} | İletişim: {SUPPORT_TAG}",
 "custom_bot": f"Özel işlem ve alarm botları: {SUPPORT_TAG}"},
"fa": {
 "choose_lang": "زبان خود را انتخاب کنید:",
 "welcome": "سلام! نماد، تایم‌فریم و حالت پایش را انتخاب کنید.\nتوصیه مالی نیست.",
 "main": "منوی اصلی",
 "btn_symbol": "🪙 نمادها", "btn_tf": "⏱ تایم‌فریم‌ها", "btn_mode": "🎯 حالت پایش",
 "btn_status": "📊 وضعیت من", "btn_stop": "⛔ توقف پایش", "btn_lang": "🌐 زبان", "btn_back": "🔙 بازگشت",
 "pick_symbol": "نماد را انتخاب کنید (انتخاب دوباره = حذف):", "pick_tf": "تایم‌فریم را انتخاب کنید (انتخاب دوباره = حذف):",
 "pick_mode": "حالت پایش را انتخاب کنید:",
 "added": "اضافه شد ✅", "removed": "حذف شد ❌", "mode_set": "حالت پایش: {m} ✅",
 "stopped": "پایش متوقف شد و انتخاب‌ها پاک شد.", "invalid": "گزینه نامعتبر است. /start را بزنید.",
 "lang_set": "زبان: فارسی ✅",
 "st_symbols": "نمادها", "st_tfs": "تایم‌فریم‌ها", "st_mode": "حالت", "st_mon": "پایش",
 "st_on": "فعال ✅", "st_off": "غیرفعال (نماد و تایم‌فریم انتخاب کنید)",
 "t_combo": "✅ واگرایی RSI + تایید MACD", "t_rsi": "🔔 واگرایی RSI", "t_macd": "📈 سیگنال MACD",
 "bull": "صعودی 🟢", "bear": "نزولی 🔴", "regular": "معمولی", "hidden": "مخفی",
 "type": "نوع", "price": "قیمت", "pivot": "کندل پیوت", "confirm": "تایید",
 "c_hist": "هیستوگرام MACD در همان جهت قوی می‌شود", "c_cross": "کراس اخیر MACD/سیگنال",
 "cross": "کراس", "close": "قیمت بسته‌شدن", "candle": "کندل",
 "disc": "فقط هشدار اندیکاتور است؛ سیگنال قطعی خرید یا فروش و توصیه مالی نیست.",
 "footer": f"کانال: {CHANNEL_TAG} | پشتیبانی: {SUPPORT_TAG}",
 "custom_bot": f"سفارش ربات اختصاصی ترید و هشدار: {SUPPORT_TAG}"},
}

BUTTON_KEYS = ["btn_symbol", "btn_tf", "btn_mode", "btn_status", "btn_stop", "btn_lang", "btn_back"]
# متن دکمه (در همه زبان‌ها) -> نام عمل
ACTIONS = {_T[c][k]: k for c, _ in LANGS for k in BUTTON_KEYS}


def t(lang, key, **kw):
    s = _T.get(lang, _T[DEFAULT_LANG]).get(key) or _T[DEFAULT_LANG][key]
    return s.format(**kw) if kw else s


def _fmt(x):
    return ("%.6f" % x).rstrip("0").rstrip(".") if abs(x) < 1 else "%.2f" % x


def render_signal(lang, i):
    head = "%s | %s" % (i["symbol"], i["tf"])
    if i["kind"] == "macd":
        return "\n".join([
            t(lang, "t_macd"), head,
            "%s: %s" % (t(lang, "cross"), t(lang, i["direction"] and ("bull" if i["direction"] == "bull" else "bear"))),
            "%s: %s" % (t(lang, "close"), _fmt(i["close"])),
            "%s: %s" % (t(lang, "candle"), i["time"]),
            "",
            t(lang, "disc"),
            t(lang, "footer"),
            t(lang, "custom_bot")])
    lines = [t(lang, "t_combo" if i["combo"] else "t_rsi"), head,
             "%s: %s %s" % (t(lang, "type"), t(lang, i["subtype"]), t(lang, i["direction"])),
             "%s: %s → %s" % (t(lang, "price"), _fmt(i["price_a"]), _fmt(i["price_b"])),
             "RSI: %.1f → %.1f" % (i["rsi_a"], i["rsi_b"]),
             "%s: %s" % (t(lang, "pivot"), i["pivot_time"])]
    if i.get("confirm"):
        lines.append("%s: %s" % (t(lang, "confirm"), t(lang, "c_" + i["confirm"])))
    lines += ["", t(lang, "disc"), t(lang, "footer"), t(lang, "custom_bot")]
    return "\n".join(lines)

# config.py
"""
Пользовательские настройки Price Monitor.
Меняйте значения здесь — app.py подхватит их при запуске.
"""

# --- Основные параметры ---
CHECK_INTERVAL_SECONDS = 36000   # интервал между циклами проверки (сек)
MAX_WORKERS = 1                  # кол-во потоков парсинга
MAX_HISTORY_PER_URL = 50         # сколько записей истории хранить на URL
MAX_TELEGRAM_USERS = 10          # лимит пользователей Telegram
TELEGRAM_BOT_TOKEN = "7359502748:AAHwLgsw7lZ0-dkvNtHj2cFk6m0m-eHtxJY"  # ЗАМЕНИТЕ НА СВОЙ
TELEGRAM_PROXY = None  # например, "http://proxy:8080" или "socks5://proxy:1080"
ENABLE_TELEGRAM =  False # или True

# --- Файлы ---
HISTORY_FILE = "price_history.json"
URL_FILE = "urls_dns.json"
TELEGRAM_USERS_FILE = "telegram_users.json"
DNS_PRICES_FILE = "dns_prices.csv"
DNS_PRICES_HISTORY_FILE = "dns_prices_history.csv"

# --- Google Sheets ---
GOOGLE_CREDENTIALS_FILE = "credentials.json"
GOOGLE_SPREADSHEET_ID = "1A8U3pk5m7QohYJvZurWYPan4Jcu3b79XB4TNgV0gNtQ"
GOOGLE_SHEET_PRICES = "Prices_DNS"
GOOGLE_SHEET_HISTORY = "History_DNS"
GOOGLE_SHEETS_MIN_INTERVAL = 1.1
GOOGLE_SHEETS_CALL_TIMEOUT = 15
GSPREAD_LOCK_TIMEOUT = 10

# --- Настройки Selenium/UC ---
PAGE_LOAD_TIMEOUT = 150
ELEMENT_WAIT_TIMEOUT = 60
TITLE_WAIT_TIMEOUT = 20

# --- Селекторы DNS ---
MAIN_PRICE_SELECTOR = ".product-buy__price"
TITLE_SELECTOR = "h1.product-card-top__title"

# --- Настройки User-Agent ---
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
]

# --- Настройки имитации пользователя ---
ENABLE_USER_SIMULATION = True
MIN_ACTION_DELAY = 0.5
MAX_ACTION_DELAY = 1.5

# --- Город DNS Shop ---
# UUID и slug города. Москва по умолчанию:
#   UUID: 30b7c1f3-03fb-11dc-95ee-00151716f9f5
#   slug: moscow
# Чтобы сменить город — поменяйте значения ниже.
# UUID/slug можно узнать через DevTools → Application → Cookies после
# переключения города на сайте вручную (cookie current_path и city_path).
# 
CITY_UUID = "566ca284-5bea-11e2-aee1-00155d030b1f"
CITY_NAME = "Санкт-Петербург"
CITY_SLUG = "spb"
ENABLE_CITY_COOKIE = True   # если False — город не подменяется (по умолчанию сайта)

# --- Логирование ---
LOG_LEVEL_APP = "DEBUG"     # для app.py (можно "INFO" в продакшене)
LOG_LEVEL = "INFO"                    # общий уровень: DEBUG / INFO / WARNING / ERROR
LOG_FILE = "dns_price_monitor.log"    # файл для логов
LOG_FILE_MAX_BYTES = 5 * 1024 * 1024  # 5 МБ — после этого файл ротируется
LOG_FILE_BACKUP_COUNT = 3             # сколько старых файлов хранить (app.log.1, .2, .3)
LOG_FILE_ENCODING = "utf-8"
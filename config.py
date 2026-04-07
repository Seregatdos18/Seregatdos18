"""
⚙️ CONFIG.PY - КОНФИГУРАЦИЯ ВСЕЙ СИСТЕМЫ
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# ЗАГРУЗИТЬ .env
load_dotenv()

# ПУТИ
BASE_DIR = Path(__file__).parent
STORAGE_DIR = BASE_DIR / "storage"
LOG_DIR = STORAGE_DIR / "logs"
COOKIES_DIR = STORAGE_DIR / "cookies"
SESSIONS_DIR = STORAGE_DIR / "sessions"
REPORTS_DIR = STORAGE_DIR / "reports"

# Создать папки
for d in [LOG_DIR, COOKIES_DIR, SESSIONS_DIR, REPORTS_DIR]:
    d.mkdir(parents=True, exist_ok=True)

# ═══════════════════════════════════════════════��═══════════════
# АККАУНТЫ (5 штук)
# ═══════════════════════════════════════════════════════════════

ACCOUNTS = {
    "account_1": {
        "id": "account_1",
        "name": "🏍️ Мото Аккаунт #1",
        "phone": os.getenv("PHONE_1", "+7-XXX-XXX-XX-XX"),
        "password": os.getenv("PASS_1", "password"),
    },
    "account_2": {
        "id": "account_2",
        "name": "🏍️ Мото Аккаунт #2",
        "phone": os.getenv("PHONE_2", "+7-XXX-XXX-XX-XX"),
        "password": os.getenv("PASS_2", "password"),
    },
    "account_3": {
        "id": "account_3",
        "name": "🏍️ Мото Аккаунт #3",
        "phone": os.getenv("PHONE_3", "+7-XXX-XXX-XX-XX"),
        "password": os.getenv("PASS_3", "password"),
    },
    "account_4": {
        "id": "account_4",
        "name": "🏍️ Мото Аккаунт #4",
        "phone": os.getenv("PHONE_4", "+7-XXX-XXX-XX-XX"),
        "password": os.getenv("PASS_4", "password"),
    },
    "account_5": {
        "id": "account_5",
        "name": "🏍️ Мото Аккаунт #5",
        "phone": os.getenv("PHONE_5", "+7-XXX-XXX-XX-XX"),
        "password": os.getenv("PASS_5", "password"),
    },
}

# ═══════════════════════════════════════════════════════════════
# ПРОКСИ (5 штук - если есть)
# ═══════════════════════════════════════════════════════════════

ACTIVE_PROXIES = {
    "account_1": os.getenv("PROXY_1"),
    "account_2": os.getenv("PROXY_2"),
    "account_3": os.getenv("PROXY_3"),
    "account_4": os.getenv("PROXY_4"),
    "account_5": os.getenv("PROXY_5"),
}

# ═══════════════════════════════════════════════════════════════
# ПАРАМЕТРЫ ПРОГРЕВА
# ═══════════════════════════════════════════════════════════════

WARMUP_CONFIG = {
    "total_duration": 95,  # минут
    "phase_1_duration": 15,  # Прогрев браузера
    "phase_2_duration": 20,  # Изучение Avito
    "phase_3_duration": 15,  # Профиль
    "phase_4_duration": 25,  # Интенсивный просмотр
    "headless_mode": False,  # Видимый браузер
    "use_proxy": True,  # Использовать прокси
}

# ═══════════════════════════════════════════════════════════════
# ПАРАМЕТРЫ ЛОГИРОВАНИЯ
# ═══════════════════════════════════════════════════════════════

LOG_CONFIG = {
    "level": os.getenv("LOG_LEVEL", "INFO"),
    "format": "{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {message}",
    "rotation": "500 MB",
}

# ═══════════════════════════════════════════════════════════════
# ПАРАМЕТРЫ МОНИТОРИНГА ОБЪЯВЛЕНИЙ
# ═══════════════════════════════════════════════════════════════

POST_LISTING_CONFIG = {
    "check_messages_interval": (10, 60),  # минут между проверками
    "reindex_interval": (30, 120),  # минут между переиндексированиями
    "sleep_time_start": 23,  # 23:00
    "sleep_time_end": 8,  # 08:00
    "edit_interval": (24, 48),  # часов между редактированиями
}

# ═══════════════════════════════════════════════════════════════
# ПАРАМЕТРЫ ПОВЕДЕНИЯ
# ═══════════════════════════════════════════════════════════════

BEHAVIOR_CONFIG = {
    "min_action_pause": 5,  # минут минимум
    "max_action_pause": 15,  # минут максимум
    "actions_per_hour_limit": 10,  # максимум действий в час
    "actions_per_day_limit": 50,  # максимум действий в день
}

# ═══════════════════════════════════════════════════════════════
# ПАРАМЕТРЫ CIRCUIT BREAKER
# ═══════════════════════════════════════════════════════════════

CIRCUIT_BREAKER_CONFIG = {
    "error_threshold": 5,  # количество ошибок для срабатывания
    "error_window": 300,  # секунд (5 минут)
    "recovery_timeout": 7200,  # секунд (2 часа)
}

# ═══════════════════════════════════════════════════════════════
# ПАРАМЕТРЫ BROWSER
# ═══════════════════════════════════════════════════════════════

BROWSER_CONFIG = {
    "headless": False,
    "window_size": (1920, 1080),
    "timeout": 30,  # секунд
    "wait_timeout": 10,  # секунд
}

# ═══════════════════════════════════════════════════════════════
# ПАРАМЕТРЫ SESSION
# ═══════════════════════════════════════════════════════════════

SESSION_CONFIG = {
    "max_session_age_hours": 24,
    "auto_relogin": True,
}
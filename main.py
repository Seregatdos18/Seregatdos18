"""
🚀 MAIN.PY - ГЛАВНЫЙ ФАЙЛ
Полная интеграция: ActionExecutor + PreCheck + RiskAnalyzer + BehaviorController + CircuitBreaker
+ Logger + Metrics + Live Status Display + Scheduler + Stealth Engine + Night Mode Manager
+ все модули + ИНТЕРАКТИВНОЕ УПРАВЛЕНИЕ ПАУЗАМИ
"""

import sys
import os
from pathlib import Path

# Добавить текущую папку в PATH
sys.path.insert(0, str(Path(__file__).parent))

import asyncio
from datetime import datetime, time
from colorama import Fore, Back, Style, init

# Импортировать конфиг
from config import (
    ACCOUNTS, WARMUP_CONFIG, ACTIVE_PROXIES, POST_LISTING_CONFIG,
    STORAGE_DIR, LOG_DIR, CIRCUIT_BREAKER_CONFIG, BEHAVIOR_CONFIG
)

# Импортировать core модули (AI система)
from core.logger import Logger
from core.proxy_handler import ProxyHandler
from core.browser_launcher import BrowserLauncher
from core.anti_detect import AntiDetect
from core.pre_check import PreCheck
from core.risk_analyzer import RiskAnalyzer
from core.behavior_controller import BehaviorController
from core.circuit_breaker import CircuitBreaker
from core.action_executor import Action, ActionExecutor
from core.metrics_collector import MetricsCollector
from core.live_status_display import LiveStatusDisplay
from core.stealth_engine import StealthEngine
from core.night_mode_manager import NightModeManager
from core.scheduler import Scheduler

# Импортировать modules
from modules.account import YulaAccount
from modules.browser import BrowserManager
from modules.session_manager import SessionManager
from modules.warmup import WarmupStrategy

# Инициализация
init(autoreset=True)

# Глобальные системы
logger = Logger(LOG_DIR)
anti_detect = AntiDetect()
session_manager = SessionManager(STORAGE_DIR)
browser_manager = BrowserManager(logger)

# AI системы
proxy_handler = ProxyHandler(logger)
browser_launcher = BrowserLauncher(logger, anti_detect, proxy_handler)
pre_check = PreCheck(logger, proxy_handler, session_manager)
risk_analyzer = RiskAnalyzer(logger)

# ✅ ИСПРАВЛЕНИЕ 1: Создаём night_mode_manager ДО behavior_controller
night_mode_manager = NightModeManager(logger)

# ✅ ИСПРАВЛЕНИЕ 2: Передаём night_mode_manager в BehaviorController
behavior_controller = BehaviorController(logger, night_mode_manager=night_mode_manager)

circuit_breaker = CircuitBreaker(logger)
metrics_collector = MetricsCollector()
action_executor = ActionExecutor(
    pre_check, risk_analyzer, behavior_controller, 
    circuit_breaker, logger
)
live_display = LiveStatusDisplay(metrics_collector, circuit_breaker, logger)

# Новые системы
stealth_engine = StealthEngine(logger)
scheduler = Scheduler(logger, STORAGE_DIR)

class YulaBotManager:
    """🔥 ГЛАВНЫЙ МЕНЕДЖЕР - ИНТЕГРАЦИЯ ВСЕХ СИСТЕМ"""
    
    def __init__(self):
        self.accounts = {}  # {account_id: YulaAccount}
        self.is_running = True
        
        logger.log_system("🔥 YulaBotManager инициализирован")
    
    def print_banner(self):
        """🎨 Красивый баннер"""
        print(f"\n{Fore.CYAN}{Back.BLACK}{'█'*150}{Style.RESET_ALL}")
        print(f"{Fore.LIGHTYELLOW_EX}{Back.BLACK}{'🔥 ЮЛА БОТ PRO v7.0 - ПОЛНАЯ ИНТЕГРАЦИЯ':^150}{Style.RESET_ALL}")
        print(f"{Fore.LIGHTYELLOW_EX}{Back.BLACK}{'+ МАКСИМАЛЬНАЯ НЕВИДИМОСТЬ + НОЧНОЙ РЕЖИМ + АВТОМАТИЧЕСКИЙ ЗАПУСК':^150}{Style.RESET_ALL}")
        print(f"{Fore.LIGHTBLUE_EX}{Back.BLACK}{'С работающей прокси и правильным браузером':^150}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{Back.BLACK}{'█'*150}{Style.RESET_ALL}\n")
        
        print(f"{Fore.LIGHTGREEN_EX}📋 КОМАНДЫ:{Style.RESET_ALL}\n")
        
        commands = [
            ("🔐 ВХОД И СЕССИЯ", [
                ("login <1-5>", "Вход в аккаунт (ручной ввод СМС кода)"),
                ("sessions", "Информация о сохранённых сессиях"),
                ("close <1-5>", "Закрыть браузер (сессия сохранится)"),
            ]),
            ("🔥 ПРОГРЕВ", [
                ("warmup <1-5>", "Начать полный прогрев (95 мин, 4 фазы)"),
                ("stop <1-5>", "Остановить прогрев"),
            ]),
            ("⏰ НОЧНОЙ РЕЖИМ", [
                ("night-status", "Статус ночного режима"),
                ("night-override <1-5> [duration]", "Переопределить ночной режим"),
                ("night-reset <1-5>", "Отменить переопределение"),
            ]),
            ("⚡ РЕЖИМ ПА У3", [
                ("pause-mode on", "БЕЗ ПА У3 (максимальная скорость) ⚡"),
                ("pause-mode off", "С ПА У3 (безопасность) 🐢"),
                ("pause-status", "Показать текущий режим"),
            ]),
            ("📅 ПЛАНИРОВЩИК ЗАДАЧ", [
                ("schedule-add <1-5> <action> <HH:MM>", "Добавить задачу в расписание"),
                ("schedule-list", "Показать все задачи"),
                ("schedule-start", "Запустить планировщик"),
                ("schedule-stop", "Остановить планировщик"),
                ("schedule-enable <task_id>", "Включить задачу"),
                ("schedule-disable <task_id>", "Отключить задачу"),
            ]),
            ("📊 ИНФОРМАЦИЯ", [
                ("status", "Статус всех аккаунтов + метрики + Circuit Breaker"),
                ("metrics", "Подробная статистика метрик"),
                ("proxy-status", "Статус всех прокси"),
                ("help", "Справка по командам"),
            ]),
            ("🚪 СИСТЕМА", [
                ("exit", "Выход (все браузеры закроются)"),
            ]),
        ]
        
        for category, cmds in commands:
            print(f"  {Fore.LIGHTBLUE_EX}{category}{Style.RESET_ALL}")
            for cmd, desc in cmds:
                print(f"    {Fore.YELLOW}{cmd:<50}{Style.RESET_ALL} → {desc}")
            print()
        
        print(f"{Fore.CYAN}{'█'*150}{Style.RESET_ALL}\n")
    
    async def login(self, num: int) -> bool:
        """🔐 ВХОД В АККАУНТ (ЧЕРЕЗ ActionExecutor)"""
        try:
            acc_id = f"account_{num}"
            
            if acc_id not in ACCOUNTS:
                logger.log_error(acc_id, f"Аккаунт #{num} не найден")
                return False
            
            if acc_id in self.accounts and self.accounts[acc_id].is_authenticated:
                logger.log_risk(acc_id, "MEDIUM", f"Аккаунт #{num} уже активен")
                return False
            
            print(f"\n{Fore.CYAN}{'='*150}{Style.RESET_ALL}")
            print(f"{Fore.LIGHTYELLOW_EX}{'🔐 ВХОД В АККАУНТ':^150}{Style.RESET_ALL}")
            print(f"{Fore.LIGHTYELLOW_EX}{ACCOUNTS[acc_id]['name']:^150}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'='*150}{Style.RESET_ALL}\n")
            
            # Создать аккаунт
            account = YulaAccount(
                ACCOUNTS[acc_id],
                anti_detect,
                logger,
                proxy_handler,
                browser_launcher,
                session_manager
            )
            
            # Создать действие
            action = Action(
                account_id=acc_id,
                action_type="login",
                priority="HIGH",
                callback=account.login,
                args=(),
                kwargs={}
            )
            
            # Выполнить через ActionExecutor (пройдёт все фильтры)
            result = await action_executor.execute(action)
            
            if result['status'] == 'SUCCESS':
                self.accounts[acc_id] = account
                browser_manager.set_driver(account.driver)
                
                logger.log_action(
                    account_id=acc_id,
                    action_type="login",
                    status="SUCCESS"
                )
                
                metrics_collector.record_action(acc_id, "login", "SUCCESS", 0)
                
                return True
            else:
                logger.log_error(acc_id, f"Ошибка входа: {result.get('error', 'Unknown')}")
                return False
        
        except Exception as e:
            logger.log_error(acc_id, f"Критическая ошибка: {e}", severity="CRITICAL")
            return False
    
    async def warmup(self, num: int) -> bool:
        """🔥 НАЧАТЬ ПРОГРЕВ (ЧЕРЕЗ ActionExecutor)"""
        try:
            acc_id = f"account_{num}"
            
            if acc_id not in self.accounts:
                logger.log_error(acc_id, f"Аккаунт #{num} не активирован")
                return False
            
            account = self.accounts[acc_id]
            
            if not account.is_authenticated:
                logger.log_error(acc_id, f"Аккаунт #{num} не авторизован")
                return False
            
            # Создать действие
            action = Action(
                account_id=acc_id,
                action_type="warmup",
                priority="HIGH",
                callback=account.warmup_account,
                args=(WARMUP_CONFIG['total_duration'],),
                kwargs={}
            )
            
            # Выполнить через ActionExecutor
            result = await action_executor.execute(action)
            
            if result['status'] == 'SUCCESS':
                logger.log_action(
                    account_id=acc_id,
                    action_type="warmup",
                    duration_seconds=result.get('duration_seconds', 0),
                    status="SUCCESS"
                )
                
                metrics_collector.record_action(acc_id, "warmup", "SUCCESS", result.get('duration_seconds', 0))
                
                return True
            else:
                logger.log_error(acc_id, f"Ошибка прогрева: {result.get('error', 'Unknown')}")
                return False
        
        except Exception as e:
            logger.log_error(acc_id, f"Критическая ошибка: {e}", severity="CRITICAL")
            return False
    
    async def stop_warmup(self, num: int):
        """⏹️ ОСТАНОВИТЬ ПРОГРЕВ"""
        try:
            acc_id = f"account_{num}"
            
            if acc_id in self.accounts:
                self.accounts[acc_id].stop_warmup()
                logger.log_action(acc_id, "stop_warmup", status="SUCCESS")
            else:
                logger.log_error(acc_id, f"Аккаунт #{num} не найден")
        
        except Exception as e:
            logger.log_error(acc_id, f"Ошибка остановки: {e}")
    
    async def close_browser(self, num: int):
        """🔒 ЗАКРЫТЬ БРАУЗЕР"""
        try:
            acc_id = f"account_{num}"
            
            if acc_id in self.accounts:
                self.accounts[acc_id].close()
                del self.accounts[acc_id]
                
                logger.log_action(acc_id, "close_browser", status="SUCCESS")
            else:
                logger.log_error(acc_id, f"Аккаунт #{num} не найден")
        
        except Exception as e:
            logger.log_error(acc_id, f"Ошибка закрытия: {e}")
    
    def show_status(self):
        """📊 ПОКАЗАТЬ ПОЛНЫЙ СТАТУС"""
        live_display.display_status()
        
        # Дополнительно: показать аккаунты
        print(f"{Fore.LIGHTYELLOW_EX}{'📋 ДЕТАЛИ АККАУНТОВ':^150}{Style.RESET_ALL}\n")
        
        for acc_id, account in self.accounts.items():
            report = account.get_status_report()
            num = acc_id.split('_')[1]
            
            print(f"{Fore.YELLOW}Аккаунт #{num}:{Style.RESET_ALL} {report['status']}")
            print(f"  ├─ Имя: {report['name']}")
            print(f"  ├─ Авторизован: {'✅ ДА' if report['is_authenticated'] else '❌ НЕТ'}")
            print(f"  ├─ Готов к публикации: {'✅ ДА' if report['ready_for_listing'] else '❌ НЕТ'}")
            print(f"  ├─ Действий: {report['total_actions']} (✅ {report['successful_actions']} / ❌ {report['failed_actions']})")
            print(f"  ├─ Фаз прогрева: {'/'.join(report['warmup_phases_completed']) if report['warmup_phases_completed'] else 'нет'}")
            
            if report['recommendations']:
                print(f"  └─ Рекомендации:")
                for rec in report['recommendations'][:3]:
                    print(f"     • {rec}")
            
            print()
    
    def show_metrics(self):
        """📊 ПОДРОБНЫЕ МЕТРИКИ"""
        summary = metrics_collector.get_summary()
        
        print(f"\n{Fore.CYAN}{'='*150}{Style.RESET_ALL}")
        print(f"{Fore.LIGHTYELLOW_EX}{'📊 ПОДРОБНЫЕ МЕТРИКИ':^150}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*150}{Style.RESET_ALL}\n")
        
        print(f"{Fore.YELLOW}Общая статистика:{Style.RESET_ALL}")
        print(f"  ├─ Аккаунтов: {summary['total_accounts']}")
        print(f"  ├─ Всего действий: {summary['total_actions']}")
        print(f"  ├─ Ошибок: {summary['total_errors']}")
        print(f"  ├─ Диалогов: {summary['total_dialogs']}")
        print(f"  └─ Success Rate: {summary['success_rate']}%\n")
        
        for acc_id, stats in summary['accounts'].items():
            num = acc_id.split('_')[1]
            print(f"{Fore.YELLOW}Аккаунт #{num}:{Style.RESET_ALL}")
            print(f"  ├─ Действий: {stats['total_actions']} (✅ {stats['successful']} / ❌ {stats['failed']})")
            print(f"  ├─ Действий/час: {stats['actions_per_hour']} (лимит: 10)")
            print(f"  ├─ Ошибок: {stats['errors']}")
            print(f"  ├─ Success Rate: {stats['success_rate']}%")
            print(f"  ├─ Диалогов: {stats['dialogs']}")
            print(f"  └─ Объявлений: {stats['listings']}\n")
        
        print(f"{Fore.CYAN}{'='*150}{Style.RESET_ALL}\n")
    
    def show_proxy_status(self):
        """🌐 СТАТУС ПРОКСИ"""
        print(proxy_handler.get_proxy_status_display())
    
    def show_sessions(self):
        """💾 ИНФОРМАЦИЯ О СЕССИЯХ"""
        print(f"\n{Fore.CYAN}{'='*150}{Style.RESET_ALL}")
        print(f"{Fore.LIGHTYELLOW_EX}{'💾 ИНФОРМАЦИЯ О СЕССИЯХ':^150}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*150}{Style.RESET_ALL}\n")
        
        for i in range(1, 6):
            acc_id = f"account_{i}"
            info = session_manager.get_session_info(acc_id)
            
            print(f"{Fore.YELLOW}Аккаунт #{i}:{Style.RESET_ALL}")
            print(f"  {info['status']}")
            
            if info['saved_at']:
                print(f"  ├─ Дата сохранения: {info['saved_at'][:10]} {info['saved_at'][11:16]}")
                print(f"  ├─ Возраст: {info['age_days']} дней {int(info['age_hours'])} часов")
                print(f"  ├─ Куки: {info['cookies']} шт")
                print(f"  └─ Valid: {'✅ ДА' if 'VALID' in info['status'] else '❌ НЕТ'}")
            else:
                print(f"  └─ Сессия не найдена")
            
            print()
        
        print(f"{Fore.CYAN}{'='*150}{Style.RESET_ALL}\n")
    
    def show_night_mode_status(self):
        """⏰ ПОКАЗАТЬ СТАТУС НОЧНОГО РЕЖИМА"""
        night_mode_manager.print_night_status_all()
    
    def override_night_mode(self, num: int, duration: int = 120):
        """🔓 ПЕРЕОПРЕДЕЛИТЬ НОЧНОЙ РЕЖИМ"""
        acc_id = f"account_{num}"
        
        if 1 <= num <= 5:
            night_mode_manager.override_night_mode(
                acc_id,
                duration_minutes=duration,
                reason=f"Manual override for account #{num}"
            )
        else:
            logger.log_error(acc_id, f"Аккаунт #{num} не найден")
    
    def reset_night_mode(self, num: int):
        """🔒 СБРОСИТЬ ПЕРЕОПРЕДЕЛЕНИЕ"""
        acc_id = f"account_{num}"
        
        if 1 <= num <= 5:
            night_mode_manager.reset_override(acc_id)
        else:
            logger.log_error(acc_id, f"Аккаунт #{num} не найден")
    
    def set_pause_mode(self, skip: bool):
        """⚡ УСТАНОВИТЬ РЕЖИМ ПА У3"""
        behavior_controller.set_pause_mode(skip)
    
    def show_pause_status(self):
        """📊 ПОКАЗАТЬ СТАТУС ПА У3"""
        if behavior_controller.skip_pauses:
            status = f"{Fore.LIGHTGREEN_EX}⚡ БЕЗ ПА У3 (максимальная скорость){Style.RESET_ALL}"
        else:
            status = f"{Fore.YELLOW}🐢 С ПА У3 (безопасность){Style.RESET_ALL}"
        print(f"\n{Fore.LIGHTYELLOW_EX}Текущий режим:{Style.RESET_ALL} {status}\n")
    
    async def add_scheduled_task(self, num: int, action: str, hour: int, minute: int):
        """➕ ДОБАВИТЬ ЗАДАЧУ В РАСПИСАНИЕ"""
        acc_id = f"account_{num}"
        
        if 1 <= num <= 5:
            scheduler.add_task(
                account_id=acc_id,
                action=action,
                scheduled_time=time(hour, minute)
            )
        else:
            logger.log_error(acc_id, f"Аккаунт #{num} не найден")
    
    def show_scheduled_tasks(self):
        """📋 ПОКАЗАТЬ РАСПИСАНИЕ"""
        scheduler.list_tasks()
    
    def enable_scheduled_task(self, task_id: str):
        """🟢 ВКЛЮЧИТЬ ЗАДАЧУ"""
        scheduler.enable_task(task_id)
    
    def disable_scheduled_task(self, task_id: str):
        """🔴 ОТКЛЮЧИТЬ ЗАДАЧУ"""
        scheduler.disable_task(task_id)
    
    def show_help(self):
        """💬 СПРАВКА"""
        help_text = f"""
{Fore.CYAN}{'='*150}{Style.RESET_ALL}
{Fore.LIGHTYELLOW_EX}{'📖 СПРАВКА - ЮЛА БОТ PRO v7.0':^150}{Style.RESET_ALL}
{Fore.CYAN}{'='*150}{Style.RESET_ALL}

{Fore.LIGHTGREEN_EX}🔐 ВХОД И СЕССИЯ:{Style.RESET_ALL}

  {Fore.YELLOW}login <1-5>{Style.RESET_ALL}
    Вход в аккаунт (1-5)
    • Запускает браузер с прокси
    • Проходит все проверки
    • Открывается форма входа
    • ТРЕБУЕТСЯ РУЧНОЙ ВВОД СМС КОДА
    • Сессия сохраняется автоматически

  {Fore.YELLOW}sessions{Style.RESET_ALL}
    Информация о всех сохранённых сессиях

  {Fore.YELLOW}close <1-5>{Style.RESET_ALL}
    Закрыть браузер и сохранить сессию

{Fore.LIGHTGREEN_EX}🔥 ПРОГРЕВ:{Style.RESET_ALL}

  {Fore.YELLOW}warmup <1-5>{Style.RESET_ALL}
    Начать полный прогрев аккаунта (95 минут, 4 фазы)

  {Fore.YELLOW}stop <1-5>{Style.RESET_ALL}
    Остановить текущий прогрев

{Fore.LIGHTGREEN_EX}⏰ НОЧНОЙ РЕЖИМ:{Style.RESET_ALL}

  {Fore.YELLOW}night-status{Style.RESET_ALL}
    Показать статус ночного режима для всех аккаунтов

  {Fore.YELLOW}night-override <1-5> [duration]{Style.RESET_ALL}
    Переопределить ночной режим на время (по умолчанию 120 минут)
    • Позволяет аккаунту работать в ночное время (23:00-08:00)
    • Duration в минутах (опционально)

  {Fore.YELLOW}night-reset <1-5>{Style.RESET_ALL}
    Отменить переопределение ночного режима

{Fore.LIGHTGREEN_EX}⚡ РЕЖИМ ПА У3:{Style.RESET_ALL}

  {Fore.YELLOW}pause-mode on{Style.RESET_ALL}
    БЕЗ ПА У3 - максимальная скорость ⚡
    • Все действия выполняются без задержек
    • Быстро, но менее безопасно

  {Fore.YELLOW}pause-mode off{Style.RESET_ALL}
    С ПА У3 - максимальная безопасность 🐢
    • Между действиями добавляются паузы
    • Медленнее, но безопаснее от блокировок

  {Fore.YELLOW}pause-status{Style.RESET_ALL}
    Показать текущий режим

{Fore.LIGHTGREEN_EX}📅 ПЛАНИРОВЩИК ЗАДАЧ:{Style.RESET_ALL}

  {Fore.YELLOW}schedule-add <1-5> <action> <HH:MM>{Style.RESET_ALL}
    Добавить задачу в расписание
    • Пример: schedule-add 1 login 08:00
    • Пример: schedule-add 2 warmup 08:30
    • Действия: login, warmup, check_messages

  {Fore.YELLOW}schedule-list{Style.RESET_ALL}
    Показать все задачи с расписанием

  {Fore.YELLOW}schedule-start{Style.RESET_ALL}
    Запустить планировщик (работает в фоне)
    • Проверяет задачи каждую минуту
    • Запускает их в назначенное время
    • Работает даже когда ты спишь!

  {Fore.YELLOW}schedule-stop{Style.RESET_ALL}
    Остановить планировщик

  {Fore.YELLOW}schedule-enable <task_id>{Style.RESET_ALL}
    Включить задачу

  {Fore.YELLOW}schedule-disable <task_id>{Style.RESET_ALL}
    Отключить задачу

{Fore.LIGHTGREEN_EX}📊 ИНФОРМАЦИЯ:{Style.RESET_ALL}

  {Fore.YELLOW}status{Style.RESET_ALL}
    Полный статус всех аккаунтов

  {Fore.YELLOW}metrics{Style.RESET_ALL}
    Подробная статистика

  {Fore.YELLOW}proxy-status{Style.RESET_ALL}
    Статус всех прокси

  {Fore.YELLOW}help{Style.RESET_ALL}
    Показать эту справку

{Fore.LIGHTGREEN_EX}🚪 СИСТЕМА:{Style.RESET_ALL}

  {Fore.YELLOW}exit{Style.RESET_ALL}
    Выход из программы

{Fore.LIGHTYELLOW_EX}⚙️  ПРИМЕРЫ ИСПОЛЬЗОВАНИЯ:{Style.RESET_ALL}

1️⃣ ВХОД И ПРОГРЕВ:
   > login 1
   > login 2
   > warmup 1
   > warmup 2

2️⃣ УПРАВЛЕНИЕ ПАУЗАМИ:
   > pause-status         (проверить текущий режим)
   > pause-mode on        (отключить паузы - быстро!)
   > pause-mode off       (включить паузы - безопасно)

3️⃣ НОЧНОЙ РЕЖИМ:
   > night-status        (проверить статус)
   > night-override 1    (разрешить работу в ночь на 2 часа)

4️⃣ АВТОМАТИЧЕСКИЙ ЗАПУСК:
   > schedule-add 1 login 08:00    (вход в 08:00)
   > schedule-add 1 warmup 08:30   (прогрев в 08:30)
   > schedule-list                 (показать расписание)
   > schedule-start                (запустить планировщик)
   (Ты можешь спать! Система сама всё сделает!)

5️⃣ СТАТУС:
   > status    (полный статус)
   > metrics   (метрики)

{Fore.CYAN}{'='*150}{Style.RESET_ALL}
"""
        print(help_text)
    
    async def run(self):
        """🎯 ГЛАВНЫЙ ЦИКЛ УПРАВЛЕНИЯ"""
        
        # ИНИЦИАЛИЗАЦИЯ
        print(f"\n{Fore.LIGHTYELLOW_EX}{'█'*150}{Style.RESET_ALL}")
        print(f"{Fore.LIGHTYELLOW_EX}{'🔥 ИНИЦИАЛИЗАЦИЯ СИСТЕМЫ':^150}{Style.RESET_ALL}")
        print(f"{Fore.LIGHTYELLOW_EX}{'█'*150}{Style.RESET_ALL}\n")
        
        # Шаг 1: Загрузить прокси
        print(f"{Fore.YELLOW}[1/3] Загрузка прокси...{Style.RESET_ALL}\n")
        
        if not proxy_handler.load_proxies_from_env(dict(os.environ)):
            print(f"{Fore.RED}❌ Ошибка загрузки прокси{Style.RESET_ALL}\n")
            return
        
        # Шаг 2: Протестировать прокси
        print(f"{Fore.YELLOW}[2/3] Тестирование прокси...{Style.RESET_ALL}\n")
        
        if not await proxy_handler.test_all_proxies():
            print(f"{Fore.RED}❌ КРИТИЧНАЯ ОШИБКА: Ни один прокси не работает!{Style.RESET_ALL}\n")
            print(f"{Fore.RED}Проверьте .env файл и прокси серверы!{Style.RESET_ALL}\n")
            return
        
        # Шаг 3: Логирование
        print(f"{Fore.YELLOW}[3/3] Инициализация логирования...{Style.RESET_ALL}\n")
        
        logger.log_system("✅ СИСТЕМА ИНИЦИАЛИЗИРОВАНА")
        logger.log_system(f"Прокси: {len(proxy_handler.working_proxies)} работают из {len(proxy_handler.proxies)}")
        logger.log_system(f"Время: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        print(f"{Fore.GREEN}{'✅ СИСТЕМА ГОТОВА':^150}{Style.RESET_ALL}\n")
        
        # ОСНОВНОЙ ЦИКЛ
        self.print_banner()
        
        print(f"{Fore.GREEN}Введите 'help' для справки{Style.RESET_ALL}\n")
        
        while self.is_running:
            try:
                cmd = input(f"\n{Fore.CYAN}➜ {Style.RESET_ALL}").strip().lower()
                
                if not cmd:
                    continue
                
                parts = cmd.split()
                action = parts[0]                
                if action == "exit":
                    print(f"\n{Fore.LIGHTYELLOW_EX}Закрываю все браузеры...{Style.RESET_ALL}\n")
                    
                    for acc_id in list(self.accounts.keys()):
                        num = int(acc_id.split('_')[1])
                        await self.close_browser(num)
                    
                    scheduler.stop()
                    
                    print(f"{Fore.LIGHTGREEN_EX}{'✅ До свидания!':^150}{Style.RESET_ALL}\n")
                    
                    logger.log_system("🔒 Программа завершена")
                    break
                
                elif action == "help":
                    self.show_help()
                
                elif action == "status":
                    self.show_status()
                
                elif action == "metrics":
                    self.show_metrics()
                
                elif action == "proxy-status":
                    self.show_proxy_status()
                
                elif action == "sessions":
                    self.show_sessions()
                
                elif action == "night-status":
                    self.show_night_mode_status()
                
                elif action == "pause-status":
                    self.show_pause_status()
                
                elif action == "pause-mode" and len(parts) > 1:
                    mode = parts[1].lower()
                    if mode == "on":
                        self.set_pause_mode(True)  # БЕЗ пауз
                    elif mode == "off":
                        self.set_pause_mode(False)  # С паузами
                    else:
                        print(f"{Fore.RED}❌ Используй: pause-mode on/off{Style.RESET_ALL}")
                
                elif action == "login" and len(parts) > 1:
                    try:
                        num = int(parts[1])
                        if 1 <= num <= 5:
                            await self.login(num)
                        else:
                            print(f"{Fore.RED}❌ Укажите номер от 1 до 5{Style.RESET_ALL}")
                    except ValueError:
                        print(f"{Fore.RED}❌ Укажите номер (1-5){Style.RESET_ALL}")
                
                elif action == "warmup" and len(parts) > 1:
                    try:
                        num = int(parts[1])
                        if 1 <= num <= 5:
                            await self.warmup(num)
                        else:
                            print(f"{Fore.RED}❌ Укажите номер от 1 до 5{Style.RESET_ALL}")
                    except ValueError:
                        print(f"{Fore.RED}❌ Укажите номер (1-5){Style.RESET_ALL}")
                
                elif action == "stop" and len(parts) > 1:
                    try:
                        num = int(parts[1])
                        if 1 <= num <= 5:
                            await self.stop_warmup(num)
                        else:
                            print(f"{Fore.RED}❌ Укажите номер от 1 до 5{Style.RESET_ALL}")
                    except ValueError:
                        print(f"{Fore.RED}❌ Укажите номер (1-5){Style.RESET_ALL}")
                
                elif action == "close" and len(parts) > 1:
                    try:
                        num = int(parts[1])
                        if 1 <= num <= 5:
                            await self.close_browser(num)
                        else:
                            print(f"{Fore.RED}❌ Укажите номер от 1 до 5{Style.RESET_ALL}")
                    except ValueError:
                        print(f"{Fore.RED}❌ Укажите номер (1-5){Style.RESET_ALL}")
                
                elif action == "night-override" and len(parts) > 1:
                    try:
                        num = int(parts[1])
                        duration = int(parts[2]) if len(parts) > 2 else 120
                        if 1 <= num <= 5:
                            self.override_night_mode(num, duration)
                        else:
                            print(f"{Fore.RED}❌ Укажите номер от 1 до 5{Style.RESET_ALL}")
                    except ValueError:
                        print(f"{Fore.RED}❌ Формат: night-override <1-5> [duration_minutes]{Style.RESET_ALL}")
                
                elif action == "night-reset" and len(parts) > 1:
                    try:
                        num = int(parts[1])
                        if 1 <= num <= 5:
                            self.reset_night_mode(num)
                        else:
                            print(f"{Fore.RED}❌ Укажите номер от 1 до 5{Style.RESET_ALL}")
                    except ValueError:
                        print(f"{Fore.RED}❌ Укажите номер (1-5){Style.RESET_ALL}")
                
                elif action == "schedule-add" and len(parts) > 3:
                    try:
                        num = int(parts[1])
                        action_type = parts[2]
                        time_str = parts[3]  # Формат: 08:00
                        hour, minute = map(int, time_str.split(':'))
                        
                        if 1 <= num <= 5:
                            await self.add_scheduled_task(num, action_type, hour, minute)
                        else:
                            print(f"{Fore.RED}❌ Укажите номер от 1 до 5{Style.RESET_ALL}")
                    except (ValueError, IndexError):
                        print(f"{Fore.RED}❌ Формат: schedule-add <1-5> <action> <HH:MM>{Style.RESET_ALL}")
                        print(f"{Fore.YELLOW}   Примеры действий: login, warmup, check_messages{Style.RESET_ALL}")
                
                elif action == "schedule-list":
                    self.show_scheduled_tasks()
                
                elif action == "schedule-enable" and len(parts) > 1:
                    self.enable_scheduled_task(parts[1])
                
                elif action == "schedule-disable" and len(parts) > 1:
                    self.disable_scheduled_task(parts[1])
                
                elif action == "schedule-start":
                    print(f"{Fore.LIGHTYELLOW_EX}⏰ Планировщик запущен! Он будет проверять задачи каждую минуту.{Style.RESET_ALL}\n")
                    print(f"{Fore.LIGHTYELLOW_EX}Система будет работать в фоне. Задачи запустятся в назначенное время.{Style.RESET_ALL}\n")
                    
                    # Регистрировать callbacks для действий
                    async def login_callback(task):
                        num = int(task.account_id.split('_')[1])
                        return await self.login(num)
                    
                    async def warmup_callback(task):
                        num = int(task.account_id.split('_')[1])
                        return await self.warmup(num)
                    
                    scheduler.register_callback('login', login_callback)
                    scheduler.register_callback('warmup', warmup_callback)
                    
                    # Запустить планировщик в отдельной корутине
                    asyncio.create_task(scheduler.start())
                
                elif action == "schedule-stop":
                    scheduler.stop()
                
                else:
                    print(f"{Fore.YELLOW}⚠️  Неизвестная команда. Введите 'help'{Style.RESET_ALL}")
            
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}Прерывание...{Style.RESET_ALL}\n")
                break
            
            except Exception as e:
                print(f"{Fore.RED}❌ Ошибка: {e}{Style.RESET_ALL}\n")
                logger.log_error("main", f"Ошибка: {e}", severity="HIGH")

async def main():
    """🚀 ЗАПУСК ПРИЛОЖЕНИЯ"""
    manager = YulaBotManager()
    await manager.run()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}Выход{Style.RESET_ALL}\n")
        sys.exit(0)
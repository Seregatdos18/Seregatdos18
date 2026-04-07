"""
🔧 SETUP.PY - УСТАНОВКА ВСЕХ ЗАВИСИМОСТЕЙ
Запусти: python setup.py
"""

import subprocess
import sys
from pathlib import Path

def install_dependencies():
    """📥 Установить все зависимости"""
    
    print(f"\n{'='*120}")
    print(f"{'🔧 УСТАНОВКА ЗАВИСИМОСТЕЙ':^120}")
    print(f"{'='*120}\n")
    
    packages = [
        'selenium>=4.15.0',
        'webdriver-manager>=4.0.1',
        'fake-useragent>=1.4.0',
        'requests>=2.31.0',
        'colorama>=0.4.6',
        'loguru>=0.7.2',
        'python-dotenv>=1.0.0',
        'pydantic>=2.0.0',
        'aiohttp>=3.9.0',
        'asyncio-contextmanager>=1.0.0',
        'psutil>=5.9.0',
        'sqlalchemy>=2.0.0',
        'flask>=3.0.0',
        'flask-cors>=4.0.0',
    ]
    
    installed = 0
    failed = 0
    
    for package in packages:
        pkg_name = package.split('>=')[0].split('==')[0]
        
        try:
            __import__(pkg_name.replace('-', '_'))
            print(f"✅ {pkg_name:<30} - уже установлен")
            installed += 1
        
        except ImportError:
            print(f"📥 {pkg_name:<30} - установка...", end=" ", flush=True)
            
            try:
                subprocess.check_call(
                    [sys.executable, "-m", "pip", "install", package, "-q"],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
                print("✅")
                installed += 1
            
            except Exception as e:
                print(f"❌ Ошибка: {e}")
                failed += 1
    
    print(f"\n{'='*120}")
    print(f"✅ УСТАНОВЛЕНО: {installed}")
    print(f"❌ ОШИБОК: {failed}")
    print(f"{'='*120}\n")
    
    return failed == 0

def create_directories():
    """📁 Создать необходимые папки"""
    
    print(f"{'='*120}")
    print(f"{'📁 СОЗДАНИЕ ПАПОК':^120}")
    print(f"{'='*120}\n")
    
    dirs = [
        Path("storage"),
        Path("storage/logs"),
        Path("storage/logs/system"),
        Path("storage/logs/actions"),
        Path("storage/logs/messages"),
        Path("storage/logs/risk"),
        Path("storage/logs/errors"),
        Path("storage/logs/metrics"),
        Path("storage/cookies"),
        Path("storage/sessions"),
        Path("storage/reports"),
    ]
    
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)
        print(f"✅ {d}")
    
    print(f"\n{'='*120}\n")

def check_files():
    """📄 Проверить наличие основных файлов"""
    
    print(f"{'='*120}")
    print(f"{'📄 ПРОВЕРКА ФАЙЛОВ':^120}")
    print(f"{'='*120}\n")
    
    required_files = [
        "main.py",
        "config.py",
        ".env",
    ]
    
    all_exist = True
    
    for file in required_files:
        if Path(file).exists():
            print(f"✅ {file}")
        else:
            if file == ".env":
                print(f"⚠️  {file:<20} - ТРЕБУЕТСЯ! Скопируй .env.example → .env")
                all_exist = False
            else:
                print(f"❌ {file}")
                all_exist = False
    
    print(f"\n{'='*120}\n")
    
    return all_exist

if __name__ == "__main__":
    print("\n")
    
    # Установить зависимости
    if install_dependencies():
        print("✅ Все зависимости установлены!\n")
    else:
        print("❌ Некоторые зависимости не установились\n")
    
    # Создать папки
    create_directories()
    
    # Проверить файлы
    if check_files():
        print("✅ ВСЁ ГОТОВО К ЗАПУСКУ!\n")
        print("Команда для запуска:")
        print("  python main.py\n")
    else:
        print("⚠️  ТРЕБУЕТСЯ ДОПОЛНИТЕЛЬНАЯ НАСТРОЙКА\n")
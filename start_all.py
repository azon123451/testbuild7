"""
Скрипт для одновременного запуска Telegram бота и Flask веб-сервера
"""
import subprocess
import sys
import time
from threading import Thread

def run_bot():
    """Запуск Telegram бота"""
    print("🤖 Запуск Telegram бота...")
    subprocess.run([sys.executable, "bot.py"])

def run_web_server():
    """Запуск Flask веб-сервера"""
    print("🌐 Запуск веб-сервера...")
    time.sleep(2)  # Небольшая задержка перед запуском сервера
    subprocess.run([sys.executable, "app.py"])

def main():
    """Главная функция"""
    print("=" * 50)
    print("🚀 Запуск Vape Shop Bot")
    print("=" * 50)
    
    # Инициализация базы данных
    print("📦 Инициализация базы данных...")
    from database import init_db
    init_db()
    print("✅ База данных готова!")
    
    # Создаем потоки для бота и сервера
    bot_thread = Thread(target=run_bot, daemon=True)
    server_thread = Thread(target=run_web_server, daemon=True)
    
    # Запускаем потоки
    bot_thread.start()
    server_thread.start()
    
    print("\n" + "=" * 50)
    print("✅ Все сервисы запущены!")
    print("=" * 50)
    print("🤖 Telegram бот: работает")
    print("🌐 Веб-сервер: http://localhost:5000")
    print("⚙️  Админ панель: http://localhost:5000/admin")
    print("=" * 50)
    print("\n💡 Для остановки нажмите Ctrl+C\n")
    
    try:
        # Держим главный поток активным
        bot_thread.join()
        server_thread.join()
    except KeyboardInterrupt:
        print("\n\n👋 Остановка сервисов...")
        sys.exit(0)

if __name__ == '__main__':
    main()


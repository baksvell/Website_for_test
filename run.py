#!/usr/bin/env python3
"""
Скрипт для запуска сайта тестирования
"""

import sys
import os

# Добавляем текущую директорию в путь Python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app import app, db
    
    print("🚀 Запуск сайта для практики тестирования...")
    print("📋 Доступные страницы:")
    print("   • Главная: http://localhost:5000")
    print("   • Регистрация: http://localhost:5000/register")
    print("   • Вход: http://localhost:5000/login")
    print("   • Товары: http://localhost:5000/products")
    print("   • Контакты: http://localhost:5000/contact")
    print("   • Сценарии тестирования: http://localhost:5000/test-scenarios")
    print("   • API: http://localhost:5000/api/test-data")
    print("\n💡 Для остановки нажмите Ctrl+C")
    print("=" * 50)
    
    # Создаем базу данных и тестовые данные
    with app.app_context():
        db.create_all()
        print("✅ База данных инициализирована")
    
    # Запускаем приложение
    app.run(debug=True, host='0.0.0.0', port=5000)
    
except ImportError as e:
    print(f"❌ Ошибка импорта: {e}")
    print("📦 Установите зависимости:")
    print("   pip install -r requirements.txt")
    sys.exit(1)
except Exception as e:
    print(f"❌ Ошибка запуска: {e}")
    sys.exit(1)

#!/usr/bin/env python3
"""
Password Manager - Консольное приложение для управления паролями
Автор: Иван Петров
"""

from controllers import PasswordController

def main():
    """Главная функция запуска приложения"""
    try:
        app = PasswordController()
        app.run()
    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем")
    except Exception as e:
        print(f"\nКритическая ошибка: {e}")

if __name__ == "__main__":
    main()

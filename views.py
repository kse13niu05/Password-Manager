class ConsoleView:
    """Представление для консольного интерфейса"""

    @staticmethod
    def show_menu() -> None:
        """Отображение главного меню"""
        print("\n" + "="*50)
        print("         PASSWORD MANAGER")
        print("="*50)
        print("1. Добавить новый пароль")
        print("2. Просмотреть все пароли")
        print("3. Удалить пароль")
        print("4. Сгенерировать пароль")
        print("5. Выйти")
        print("="*50)

    @staticmethod
    def show_passwords(records: list) -> None:
        """Отображение всех паролей"""
        if not records:
            print("\n❌ Нет сохраненных паролей")
            return

        print("\n📋 СПИСОК ПАРОЛЕЙ:")
        print("-" * 70)
        for i, record in enumerate(records, 1):
            print(f"{i}. {record}")
        print("-" * 70)

    @staticmethod
    def get_password_input() -> tuple:
        """Получение данных для нового пароля"""
        print("\n➕ ДОБАВЛЕНИЕ НОВОГО ПАРОЛЯ:")
        service = input("Название сервиса (например: Google, GitHub): ").strip()
        username = input("Имя пользователя / Email: ").strip()
        password = input("Пароль: ").strip()
        return service, username, password

    @staticmethod
    def get_deletion_index(total: int) -> int:
        """Получение индекса для удаления"""
        print(f"\n🗑️ УДАЛЕНИЕ ПАРОЛЯ (всего записей: {total})")
        try:
            index = int(input("Введите номер записи для удаления: ")) - 1
            return index
        except ValueError:
            return -1

    @staticmethod
    def show_generator_menu() -> dict:
        """Меню генерации пароля"""
        print("\n🔐 ГЕНЕРАТОР ПАРОЛЕЙ:")

        try:
            length = int(input("Длина пароля (минимум 8, рекомендуется 16): "))
            if length < 4:
                print("Длина должна быть не менее 4 символов. Установлено значение по умолчанию: 12")
                length = 12
        except ValueError:
            print("Некорректный ввод. Установлена длина по умолчанию: 12")
            length = 12

        print("\nИспользовать символы:")
        use_uppercase = input("Заглавные буквы (A-Z)? (y/n): ").lower() == 'y'
        use_lowercase = input("Строчные буквы (a-z)? (y/n): ").lower() == 'y'
        use_digits = input("Цифры (0-9)? (y/n): ").lower() == 'y'
        use_special = input("Специальные символы (!@#$%^&*)? (y/n): ").lower() == 'y'

        return {
            "length": length,
            "uppercase": use_uppercase,
            "lowercase": use_lowercase,
            "digits": use_digits,
            "special": use_special
        }

    @staticmethod
    def show_generated_password(password: str) -> None:
        """Отображение сгенерированного пароля"""
        print(f"\n✅ СГЕНЕРИРОВАННЫЙ ПАРОЛЬ: {password}")

    @staticmethod
    def show_message(message: str, is_error: bool = False) -> None:
        """Отображение сообщения"""
        prefix = "❌ ОШИБКА:" if is_error else "✅ УСПЕХ:"
        print(f"\n{prefix} {message}")

    @staticmethod
    def show_info(message: str) -> None:
        """Отображение информационного сообщения"""
        print(f"\nℹ️ {message}")

    @staticmethod
    def get_user_choice() -> str:
        """Получение выбора пользователя"""
        return input("\nВыберите действие (1-5): ").strip()

    @staticmethod
    def confirm_action(message: str) -> bool:
        """Подтверждение действия"""
        return input(f"{message} (y/n): ").lower() == 'y'

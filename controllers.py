import random
import string
from typing import Optional
from models import PasswordRecord, PasswordStorage
from views import ConsoleView

class PasswordGenerator:
    """Класс для генерации паролей"""

    @staticmethod
    def generate(length: int = 12, use_uppercase: bool = True,
                 use_lowercase: bool = True, use_digits: bool = True,
                 use_special: bool = True) -> str:
        """Генерация случайного пароля"""

        char_pools = []

        if use_uppercase:
            char_pools.append(string.ascii_uppercase)
        if use_lowercase:
            char_pools.append(string.ascii_lowercase)
        if use_digits:
            char_pools.append(string.digits)
        if use_special:
            char_pools.append("!@#$%^&*")

        # Если не выбран ни один тип символов
        if not char_pools:
            char_pools = [string.ascii_letters + string.digits]

        all_chars = ''.join(char_pools)

        # Генерация пароля
        password = ''.join(random.choice(all_chars) for _ in range(length))

        # Гарантируем, что пароль содержит хотя бы один символ из каждого выбранного типа
        if use_uppercase or use_lowercase or use_digits or use_special:
            password_list = list(password)
            pos = 0
            for pool in char_pools:
                if pos < length:
                    password_list[pos] = random.choice(pool)
                    pos += 1
            random.shuffle(password_list)
            password = ''.join(password_list)

        return password


class PasswordController:
    """Контроллер для управления приложением"""

    def __init__(self):
        self._storage = PasswordStorage()
        self._view = ConsoleView()
        self._generator = PasswordGenerator()

    def run(self) -> None:
        """Запуск приложения"""
        self._view.show_info("Добро пожаловать в Password Manager!")

        while True:
            self._view.show_menu()
            choice = self._view.get_user_choice()

            if choice == '1':
                self._add_password()
            elif choice == '2':
                self._view_passwords()
            elif choice == '3':
                self._delete_password()
            elif choice == '4':
                self._generate_password()
            elif choice == '5':
                if self._view.confirm_action("Вы уверены, что хотите выйти?"):
                    self._view.show_message("До свидания!")
                    break
            else:
                self._view.show_message("Неверный выбор. Попробуйте снова.", is_error=True)

    def _add_password(self) -> None:
        """Добавление нового пароля"""
        try:
            service, username, password = self._view.get_password_input()

            # Создание и валидация
            record = PasswordRecord(service, username, password)

            # Сохранение
            self._storage.add(record)
            self._view.show_message(f"Пароль для '{service}' успешно сохранен!")

        except ValueError as e:
            self._view.show_message(str(e), is_error=True)

    def _view_passwords(self) -> None:
        """Просмотр всех паролей"""
        records = self._storage.get_all()
        self._view.show_passwords(records)

    def _delete_password(self) -> None:
        """Удаление пароля"""
        records = self._storage.get_all()

        if not records:
            self._view.show_message("Нет записей для удаления", is_error=True)
            return

        self._view.show_passwords(records)
        index = self._view.get_deletion_index(len(records))

        if index < 0 or index >= len(records):
            self._view.show_message("Неверный номер записи", is_error=True)
            return

        deleted_record = records[index]
        if self._view.confirm_action(f"Удалить запись для '{deleted_record.service}'?"):
            if self._storage.remove(index):
                self._view.show_message(f"Запись для '{deleted_record.service}' удалена!")
            else:
                self._view.show_message("Ошибка при удалении", is_error=True)

    def _generate_password(self) -> None:
        """Генерация пароля"""
        options = self._view.show_generator_menu()

        # Проверка, что хотя бы один тип символов выбран
        if not any([options['uppercase'], options['lowercase'],
                   options['digits'], options['special']]):
            self._view.show_message("Должен быть выбран хотя бы один тип символов", is_error=True)
            return

        password = self._generator.generate(
            length=options['length'],
            use_uppercase=options['uppercase'],
            use_lowercase=options['lowercase'],
            use_digits=options['digits'],
            use_special=options['special']
        )

        self._view.show_generated_password(password)

        if self._view.confirm_action("Сохранить этот пароль?"):
            service = input("Введите название сервиса: ").strip()
            username = input("Введите имя пользователя: ").strip()

            try:
                record = PasswordRecord(service, username, password)
                self._storage.add(record)
                self._view.show_message("Пароль успешно сохранен!")
            except ValueError as e:
                self._view.show_message(str(e), is_error=True)

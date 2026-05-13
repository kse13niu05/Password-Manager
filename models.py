import json
from datetime import datetime
from typing import List, Optional

class PasswordRecord:
    """Модель для хранения записи пароля"""

    def __init__(self, service: str, username: str, password: str, created_at: str = None):
        self._service = service
        self._username = username
        self._password = password
        self._created_at = created_at if created_at else datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Геттеры и сеттеры для инкапсуляции
    @property
    def service(self) -> str:
        return self._service

    @service.setter
    def service(self, value: str):
        if not value or not value.strip():
            raise ValueError("Название сервиса не может быть пустым")
        self._service = value.strip()

    @property
    def username(self) -> str:
        return self._username

    @username.setter
    def username(self, value: str):
        if not value or not value.strip():
            raise ValueError("Имя пользователя не может быть пустым")
        self._username = value.strip()

    @property
    def password(self) -> str:
        return self._password

    @password.setter
    def password(self, value: str):
        if not value or not value.strip():
            raise ValueError("Пароль не может быть пустым")
        self._password = value.strip()

    @property
    def created_at(self) -> str:
        return self._created_at

    def to_dict(self) -> dict:
        """Преобразование в словарь для JSON"""
        return {
            "service": self._service,
            "username": self._username,
            "password": self._password,
            "created_at": self._created_at
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'PasswordRecord':
        """Создание объекта из словаря"""
        return cls(
            service=data["service"],
            username=data["username"],
            password=data["password"],
            created_at=data.get("created_at")
        )

    def __str__(self) -> str:
        return f"Сервис: {self._service} | Логин: {self._username} | Пароль: {self._password} | Создан: {self._created_at}"


class PasswordStorage:
    """Класс для работы с хранилищем паролей (JSON)"""

    def __init__(self, filename: str = "passwords.json"):
        self._filename = filename
        self._passwords: List[PasswordRecord] = []
        self.load()

    def add(self, record: PasswordRecord) -> None:
        """Добавление записи"""
        self._passwords.append(record)
        self.save()

    def remove(self, index: int) -> bool:
        """Удаление записи по индексу"""
        if 0 <= index < len(self._passwords):
            del self._passwords[index]
            self.save()
            return True
        return False

    def get_all(self) -> List[PasswordRecord]:
        """Получение всех записей"""
        return self._passwords.copy()

    def get(self, index: int) -> Optional[PasswordRecord]:
        """Получение записи по индексу"""
        if 0 <= index < len(self._passwords):
            return self._passwords[index]
        return None

    def save(self) -> None:
        """Сохранение в JSON файл"""
        data = [record.to_dict() for record in self._passwords]
        with open(self._filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load(self) -> None:
        """Загрузка из JSON файла"""
        try:
            with open(self._filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self._passwords = [PasswordRecord.from_dict(item) for item in data]
        except FileNotFoundError:
            self._passwords = []
        except json.JSONDecodeError:
            self._passwords = []

    def __len__(self) -> int:
        return len(self._passwords)

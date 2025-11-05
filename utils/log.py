import logging
import os
import uuid
from datetime import datetime
import json
import logging
from typing import Optional
from playwright.sync_api import Page  # Для скриншотов


class TestArtifactsManager:
    def __init__(self, base_path: str = "test_artifacts"):
        """
        Инициализация менеджера артефактов тестов

        :param base_path: Базовый путь для хранения артефактов
        """
        self.base_path = base_path
        self.test_artifacts_dir = None
        self.log_file = None
        self.logger = None

    def setup_test_artifacts(self, test_name: str) -> str:
        """
        Создает структуру папок для артефактов теста

        :param test_name: Имя теста (будет использовано в имени папки)
        :return: Путь к директории с артефактами теста
        """
        # Основная папка с датой
        today = datetime.now().strftime("%Y-%m-%d")
        date_dir = os.path.join(self.base_path, today)
        os.makedirs(date_dir, exist_ok=True)

        # Папка для конкретного теста
        timestamp = datetime.now().strftime("%H-%M-%S")
        test_id = f"{timestamp}_{test_name}_{uuid.uuid4().hex[:8]}"
        self.test_artifacts_dir = os.path.join(date_dir, test_id)
        os.makedirs(self.test_artifacts_dir, exist_ok=True)

        # Настройка логгера
        self.log_file = os.path.join(self.test_artifacts_dir, "test.log")
        self._setup_logger()

        return self.test_artifacts_dir

    def _setup_logger(self):
        """Настройка логгера для теста"""
        self.logger = logging.getLogger(f"test_{uuid.uuid4().hex[:8]}")
        self.logger.setLevel(logging.DEBUG)

        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

        # Логирование в файл
        file_handler = logging.FileHandler(self.log_file)
        file_handler.setFormatter(formatter)
        self.logger.addHandler(file_handler)

        # Логирование в консоль
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)

    def save_screenshot(self, page: Page, name: str = "screenshot") -> str:
        """
        Сохраняет скриншот страницы

        :param page: Объект страницы Playwright
        :param name: Имя файла (без расширения)
        :return: Путь к сохраненному скриншоту
        """
        if not self.test_artifacts_dir:
            raise RuntimeError("Test artifacts directory not setup. Call setup_test_artifacts first.")

        screenshot_path = os.path.join(
            self.test_artifacts_dir,
            f"{name}_{datetime.now().strftime('%H%M%S')}.png"
        )
        page.screenshot(path=screenshot_path, full_page=True)
        self.logger.info(f"Screenshot saved to {screenshot_path}")
        return screenshot_path

    def save_test_result(self, result_data: dict, name: str = "test_result") -> str:
        """
        Сохраняет результаты теста в JSON файл

        :param result_data: Словарь с результатами теста
        :param name: Имя файла (без расширения)
        :return: Путь к сохраненному файлу с результатами
        """
        if not self.test_artifacts_dir:
            raise RuntimeError("Test artifacts directory not setup. Call setup_test_artifacts first.")

        result_path = os.path.join(
            self.test_artifacts_dir,
            f"{name}_{datetime.now().strftime('%H%M%S')}.json"
        )

        with open(result_path, 'w') as f:
            json.dump(result_data, f, indent=2, ensure_ascii=False)

        self.logger.info(f"Test result saved to {result_path}")
        return result_path

    def cleanup(self):
        """Очистка ресурсов (закрытие логгеров)"""
        if self.logger:
            for handler in self.logger.handlers[:]:
                handler.close()
                self.logger.removeHandler(handler)

    def getLogger(self):
        return self.logger

def setup_logger(logs_folder:str):
    """
    Настраивает логгер для записи сообщений в файл и вывода их в консоль.

    :param log_file_path: Путь к файлу журнала
    :return: Логгер
    """
    logger = logging.getLogger()  # Получаем корневой логгер
    logger.setLevel(logging.DEBUG)  # Устанавливаем уровень логирования DEBUG

    # Создаем обработчик для записи в файл
    file_handler = logging.FileHandler(logs_folder+'log.log')
    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s')  # Формат сообщения
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # Создаем обработчик для вывода в консоль
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    return logger

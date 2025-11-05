from playwright.sync_api import sync_playwright
import logging
from functools import wraps
from typing import Optional
from pathlib import Path

logger = logging.getLogger(__name__)


def log_method_name(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.info(f"Вызов метода: {func.__name__}")
        result = func(*args, **kwargs)
        logger.info(f"Метод {func.__name__} завершен")
        return result

    return wrapper


class LicenseLoginPage:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
        self._storage_state_path = Path("auth_storage.json")

    @log_method_name
    def run(self):
        """Запускает Playwright и инициализирует браузер"""
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=False,
            proxy={'server': 'socks5://localhost:1080'}
        )
        return self

    @log_method_name
    def login(self, reuse_context: bool = False):
        """
        Выполняет авторизацию и сохраняет состояние сессии
        :param reuse_context: Если True, попытается использовать сохраненные cookies
        """
        if reuse_context and self._storage_state_path.exists():
            # Используем сохраненную сессию
            self.context = self.browser.new_context(
                storage_state=self._storage_state_path
            )
            self.page = self.context.new_page()
            self.page.goto("https://lk-test.egais.ru/dev")
            logger.info("Использована сохраненная сессия")
        else:
            # Создаем новую сессию
            self.context = self.browser.new_context()
            self.page = self.context.new_page()
            self._perform_login()
            # Сохраняем состояние авторизации
            self.context.storage_state(path=self._storage_state_path)
            logger.info("Создана новая сессия и сохранено состояние")
        return self.page

    def _perform_login(self):
        """Приватный метод для выполнения логина"""
        try:
            self.page.goto("https://lk-test.egais.ru/dev")
            self.page.get_by_label("Login *").click()
            self.page.get_by_label("Login *").fill("wageworker")
            self.page.get_by_label("Password *").click()
            self.page.get_by_label("Password *").fill("GetMeT0kenPlease-246")
            self.page.get_by_role("button", name="Login").click()
            self.page.get_by_role("button", name="").click()
            logger.info("Авторизация выполнена успешно")
        except Exception as e:
            self.logger.error(f"Ошибка авторизации: {str(e)}")
            raise

    @log_method_name
    def close(self):
        """Закрывает все ресурсы"""
        if hasattr(self, 'page') and self.page:
            self.page.close()
        if hasattr(self, 'context') and self.context:
            self.context.close()
        if hasattr(self, 'browser') and self.browser:
            self.browser.close()
        if hasattr(self, 'playwright') and self.playwright:
            self.playwright.stop()
        logger.info("Все ресурсы закрыты")

    def __enter__(self):
        """Поддержка контекстного менеджера"""
        self.run()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Поддержка контекстного менеджера"""
        self.close()
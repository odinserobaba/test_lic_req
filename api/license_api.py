from playwright.sync_api import sync_playwright
import playwright
from utils import log
from functools import wraps
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def log_method_name(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.info(f"Вызов метода: {func.__name__}")
        result = func(*args, **kwargs)
        logger.info(f"Метод {func.__name__} завершен")
        return result

    return wrapper


class API:
    @log_method_name
    def __init__(self,base_url :str):
        self.logger = logging.getLogger(__name__)
        self.logger.info('Initializing API')
        self.base_url = base_url
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=True,
            proxy={'server': 'socks5://localhost:1080'}
        )
        self.context = self.browser.new_context()


    @log_method_name
    def __enter__(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=True,
            proxy={'server': 'socks5://localhost:1080'}
        )
        self.context = self.browser.new_context()
        return self

    @log_method_name
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()

    @log_method_name
    def get(self,url):
        """Выполняет GET-запрос и возвращает данные ответа"""
        if not hasattr(self, 'playwright') or not self.playwright:
            raise RuntimeError("Playwright not initialized. Use context manager.")

        endpoint = self.base_url+url
        self.logger.info(f'Testing endpoint: {endpoint}')
        try:
            request_context = self.playwright.request.new_context(
                proxy={'server': 'socks5://localhost:1080'},
                ignore_https_errors=True
            )
            response = request_context.get(endpoint)

            # Собираем данные ответа до закрытия контекста
            response_data = {
                "status": response.status,
                "headers": dict(response.headers),
                "ok": response.ok
            }
            self.logger.info(f'Testing endpoint response_data:\n {response_data}')
            try:
                response_data["body"] = response.json()
            except:
                response_data["body"] = response.text()

            return response_data

        except Exception as e:
            self.logger.error(f'Request failed: {str(e)}')
            raise
        finally:
            if 'request_context' in locals():
                request_context.dispose()

    @log_method_name
    def navigate(self, license_type: int, request_type: int):
        """Выполняет GET-запрос и возвращает данные ответа"""
        if not hasattr(self, 'playwright') or not self.playwright:
            raise RuntimeError("Playwright not initialized. Use context manager.")

        endpoint = f'http://lk-test.test-kuber-nd.fsrar.ru/api-lc-utm-license/dashboard/license/blocks?licenseTypeCode={license_type}&requestTypeCode={request_type}'
        self.logger.info(f'Testing endpoint: {endpoint}')

        try:
            request_context = self.playwright.request.new_context(
                proxy={'server': 'socks5://localhost:1080'}
            )
            response = request_context.get(endpoint)

            # Собираем данные ответа до закрытия контекста
            response_data = {
                "status": response.status,
                "headers": dict(response.headers),
                "ok": response.ok
            }

            try:
                response_data["body"] = response.json()
            except:
                response_data["body"] = response.text()

            return response_data

        except Exception as e:
            self.logger.error(f'Request failed: {str(e)}')
            raise
        finally:
            if 'request_context' in locals():
                request_context.dispose()
from playwright.sync_api import sync_playwright
import playwright
from utils import log
from functools import wraps
import logging
import re
import os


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


class LicenseOutsideRequest:
    @log_method_name
    def __init__(self,request_id:int,page):
        self.logger = logging.getLogger(__name__)
        self.playwright = None
        self.browser = None
        self.context = None
        self.request_id = request_id
        self.page=page


    def get_log_file_paths(self,logger):
        log_file_paths = []
        # Перебираем все обработчики логгера
        for handler in logger.handlers:
            # Если обработчик является FileHandler, получаем путь к файлу
            if isinstance(handler, logging.FileHandler):
                log_file_paths.append(handler.baseFilename)
        dir_path, old_filename = os.path.split(log_file_paths[0])

        return dir_path

    @log_method_name
    def navigate(self,logger):

        logger.info(f'[LicenseOutsideRequest] LicenseOutsideRequest dev')
        page = self.page
        try:
            # Укажите имя директории, которую хотите создать
            directory_name = "/screenshots/"
            screen_path = self.get_log_file_paths(logger) + directory_name
            # Проверяем, существует ли директория
            if not os.path.exists(self.get_log_file_paths(logger)+directory_name):
                # Если директория не существует, создаем её
                os.makedirs(screen_path)
                logger.info(f"[LicenseOutsideRequest] {directory_name} создана.")
            else:
                logger.info(f"[LicenseOutsideRequest] Директория уже существует.")
            page.goto(f"https://lk-test.egais.ru/cabinet/licenses/inProcess/{self.request_id}")
            logger.info('[LicenseOutsideRequest] Переход к заявлению')
            page.get_by_role("tab", name="Приказ").click()
            logger.info('[LicenseOutsideRequest] Приказ')
            page.get_by_text("Акт", exact=True).click()
            logger.info('[LicenseOutsideRequest] Акт')
            page.get_by_text("Задание", exact=True).click()
            logger.info('[LicenseOutsideRequest] Задание')
            page.wait_for_load_state("networkidle")
            # page.pause()
            # Устанавливаем адреса мест ведения деятельности
            logger.info('[LicenseOutsideRequest] Адреса мест ведения деятельности')
            if page.locator("form").get_by_text("Республика Крым 91").is_visible()==False:
                if page.locator("div").filter(has_text=re.compile(r"^Адреса мест ведения деятельности$")).nth(1).is_visible():
                    logger.info('[LicenseOutsideRequest] Адрес пустой')
                    page.locator("div").filter(has_text=re.compile(r"^Адреса мест ведения деятельности$")).nth(1).click()
                    logger.info('[LicenseOutsideRequest] Адрес пустой - Республика Крым 91')
                    page.get_by_role("option", name="Республика Крым 91").click()
                    page.keyboard.press('Escape')
                    page.screenshot(path=screen_path + 'LicenseOutsideRequest_addres.png')

            # Устанавливаем Межрегиональное управление
            logger.info('[LicenseOutsideRequest] Межрегиональное управление')
            if page.locator("div").filter(has_text=re.compile(r"^Межрегиональное управление \*$")).nth(1).is_visible():
                logger.info('[LicenseOutsideRequest] Устанавливаем Межрегиональное управление')
                page.locator("div").filter(has_text=re.compile(r"^Межрегиональное управление \*$")).nth(1).click()
                logger.info('[LicenseOutsideRequest] Устанавливаем МРУ по ЦФО')
                page.get_by_role("option", name="МРУ по ЦФО").locator("span").click()
                page.keyboard.press('Escape')
                page.screenshot(path=screen_path + 'LicenseOutsideRequest_mru.png')
            # page.pause()

            # Устанавливаем информацию
            logger.info('[LicenseOutsideRequest] Информация, подлежащая отражению в акте оценки')
            if page.locator("div").filter(has_text=re.compile(r"^Информация, подлежащая отражению в акте оценки$")).nth(1).is_visible():
                logger.info('[LicenseOutsideRequest] Устанавливаем Информация, подлежащая отражению в акте оценки')
                page.locator("div").filter(has_text=re.compile(r"^Информация, подлежащая отражению в акте оценки$")).nth(1).click()
                logger.info('[LicenseOutsideRequest] Устанавливаем сведения о месте нахождения крестьянского (фермерского хозяйства);')
                page.get_by_role("option",
                            name="сведения о месте нахождения крестьянского (фермерского хозяйства);").locator(
                    "mat-pseudo-checkbox").click()
                page.keyboard.press('Escape')
                page.screenshot(path=screen_path + 'LicenseOutsideRequest_info.png')
            page.pause()

            logger.info('[LicenseOutsideRequest] Приложение к акту')
            if page.locator("div").filter(has_text=re.compile(r"^Приложение к акту \*$")).nth(1).is_visible():
                page.locator("div").filter(has_text=re.compile(r"^Приложение к акту \*$")).nth(1).click()
                page.get_by_role("option", name="перечень установленного организацией основного технологического оборудования для").locator("span").click()
                page.keyboard.press('Escape')
                page.screenshot(path=screen_path + 'LicenseOutsideRequest_k_aktu.png')

            logger.info('[LicenseOutsideRequest] Срок предоставления до')
            page.get_by_role("textbox", name="Срок предоставления до").fill("2025-06-05")
            page.screenshot(path=screen_path + 'LicenseOutsideRequest_srok.png')
            logger.info('[LicenseOutsideRequest] Срок предоставления до - установлен')

            if page.get_by_role("button", name="Сохранить как черновик").is_visible():
                logger.info('[set_vos] Сохранить как черновик доступно')
                page.screenshot(path=screen_path + 'LicenseOutsideRequest_save.png')
                page.get_by_role("button", name="Сохранить как черновик").click()

        except Exception as e:
            self.logger.error(f'Request failed: {str(e)}')
            raise
        finally:
            logger.info('[LicenseOutsideRequest]   Завершен')
        return page
from playwright.sync_api import sync_playwright
import playwright
from utils import log
from functools import wraps
import logging
import re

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


class LicenseOutsideOrder:
    @log_method_name
    def __init__(self,request_id:int,page):
        self.logger = log.setup_logger('/home/nuanred/PycharmProjects/test_pr/')
        self.logger.info('[LicenseOutsideRequest] Initializing LicenseOutsideOrder')
        self.playwright = None
        self.browser = None
        self.context = None
        self.request_id = request_id
        self.page=page


    @log_method_name
    def navigate(self,logger):

        logger.info(f'[LicenseOutsideOrder] LicenseOutsideOrder dev')
        page = self.page
        try:
            page.goto(f"https://lk-test.egais.ru/cabinet/licenses/inProcess/{self.request_id}")
            logger.debug('[LicenseOutsideOrder] Переход к заявлению')
            page.get_by_role("tab", name="Приказ").click()
            logger.debug('[LicenseOutsideOrder] Приказ')
            page.pause()
            # Устанавливаем адреса мест ведения деятельности
            logger.debug('[LicenseOutsideOrder] Адреса мест ведения деятельности')
            if page.locator("form").get_by_text("Республика Крым 91").is_visible()==False:
                page.pause()
                if page.locator("div").filter(has_text=re.compile(r"^Адреса мест ведения деятельности$")).nth(1).is_visible():
                    page.pause()
                    logger.debug('[LicenseOutsideOrder] Адрес пустой')
                    page.locator("div").filter(has_text=re.compile(r"^Адреса мест ведения деятельности$")).nth(1).click()
                    logger.debug('[LicenseOutsideOrder] Адрес пустой - Республика Крым 91')
                    page.get_by_role("option", name="Республика Крым 91").click()
            page.keyboard.press('Escape')
            page.pause()
            logger.debug('[LicenseOutsideOrder]  ФИО сотрудника')
            if page.get_by_role("textbox", name="ФИО сотрудника, уполномоченного на проведение оценки соответствия").is_visible():
                page.get_by_role("textbox", name="ФИО сотрудника, уполномоченного на проведение оценки соответствия").click()
                page.get_by_role("textbox", name="ФИО сотрудника, уполномоченного на проведение оценки соответствия").fill("Иванов И.И.")
                logger.debug('[LicenseOutsideOrder]  ФИО сотрудника - установлено')
                page.pause()
            else:
                logger.debug('[LicenseOutsideOrder]  ФИО сотрудника - недоступно')
            logger.debug('[LicenseOutsideOrder]  ФИО эксперта')
            if page.get_by_role("textbox", name="ФИО эксперта").is_visible():
                page.get_by_role("textbox", name="ФИО эксперта").click()
                page.get_by_role("textbox", name="ФИО эксперта").fill("Петров П.П.")
                logger.debug('[LicenseOutsideOrder]  ФИО эксперта - установлено')
            else:
                logger.debug('[LicenseOutsideOrder]  ФИО эксперта - недоступно')
            page.pause()

            logger.debug('[LicenseOutsideOrder]  Задачи настоящей оценки')
            if page.get_by_role("textbox", name="Задачи настоящей оценки").is_visible():
                page.get_by_role("textbox", name="Задачи настоящей оценки").click()
                page.get_by_role("textbox", name="Задачи настоящей оценки").fill("Задача оценки - оценить")
                logger.debug('[LicenseOutsideOrder]  Задачи настоящей оценки - установлено')
            else:
                logger.debug('[LicenseOutsideOrder]  Задачи настоящей оценки - недоступно')
            page.pause()

            logger.debug('[LicenseOutsideOrder]  Срок проведения оценки')
            if page.get_by_role("spinbutton", name="Срок проведения оценки").is_visible():
                page.get_by_role("spinbutton", name="Срок проведения оценки").click()
                page.get_by_role("spinbutton", name="Срок проведения оценки").fill("50")
                logger.debug('[LicenseOutsideOrder]  Срок проведения оценки - установлено')
            else:
                logger.debug('[LicenseOutsideOrder]  Срок проведения оценки - недоступно')
            page.pause()

            logger.debug('[LicenseOutsideOrder]  Дата начала проведения оценки соответствия')
            if page.get_by_role("textbox", name="Дата начала проведения оценки соответствия").is_visible():
                page.get_by_role("textbox", name="Дата начала проведения оценки соответствия").fill("2025-05-05")
                logger.debug('[LicenseOutsideOrder]  Дата начала проведения оценки соответствия - установлено')
            else:
                logger.debug('[LicenseOutsideOrder]  Дата начала проведения оценки соответствия - недоступно')
            page.pause()

            logger.debug('[LicenseOutsideOrder]  Дата конца проведения оценки соответствия')
            if page.get_by_role("textbox", name="Дата конца проведения оценки соответствия").is_visible():
                page.get_by_role("textbox", name="Дата конца проведения оценки соответствия").fill("2025-05-05")
                logger.debug('[LicenseOutsideOrder]  Дата конца проведения оценки соответствия - установлено')
            else:
                logger.debug('[LicenseOutsideOrder]  Дата конца проведения оценки соответствия - недоступно')
            page.pause()

            logger.debug('[LicenseOutsideOrder]  Иные нормативные акты')
            if page.get_by_role("textbox", name="Иные нормативные акты").is_visible():
                page.get_by_role("textbox", name="Иные нормативные акты").click()
                page.get_by_role("textbox", name="Иные нормативные акты").fill("Иные нормативные акты")
                logger.debug('[LicenseOutsideOrder]  Иные нормативные акты - установлено')
            else:
                logger.debug('[LicenseOutsideOrder]  Иные нормативные акты - недоступно')
            page.pause()

            if page.get_by_role("button", name="Сохранить как черновик").is_visible():
                logger.debug('[LicenseOutsideOrder] Сохранить как черновик доступно')
                page.get_by_role("button", name="Сохранить как черновик").click()

        except Exception as e:
            self.logger.error(f'Request failed: {str(e)}')
            raise
        finally:
            logger.debug('[LicenseOutsideOrder]   Завершен')
        return page
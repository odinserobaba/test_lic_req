import pytest
import json
from datetime import datetime

from pages.license_outside_order import LicenseOutsideOrder
from pages.license_outside_request import *
from pages.license_login_page import *
from  utils import *
from utils.log import TestArtifactsManager
import csv
from pathlib import Path

# Фикстура для управления артефактами тестов (session-scoped)
@pytest.fixture(scope="session")
def session_artifacts_manager():
    manager = TestArtifactsManager(base_path="../pages/test_results")
    yield manager
    manager.cleanup()


# Фикстура для управления артефактами тестов (function-scoped)
@pytest.fixture
def function_artifacts_manager():
    manager = TestArtifactsManager(base_path="../pages/test_results")
    yield manager
    manager.cleanup()


# Фикстура с сессионным scope для авторизации
@pytest.fixture(scope="session")
def auth_session(session_artifacts_manager):
    """Фикстура создает и сохраняет авторизованную сессию"""
    test_name = "auth_session_setup"
    artifacts_dir = session_artifacts_manager.setup_test_artifacts(test_name)
    logger = session_artifacts_manager.logger
    logger.info("[auth_session] Setting up authenticated session")

    try:
        with LicenseLoginPage() as llp:
            page = llp.login()
            logger.info("[auth_session] Successfully logged in")
            yield page
            logger.info("[auth_session] Session teardown")
    except Exception as e:
        logger.error(f"[auth_session] Error during setup: {str(e)}")
        raise


# Фикстура для отдельных тестов с авторизованной сессией
@pytest.fixture
def logged_in_page(auth_session, function_artifacts_manager):
    """Фикстура для тестов, использующая сохраненную сессию"""
    test_name = "logged_in_page"
    artifacts_dir = function_artifacts_manager.setup_test_artifacts(test_name)
    logger = function_artifacts_manager.logger
    logger.info("[logged_in_page] Using existing session")

    try:
        auth_session.bring_to_front()
        yield auth_session
    except Exception as e:
        logger.error(f"[logged_in_page] Error: {str(e)}")
        raise




# @pytest.mark.parametrize("test_license_login_page")
def test_license_outside_order(logged_in_page, function_artifacts_manager):
    """Тестирование комбинаций блоков лицензий с авторизованной сессией"""
    # Настройка артефактов теста
    test_name = "test_license_outside_order"
    artifacts_dir = function_artifacts_manager.setup_test_artifacts(test_name)
    logger = function_artifacts_manager.logger
    logger.info("[test_license_outside_order] Starting test with authenticated session")

    try:
        # Используем уже авторизованную страницу из фикстуры logged_in_page
        lor = LicenseOutsideOrder(234339, logged_in_page)
        lor.navigate(logger)
        logger.info("[test_license_outside_order] Test operations completed")

    except Exception as e:
        logger.error(f"[test_license_outside_order] Error: {str(e)}")
        raise
    finally:
        logger.info("[test_license_outside_order] Test completed")



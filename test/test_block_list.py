import pytest
import json
from datetime import datetime
from utils.log import TestArtifactsManager
import csv
from pathlib import Path

class ResultsTable:
    def __init__(self, base_path="test_results"):
        self.base_path = Path(base_path)
        self.results_file = self.base_path / "results_summary.csv"
        self._ensure_directory()
        self._init_results_file()

    def _ensure_directory(self):
        self.base_path.mkdir(exist_ok=True)

    def _init_results_file(self):
        if not self.results_file.exists():
            with open(self.results_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([
                    'timestamp', 'test_name', 'request_type', 'license_type',
                    'status', 'response_status', 'response_body', 'error'
                ])

    def add_result(self, result):
        # Форматируем тело ответа для удобного отображения в CSV
        response_body = result.get('response_data', '')
        if isinstance(response_body, (dict, list)):
            response_body = json.dumps(response_body, ensure_ascii=False, indent=2)
        elif response_body is None:
            response_body = ''

        with open(self.results_file, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([
                result.get('timestamp', ''),
                result.get('test_case', ''),
                result.get('request_type', ''),
                result.get('license_type', ''),
                result.get('status', ''),
                result.get('response_status', ''),
                response_body[:10000],  # Ограничиваем размер для CSV
                result.get('error', '')[:1000]  # Ограничиваем размер ошибки
            ])

@pytest.fixture
def artifacts_manager():
    manager = TestArtifactsManager(base_path="../pages/test_results")
    yield manager
    manager.cleanup()

def write_result_to_file(result,path):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"{path}/test_results_{timestamp}.json"
    with open(filename, 'a') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        f.write('\n')


def generate_test_cases():
    # Упрощенный набор тестовых случаев для демонстрации
    lst = []
    for x in (2,4,7):
        for y in (1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17):
            lst.append((x,y))
    return lst


@pytest.mark.parametrize("request_type,license_type", generate_test_cases())
def test_block_combinations(request_type, license_type, artifacts_manager):
    """Тестирование комбинаций блоков лицензий"""
    # Настройка артефактов теста
    test_name = f"test_block_combinations_{request_type}_{license_type}"
    artifacts_dir = artifacts_manager.setup_test_artifacts(test_name)

    # Получаем логгер из менеджера
    logger = artifacts_manager.logger
    logger.info(f"Starting test with request_type={request_type}, license_type={license_type}")

    result = {
        "test_case": test_name,
        "request_type": request_type,
        "license_type": license_type,
        "timestamp": datetime.now().isoformat(),
        "status": "started"
    }

    try:
        with LicenseBlockList() as block:
            response_data = block.navigate(license_type, request_type)

            logger.info(f"Response status: {response_data['status']}")

            result.update({
                "response_status": response_data["status"],
                "response_data": response_data["body"],
                "status": "passed" if response_data["ok"] else "failed",
            })

            if not response_data["ok"]:
                error_msg = f"Request failed with status {response_data['status']}"
                logger.error(error_msg)
                result["error"] = error_msg

    except Exception as e:
        error_msg = str(e)
        logger.error(f"Test failed: {error_msg}")
        result.update({
            "status": "error",
            "error": error_msg
        })
        raise  # Пробрасываем исключение дальше для pytest
    finally:
        # Сохраняем результаты через менеджер артефактов
        artifacts_manager.save_test_result(result)

        # Дополнительная проверка для pytest
        if result["status"] not in ["passed", "started"]:
            pytest.fail(result.get("error", "Unknown error"))


def test_block_combinations_from_one_file(request_type, license_type, artifacts_manager):
    """Тестирование комбинаций блоков лицензий"""
    # Настройка артефактов теста
    test_name = f"test_block_combinations_from_one_file{request_type}_{license_type}"
    artifacts_dir = artifacts_manager.setup_test_artifacts(test_name)

    # Получаем логгер из менеджера
    logger = artifacts_manager.logger
    logger.info(f"Starting test with request_type={request_type}, license_type={license_type}")

    result = {
        "test_case": test_name,
        "request_type": request_type,
        "license_type": license_type,
        "timestamp": datetime.now().isoformat(),
        "status": "started"
    }

    try:
        with LicenseBlockList() as block:
            response_data = block.navigate(license_type, request_type)

            logger.info(f"Response status: {response_data['status']}")

            result.update({
                "response_status": response_data["status"],
                "response_data": response_data["body"],
                "status": "passed" if response_data["ok"] else "failed"
            })

            if not response_data["ok"]:
                error_msg = f"Request failed with status {response_data['status']}"
                logger.error(error_msg)
                result["error"] = error_msg

    except Exception as e:
        error_msg = str(e)
        logger.error(f"Test failed: {error_msg}")
        result.update({
            "status": "error",
            "error": error_msg
        })
        raise  # Пробрасываем исключение дальше для pytest
    finally:
        # Сохраняем результаты через менеджер артефактов
        artifacts_manager.save_test_result(result)

        # Дополнительная проверка для pytest
        if result["status"] not in ["passed", "started"]:
            pytest.fail(result.get("error", "Unknown error"))


@pytest.fixture(scope="session")
def results_table():
    return ResultsTable()

# Тестирование комбинаций блоков лицензий с записью в общую таблицу
@pytest.mark.parametrize("request_type,license_type", generate_test_cases())
def test_block_combinations_one_table(request_type, license_type, artifacts_manager, results_table):
    """Тестирование комбинаций блоков лицензий с записью в общую таблицу"""
    test_name = f"test_block_combinations_{request_type}_{license_type}"
    artifacts_manager.setup_test_artifacts(test_name)
    logger = artifacts_manager.logger

    result = {
        "test_case": test_name,
        "request_type": request_type,
        "license_type": license_type,
        "timestamp": datetime.now().isoformat(),
        "status": "started"
    }

    try:
        with LicenseBlockList() as block:
            start_time = datetime.now()
            response_data = block.navigate(license_type, request_type)
            response_time = (datetime.now() - start_time).total_seconds()

            result.update({
                "response_status": response_data["status"],
                "response_data": response_data["body"],
                "response_time": response_time,
                "status": "passed" if response_data["ok"] else "failed"
            })

            if not response_data["ok"]:
                result["error"] = f"Status {response_data['status']}"

    except Exception as e:
        result.update({
            "status": "error",
            "error": str(e)
        })
        raise
    finally:
        artifacts_manager.save_test_result(result)
        results_table.add_result(result)

        if result["status"] not in ["passed", "started"]:
            pytest.fail(result.get("error", "Unknown error"))

import pytest
from playwright.sync_api import Page


def pytest_addoption(parser):
    """Добавление кастомных опций командной строки"""
    parser.addoption(
        "--browser",
        action="store",
        default="chromium",
        help="Браузер для тестов: chromium, firefox, webkit",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Запуск в headless режиме",
    )


@pytest.fixture(scope="session")
def browser_type_launch_args(pytestconfig):
    """Аргументы для запуска браузера"""
    return {
        "headless": pytestconfig.getoption("--headless"),
        "slow_mo": 100,  # Замедление для наглядности
    }


@pytest.fixture(scope="session")
def browser_context_args():
    """Аргументы контекста браузера"""
    return {
        "viewport": {"width": 1920, "height": 1080},
        "ignore_https_errors": True,
    }


@pytest.fixture
def page(context):
    """Фикстура для Page"""
    page = context.new_page()
    yield page
    page.close()

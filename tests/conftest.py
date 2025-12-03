import pytest  # Импортируем pytest для создания тестовых фикстур
from playwright.sync_api import (
    sync_playwright,
)  # Импортируем Playwright для управления браузером


@pytest.fixture(
    scope="session"
)  # Фикстура с областью видимости "session" - запускается один раз для всех тестов
def browser():
    """Создает и запускает экземпляр браузера для всех тестов в сессии."""
    # Используем менеджер контекста sync_playwright для работы с Playwright
    with sync_playwright() as p:
        # Запускаем браузер Chromium в режиме с отображением (headless=False)
        browser = p.chromium.launch(headless=False)
        # Передаем управление браузером тестам
        yield browser
        # После завершения всех тестов закрываем браузер
        browser.close()


@pytest.fixture  # Фикстура без указания scope - создается заново для каждого теста
def page(browser):
    """Создает новую страницу (вкладку) в браузере для каждого теста."""
    # Создаем новую страницу в браузере
    page = browser.new_page()
    # Передаем управление страницей тесту
    yield page
    # После завершения теста закрываем страницу
    page.close()

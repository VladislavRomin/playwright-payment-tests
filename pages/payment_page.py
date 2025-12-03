from playwright.sync_api import (
    Page,
)  # Импорт Page из Playwright для работы с веб-страницами
import time  # Для добавления пауз в выполнении теста
import random  # Для генерации случайных данных
import string  # Для работы со строками при генерации email


class PaymentPage:
    """Page Object Model для страницы оплаты.
    Содержит все методы для взаимодействия с элементами страницы."""

    def __init__(self, page: Page):
        """Инициализация класса с объектом страницы Playwright."""
        self.page = page  # Сохраняем объект страницы для использования во всех методах

    def open(self):
        """Открывает страницу оплаты."""
        # Переходим по URL страницы оплаты
        self.page.goto("https://dev.anysports.tv/v2/ru/payment/create/677")
        # Ждем 2 секунды для загрузки страницы
        time.sleep(2)

    def generate_email(self):
        """Генерирует случайный email для каждого теста."""
        # Создаем случайную строку из 8 букв нижнего регистра
        random_part = "".join(random.choices(string.ascii_lowercase, k=8))
        # Формируем email в формате test_случайнаячасть@mail.com
        return f"test_{random_part}@mail.com"

    def fill_form(self):
        """Заполняет форму заказа личными данными."""
        # Генерируем случайный email
        email = self.generate_email()

        # Заполняем поле "Имя" значением "Вероника"
        self.page.get_by_placeholder("Вероника").fill("Вероника")
        time.sleep(0.5)  # Пауза для стабильности теста

        # Заполняем поле "Email" сгенерированным email
        self.page.get_by_placeholder("test@mail.ru").fill(email)
        time.sleep(0.5)

        # Заполняем поле "Телефон" тестовым номером
        self.page.get_by_placeholder("(912) 345-67-89").fill("89216789900")
        time.sleep(1)

        # Возвращаем использованный email для логирования
        return email

    def click_visa(self):
        """Выбирает способ оплаты картой VISA."""
        # Кликаем по элементу с id="foreign-cards-button" (блок VISA)
        self.page.locator("#foreign-cards-button").click()
        # Ждем 3 секунды для загрузки Stripe iframe
        time.sleep(3)

    def fill_card(self):
        """Заполняет данные банковской карты в Stripe форме."""
        # Заполняем поле номера карты тестовым номером 4242...
        self.page.get_by_role("textbox", name="Номер карты").fill("4242424242424242")
        time.sleep(0.5)

        # Заполняем поле срока действия карты
        self.page.get_by_role("textbox", name="Срок окончания действия").fill("06 / 27")
        time.sleep(0.5)

        # Заполняем поле CVV/CVC кода
        self.page.get_by_role("textbox", name="Код CVV/CVC").fill("333")
        time.sleep(0.5)

        # Заполняем поле имени владельца карты
        self.page.get_by_role("textbox", name="Имя владельца карты").fill("Вероника")
        time.sleep(1)

    def click_pay(self):
        """Нажимает кнопку для отправки оплаты."""
        # Кликаем по кнопке "Подписаться" (оплатить)
        self.page.get_by_test_id("hosted-payment-submit-button").click()
        # Ждем 5 секунд для обработки платежа
        time.sleep(5)

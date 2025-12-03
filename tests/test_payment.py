import pytest
import time
from pages.payment_page import PaymentPage


class TestPayment:
    def test_successful_payment(self, page):
        """Позитивный тест оплаты"""
        payment = PaymentPage(page)

        # 1. Открыть
        payment.open()

        # 2. Заполнить форму
        email = payment.fill_form()
        print(f"Использован email: {email}")

        # 3. Нажать VISA
        payment.click_visa()

        # 4. Заполнить карту
        payment.fill_card()

        # 5. Оплатить
        payment.click_pay()

        # 6. Ждем и проверяем успех
        time.sleep(15)

        # Проверяем что есть заголовок
        title = page.locator("h2.upsell-title")
        assert title.is_visible(), "Не нашли заголовок страницы"

        print("Тест прошел успешно")

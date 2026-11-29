import os

import pytest

pytest.importorskip("selenium")
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


pytestmark = pytest.mark.browser


def test_yandex_authorization():
    login = os.getenv('YANDEX_LOGIN')
    password = os.getenv('YANDEX_PASSWORD')
    if not login or not password:
        pytest.skip('Укажите YANDEX_LOGIN и YANDEX_PASSWORD')

    driver = webdriver.Chrome()
    try:
        driver.get('https://passport.yandex.ru/auth/')
        wait = WebDriverWait(driver, 20)

        login_input = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, 'input[name="login"], #passp-field-login')
            )
        )
        login_input.send_keys(login, Keys.ENTER)

        password_input = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, 'input[name="passwd"], input[type="password"]')
            )
        )
        password_input.send_keys(password, Keys.ENTER)

        wait.until(
            lambda browser: (
                'passport.yandex.ru/profile' in browser.current_url
                or 'id.yandex.ru' in browser.current_url
            )
        )
    finally:
        driver.quit()

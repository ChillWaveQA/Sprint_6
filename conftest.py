import random

import pytest
from selenium import webdriver

from data import ADDRESSES, LAST_NAMES, NAMES
from generators import GenerateNumber


@pytest.fixture
def driver():
    browser = webdriver.Firefox()
    browser.maximize_window()
    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def random_personal_data():
    return {
        "name": random.choice(NAMES),
        "last_name": random.choice(LAST_NAMES),
        "address": random.choice(ADDRESSES),
        "phone_number": GenerateNumber.generate_phone_number()
    }

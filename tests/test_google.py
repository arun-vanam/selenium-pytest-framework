import time

from selenium import webdriver


def test_open_google():
    driver= webdriver.Chrome()
    driver.get("https://www.google.com")
    time.sleep(5)
    assert "Google" in driver.title
    driver.close()
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import os


def get_chrome_driver(headless=True):
    options = Options()

    if headless:
        options.add_argument("--headless=new")

    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-software-rasterizer")


    # 👇 IMPORTANT: point to Chrome-for-Testing binary
    chrome_binary = os.path.join(
        os.getcwd(), "browsers", "chrome-win64", "chrome.exe"
    )
    options.binary_location = chrome_binary

    driver_path = os.path.join(
        os.getcwd(), "drivers", "chromedriver.exe"
    )
    service = Service(driver_path)

    driver = webdriver.Chrome(service=service, options=options)
    driver.set_page_load_timeout(30)

    return driver
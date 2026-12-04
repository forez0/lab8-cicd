"""Behave hooks: headless Chrome setup and screenshots on failure."""
import os
import sys
from pathlib import Path

import allure
from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

# Робимо пакет pages доступним для кроків при локальному запуску
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

CHROMIUM_BINARY = "/usr/bin/chromium"
CHROMEDRIVER = "/usr/bin/chromedriver"


def build_options():
    options = Options()
    if os.getenv("HEADLESS", "true").lower() != "false":
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    return options


def create_driver():
    options = build_options()
    if os.path.exists(CHROMEDRIVER):
        # Docker / Jenkins: Chromium і chromedriver встановлені через apt
        options.binary_location = CHROMIUM_BINARY
        return webdriver.Chrome(service=Service(CHROMEDRIVER), options=options)
    # Локально: Selenium Manager сам знайде Chrome і потрібний драйвер
    return webdriver.Chrome(options=options)


def before_scenario(context, _scenario):
    context.driver = create_driver()
    context.driver.implicitly_wait(2)


def after_step(context, step):
    if step.status == "failed" and hasattr(context, "driver"):
        allure.attach(
            context.driver.get_screenshot_as_png(),
            name=f"screenshot - {step.name}",
            attachment_type=AttachmentType.PNG,
        )


def after_scenario(context, _scenario):
    if hasattr(context, "driver"):
        context.driver.quit()

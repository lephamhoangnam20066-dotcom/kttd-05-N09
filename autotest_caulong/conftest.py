import os
import re
from datetime import datetime

import pytest
from pytest_html import extras as html_extras
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

import config
from pages.login_page import LoginPage

# Ung dung gioi han 40 lan dang nhap / 15 phut / IP, nen trong mot lan chay
# moi tai khoan chi dang nhap mot lan roi dung lai cookie phien.
_SESSIONS = {}


def pytest_configure():
    # Khong khai bao tham so: hook chi chap nhan dung ten "config", ma ten do
    # trung voi module config da import o tren.
    os.makedirs("reports/screenshots", exist_ok=True)


@pytest.fixture
def driver():
    opts = Options()
    if config.HEADLESS:
        opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1440,900")
    opts.add_argument("--lang=vi-VN")
    opts.add_argument("--disable-gpu")
    drv = webdriver.Chrome(options=opts)  # Selenium Manager tu tai chromedriver
    drv.implicitly_wait(0)  # chi dung cho cho tuong minh (WebDriverWait) de de debug
    yield drv
    drv.quit()


@pytest.fixture
def password():
    if not config.DEMO_PASSWORD:
        pytest.skip("Chua dat bien moi truong CL_DEMO_PASSWORD")
    return config.DEMO_PASSWORD


@pytest.fixture
def login_as(driver, password):
    """Dung: login_as('owner1'). Moi test dung mot trinh duyet moi.
    fresh=True: bat buoc dang nhap qua giao dien (test dang nhap/dang xuat)."""
    def _do(key, fresh=False):
        page = LoginPage(driver)
        if not fresh and key in _SESSIONS:
            page.load()  # phai dang o dung mien truoc khi them cookie
            for cookie in _SESSIONS[key]:
                driver.add_cookie({k: v for k, v in cookie.items() if k != "domain"})
            return page
        page.login(config.ACCOUNTS[key], password)
        page.wait_until_logged_in()
        if not fresh:
            _SESSIONS[key] = driver.get_cookies()
        return page
    return _do


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and (report.failed or hasattr(report, "wasxfail")):
        drv = item.funcargs.get("driver")
        if drv is not None:
            stamp = datetime.now().strftime("%H%M%S")
            name = re.sub(r"[^A-Za-z0-9_-]", "_", item.name)
            path = f"reports/screenshots/{name}_{stamp}.png"
            try:
                drv.save_screenshot(path)
                # Nhung anh vao bao cao HTML (base64 de tep self-contained van xem duoc)
                image = html_extras.png(drv.get_screenshot_as_base64())
                report.extras = getattr(report, "extras", []) + [image]
            except Exception:
                pass

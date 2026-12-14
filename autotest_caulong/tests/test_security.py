import urllib.request

import pytest
from selenium.webdriver.common.by import By

import config
from pages.search_page import SearchPage


@pytest.mark.tc("TC-185")
def test_home_page_sets_security_headers():
    """Chi can doc phan hoi HTTP, khong can trinh duyet."""
    with urllib.request.urlopen(config.BASE_URL + "/") as r:
        headers = {k.lower(): v for k, v in r.headers.items()}
    csp = headers.get("content-security-policy", "")
    assert csp
    assert headers.get("x-content-type-options", "").lower() == "nosniff"
    assert "x-frame-options" in headers or "frame-ancestors" in csp
    assert "referrer-policy" in headers


@pytest.mark.tc("TC-037")
@pytest.mark.parametrize("payload", [
    "<img src=x onerror=document.title='XSS'>",
    "<b>xss-bold</b>",
    "' OR 1=1 --",
    "%%%",
], ids=["img-onerror", "html-tag", "sql-like", "percent"])
def test_special_search_query_is_safe(driver, payload):
    page = SearchPage(driver).load(q=payload)
    assert page.has_text("Tìm sân cầu lông")  # trang hien binh thuong, khong phai trang loi
    assert driver.title != "XSS"
    assert not driver.find_elements(By.CSS_SELECTOR, "main img[src='x']")
    assert not driver.find_elements(By.XPATH, "//main//b[.='xss-bold']")

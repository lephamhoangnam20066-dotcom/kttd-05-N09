import pytest
from selenium.webdriver.common.by import By

from pages.base_page import BasePage

TOGGLE = (By.CSS_SELECTOR, "header button[aria-label='Đổi giao diện sáng/tối']")


def _theme(driver):
    classes = driver.find_element(By.TAG_NAME, "html").get_attribute("class").split()
    return "dark" if "dark" in classes else "light"


@pytest.mark.tc("TC-181")
def test_theme_switch_is_remembered(driver):
    page = BasePage(driver).open("/search")
    before = _theme(driver)

    def switched(d):
        if _theme(d) != before:
            return True
        page.click(TOGGLE)  # bam truoc khi trang san sang se khong an, nen thu lai
        return False

    page.wait.until(switched, "giao dien khong doi")
    after = _theme(driver)
    driver.refresh()
    page.wait.until(lambda d: _theme(d) == after, "tai lai trang thi mat lua chon")
    page.open("/guide")
    page.wait.until(lambda d: _theme(d) == after, "sang trang khac thi mat lua chon")

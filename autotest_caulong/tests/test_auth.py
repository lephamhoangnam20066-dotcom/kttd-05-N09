import pytest
from selenium.webdriver.common.by import By

import config
from pages.base_page import BasePage
from pages.login_page import LoginPage

WRONG_LOGIN_MESSAGE = "Email/số điện thoại hoặc mật khẩu không đúng"


def _login_error(driver, identifier):
    page = LoginPage(driver).login(identifier, "Sai-mat-khau-1")
    # URL luc nay von da la /login nen khong dung de cho; phai cho den khi thong bao loi co chu
    message = page.wait.until(lambda d: page.error_text(), "Khong thay thong bao loi dang nhap")
    assert "/login" in driver.current_url
    return message


@pytest.mark.smoke
@pytest.mark.tc("TC-010")
def test_login_success_customer(driver, login_as):
    login_as("customer1", fresh=True)
    assert "/login" not in driver.current_url


@pytest.mark.tc("TC-012")
def test_login_wrong_password_stays_on_login(driver):
    assert WRONG_LOGIN_MESSAGE in _login_error(driver, config.ACCOUNTS["customer1"])


@pytest.mark.tc("TC-013")
def test_login_unknown_account_shows_same_message(driver):
    # Cung thong bao nhu khi sai mat khau: khong lo email co ton tai hay khong
    assert WRONG_LOGIN_MESSAGE in _login_error(driver, "khong.ton.tai@example.com")


@pytest.mark.parametrize("path", [
    pytest.param("/account", marks=pytest.mark.tc("TC-016")),
    pytest.param("/owner", marks=pytest.mark.tc("TC-016")),
    pytest.param("/admin", marks=pytest.mark.tc("TC-024")),
])
def test_protected_area_redirects_anonymous_to_login(driver, path):
    page = BasePage(driver).open(path)
    page.wait.until(lambda d: "/login" in d.current_url)


@pytest.mark.tc("TC-025")
@pytest.mark.parametrize("path", ["/admin", "/admin/emails"])
def test_customer_cannot_open_admin_area(driver, login_as, path):
    login_as("customer1")
    page = BasePage(driver).open(path)
    page.wait.until(lambda d: "/forbidden" in d.current_url or "/login" in d.current_url)


@pytest.mark.tc("TC-015")
def test_logout_via_account_menu(driver, login_as):
    login_as("customer1", fresh=True)  # phien rieng vi dang xuat se huy phien
    page = BasePage(driver)
    page.open("/account")
    # Nut menu tai khoan khong co aria-label (nut chuong thong bao thi co)
    account_menu = (By.CSS_SELECTOR, "header button[aria-haspopup]:not([aria-label])")
    logout = (By.XPATH, "//*[@role='menuitem' and contains(., 'Đăng xuất')]")

    def menu_open(d):
        if d.find_elements(*logout):
            return True
        page.click(account_menu)  # bam truoc khi trang san sang se khong an, nen thu lai
        return False

    page.wait.until(menu_open, "khong mo duoc menu tai khoan")
    page.click(logout)
    page.wait.until(lambda d: d.current_url.rstrip("/") == config.BASE_URL)
    driver.back()
    page.wait.until(lambda d: "/login" in d.current_url or d.current_url.rstrip("/") == config.BASE_URL)
    page.open("/account")
    page.wait.until(lambda d: "/login" in d.current_url)

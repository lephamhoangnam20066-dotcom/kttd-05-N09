"""Dang ky tai khoan. TC-001 tao that mot tai khoan test.<ngay gio>@example.com (chi chay tren
moi truong thu nghiem); cac truong hop con lai bi tu choi nen khong tao gi.
Luu y: ung dung gioi han 10 lan dang ky/gio/IP."""
from datetime import datetime

import pytest

import config
from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage

# Gia tri dien form de thu, khong phai mat khau cua tai khoan nao
FORM_PASSWORD = "Kiemthu123"
NAME = "Khach Test Tu Dong"


def _assert_rejected(page, message):
    assert page.has_text(message), f"khong thay thong bao: {message}"
    assert "/register" in page.driver.current_url


@pytest.mark.tc("TC-001")
def test_register_new_customer_can_log_in(driver):
    email = f"test.{datetime.now():%Y%m%d%H%M%S}@example.com"
    page = RegisterPage(driver).register(NAME, email, FORM_PASSWORD)
    page.wait.until(lambda d: "/account" in d.current_url)
    # Dang nhap lai bang tai khoan vua tao, tren phien sach
    driver.delete_all_cookies()
    LoginPage(driver).login(email, FORM_PASSWORD).wait_until_logged_in()
    admin = BasePage(driver).open("/admin")  # vai tro CUSTOMER: khong vao duoc khu quan tri
    admin.wait.until(lambda d: "/forbidden" in d.current_url)


@pytest.mark.tc("TC-002")
def test_register_existing_email_is_rejected(driver):
    page = RegisterPage(driver).register(NAME, config.ACCOUNTS["customer1"], FORM_PASSWORD)
    _assert_rejected(page, "Email này đã được đăng ký")


@pytest.mark.tc("TC-003")
def test_register_invalid_email_is_rejected(driver):
    page = RegisterPage(driver).register(NAME, "abc.example.com", FORM_PASSWORD)
    _assert_rejected(page, "Email không hợp lệ")


@pytest.mark.tc("TC-004")
def test_register_password_mismatch_is_rejected(driver):
    page = RegisterPage(driver).register(NAME, "test.mismatch@example.com", FORM_PASSWORD,
                                         confirm=FORM_PASSWORD + "x")
    _assert_rejected(page, "Mật khẩu nhập lại không khớp")


@pytest.mark.tc("TC-005")
def test_register_without_terms_is_rejected(driver):
    page = RegisterPage(driver).register(NAME, "test.noterms@example.com", FORM_PASSWORD,
                                         accept_terms=False)
    _assert_rejected(page, "Bạn cần đồng ý với điều khoản sử dụng")

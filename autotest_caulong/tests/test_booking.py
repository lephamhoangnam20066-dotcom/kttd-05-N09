from datetime import date, timedelta
from urllib.parse import unquote

import pytest
from selenium.webdriver.common.by import By

import config
from pages.base_page import BasePage
from pages.booking_page import BookingDetailPage, BookingFormPage
from pages.login_page import LoginPage
from pages.venue_page import VenuePage

SLUG = config.VENUE_AUTO_PAY_AT_VENUE


def _day(offset):
    return (date.today() + timedelta(days=offset)).isoformat()


def _free_slot(venue):
    slot = venue.find_free_hour(SLUG)
    if slot is None:
        pytest.skip("Khong con khung 60 phut nao trong")
    return slot


def _select_free_slot(driver):
    venue = VenuePage(driver)
    day, court, start, end = _free_slot(venue)
    venue.select_range(court, start, end)
    return venue, day, court, start, end


@pytest.mark.tc("TC-052")
def test_book_court_pay_at_venue_creates_confirmed_order(driver, login_as):
    """Dat san 60 phut o co so tu dong xac nhan, tra tai san -> 'Da xac nhan' + 'Chua thanh toan'.
    Tao du lieu that: chi chay tren moi truong thu nghiem. Don duoc huy o cuoi test."""
    login_as("customer1")
    venue, day, court, start, _ = _select_free_slot(driver)
    venue.click_book()
    form = BookingFormPage(driver)
    form.fill(name="Khach Test Tu Dong", phone="0912345678")
    form.choose_payment("CASH")
    form.submit()
    code = form.booking_code_from_url()
    detail = BookingDetailPage(driver)
    try:
        detail.load(code)
        assert detail.has_text("Đã xác nhận")
        assert detail.has_text("Chưa thanh toán")
        # Danh sach chia 10 don/trang nen tim theo ma
        history = detail.open(f"/account/bookings?q={code}")
        history.visible((By.CSS_SELECTOR, f"main a[href='/account/bookings/{code}']"))
        venue.load(SLUG, date=day).wait_for_grid()
        assert "Đã đặt" in venue.cell_label(court, start)[1]
    finally:
        detail.load(code).cancel()


@pytest.mark.tc("TC-048")
def test_guest_must_log_in_then_returns_to_booking(driver, password):
    venue, _, _, start, end = _select_free_slot(driver)
    venue.click_book()
    login = LoginPage(driver)
    login.wait.until(lambda d: "/login" in d.current_url and "next=" in d.current_url)
    login.submit(config.ACCOUNTS["customer1"], password)
    login.wait.until(lambda d: "/login" not in d.current_url and "/book?" in d.current_url)
    assert login.has_text("Xác nhận đặt sân")
    assert login.has_text(f"{start}–{end}")


@pytest.mark.tc("TC-065")
def test_booking_url_requires_login(driver):
    venue = _select_free_slot(driver)[0]
    driver.get(venue.booking_href())
    venue.wait.until(lambda d: "/login" in d.current_url and "next=" in d.current_url)
    assert "/book?" in unquote(driver.current_url)


@pytest.mark.tc("TC-061")
def test_past_date_is_rejected(driver, login_as):
    login_as("customer1")
    venue, day = _select_free_slot(driver)[:2]
    driver.get(venue.booking_href().replace(f"date={day}", f"date={_day(-1)}"))
    form = BookingFormPage(driver)
    assert form.has_text("Khung giờ này đã qua")
    assert not driver.find_element(*form.SUBMIT).is_enabled()


def _open_booking_with_court(driver, court):
    return BasePage(driver).open(
        f"/venues/{SLUG}/book?court={court}&date={_day(3)}&start=10:00&dur=60")


@pytest.mark.tc("TC-066")
def test_unknown_court_id_shows_friendly_message(driver, login_as):
    login_as("customer1")
    page = _open_booking_with_court(driver, "00000000-0000-0000-0000-000000000000")
    assert page.has_text("Chưa chọn khung giờ")


@pytest.mark.tc("TC-066")
@pytest.mark.xfail(strict=True, raises=AssertionError,
                   reason="BUG-001: court khong phai UUID lam may chu loi")
@pytest.mark.parametrize("court", ["abc", "999999"])
def test_malformed_court_param_is_handled(driver, login_as, court):
    """Khi BUG-001 duoc sua, test se bao XPASS (that bai) de nhac go danh dau xfail."""
    login_as("customer1")
    page = _open_booking_with_court(driver, court)
    assert page.has_text("Chưa chọn khung giờ")

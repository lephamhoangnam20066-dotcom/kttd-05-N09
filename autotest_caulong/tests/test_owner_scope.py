import pytest

from pages.base_page import BasePage
from pages.owner_bookings_page import OwnerBookingsPage


@pytest.mark.tc("TC-030")
def test_staff_cannot_open_venue_management(driver, login_as):
    login_as("staff1")
    page = BasePage(driver).open("/owner/venues")
    page.wait.until(lambda d: "/forbidden" in d.current_url)


@pytest.mark.tc("TC-030")
def test_staff_revenue_report_requires_permission(driver, login_as):
    login_as("staff1")
    page = BasePage(driver).open("/owner/reports")
    assert page.has_text("chưa được cấp quyền xem báo cáo doanh thu")


@pytest.mark.tc("TC-031")
def test_support_banner_page_is_read_only(driver, login_as):
    login_as("support")
    page = BasePage(driver).open("/admin/content?tab=banners")
    assert page.has_text("chỉ xem")
    assert not driver.find_elements("xpath", "//button[contains(., 'Thêm banner') or contains(., 'Tạo banner')]")


@pytest.mark.tc("TC-193")
@pytest.mark.parametrize("path,message", [
    ("/admin/audit", "Chỉ quản trị viên mới xem được nhật ký hoạt động"),
    ("/admin/settings", "Chỉ quản trị viên mới đổi được cấu hình"),
    ("/admin/payments", "Bạn không có quyền xem tài chính"),
])
def test_support_blocked_from_admin_only_pages(driver, login_as, path, message):
    login_as("support")
    assert BasePage(driver).open(path).has_text(message)


@pytest.mark.tc("TC-194")
def test_owner_bookings_page_loads_for_owner(driver, login_as):
    login_as("owner1")
    page = OwnerBookingsPage(driver).load()
    assert page.has_text("Đơn đặt sân")

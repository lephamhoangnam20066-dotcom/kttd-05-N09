from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SupportTicketPage(BasePage):
    """Khach: /account/support (tao phieu). Ho tro vien: /admin/tickets/<ma>."""

    def load(self):
        return self.open("/account/support")

    def create_ticket(self, title, description, category="PAYMENT", booking_code=""):
        from selenium.webdriver.support.ui import Select
        Select(self.visible((By.XPATH, "//label[contains(., 'Loại vấn đề')]/following::select[1]"))).select_by_value(category)
        if booking_code:
            self.type(self.by_label("Mã đơn liên quan"), booking_code)
        self.type(self.by_label("Tiêu đề"), title)
        self.type(self.by_label("Mô tả chi tiết"), description)
        self.click(self.button("Gửi phiếu hỗ trợ"))
        self.wait.until(lambda d: "/account/support/TK-" in d.current_url)
        return self.driver.current_url.split("/account/support/")[-1].split("?")[0]

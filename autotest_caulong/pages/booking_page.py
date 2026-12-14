from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class BookingFormPage(BasePage):
    CONTACT_NAME = (By.NAME, "contactName")
    CONTACT_PHONE = (By.NAME, "contactPhone")
    CONTACT_EMAIL = (By.NAME, "contactEmail")
    NOTE = (By.NAME, "note")
    SUBMIT = (By.XPATH, "//button[normalize-space(.)='Xác nhận đặt sân']")

    def fill(self, name=None, phone=None, email=None, note=None):
        for locator, value in (
            (self.CONTACT_NAME, name),
            (self.CONTACT_PHONE, phone),
            (self.CONTACT_EMAIL, email),
            (self.NOTE, note),
        ):
            if value is not None:
                self.type(locator, value)
        return self

    def choose_payment(self, method):
        """method: CASH | BANK_TRANSFER | DEMO_GATEWAY (tuy co so, khong phai co so nao cung co du 3)."""
        self.click((By.CSS_SELECTOR, f"input[name='paymentMethod'][value='{method}']"))

    def submit(self):
        self.click(self.SUBMIT)

    def booking_code_from_url(self):
        import re
        self.wait.until(lambda d: re.search(r"/account/bookings/BK-[A-Z0-9]{6}", d.current_url))
        return re.search(r"(BK-[A-Z0-9]{6})", self.driver.current_url).group(1)


class BookingDetailPage(BasePage):
    def load(self, code):
        return self.open(f"/account/bookings/{code}")

    def status_text(self):
        return self.main_text()

    def cancel(self):
        confirm = self.button("Xác nhận hủy đơn")

        def dialog_open(d):
            if d.find_elements(*confirm):
                return True
            d.find_element(*self.button("Hủy đơn")).click()
            return False

        self.wait.until(dialog_open, "khong mo duoc hop thoai huy don")
        self.click(confirm)
        assert self.has_text("Đã hủy"), "don chua chuyen sang trang thai Da huy"

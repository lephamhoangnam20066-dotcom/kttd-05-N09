from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OwnerBookingsPage(BasePage):
    """/owner/bookings - danh sach don cua co so dang xem.
    Luu y: danh sach loc theo 'Co so dang xem' (o chon ben trai), khong phai moi co so."""

    SEARCH_BOX = (By.CSS_SELECTOR, "form[aria-label='Lọc đơn'] input[type='text'], form input[placeholder^='BK-']")

    def load(self, query=""):
        from urllib.parse import quote
        return self.open("/owner/bookings" + (f"?q={quote(query)}" if query else ""))

    def row(self, code):
        rows = self.driver.find_elements(By.XPATH, f"//tr[contains(., '{code}')]")
        return rows[0] if rows else None

    def row_buttons(self, code):
        row = self.row(code)
        return [b.text.strip() for b in row.find_elements(By.TAG_NAME, "button")] if row else []

    def click_row_button(self, code, label):
        row = self.row(code)
        assert row is not None, f"khong thay don {code} trong bang"
        for b in row.find_elements(By.TAG_NAME, "button"):
            if b.text.strip() == label:
                b.click()
                return
        raise AssertionError(f"don {code} khong co nut '{label}': {self.row_buttons(code)}")

    def select_venue(self, venue_name):
        from selenium.webdriver.support.ui import Select
        el = self.driver.find_element(By.XPATH, "//label[contains(., 'Cơ sở đang xem')]/following::select[1]")
        Select(el).select_by_visible_text(venue_name)

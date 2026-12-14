from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    IDENTIFIER = (By.NAME, "identifier")
    PASSWORD = (By.NAME, "password")
    SUBMIT = (By.XPATH, "//button[@type='submit' and normalize-space(.)='Đăng nhập']")

    def load(self):
        return self.open("/login")

    def login(self, identifier, password):
        self.load()
        return self.submit(identifier, password)

    def submit(self, identifier, password):
        """Dien va bam dang nhap tren trang dang mo (giu nguyen tham so next)."""
        self.type(self.IDENTIFIER, identifier)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)
        return self

    def wait_until_logged_in(self):
        self.wait.until(lambda d: "/login" not in d.current_url)

    def error_text(self):
        return self.toast_or_alert_text()

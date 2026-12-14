from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class RegisterPage(BasePage):
    SUBMIT = (By.CSS_SELECTOR, "main form button[type='submit']")

    def load(self):
        return self.open("/register")

    def register(self, full_name, email, password, confirm=None, accept_terms=True):
        self.load()
        self.type((By.NAME, "fullName"), full_name)
        self.type((By.NAME, "email"), email)
        self.type((By.NAME, "password"), password)
        self.type((By.NAME, "confirmPassword"), password if confirm is None else confirm)
        if accept_terms:
            self.click((By.NAME, "acceptTerms"))
        self.click(self.SUBMIT)
        return self

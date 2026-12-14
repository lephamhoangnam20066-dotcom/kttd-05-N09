from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import BASE_URL


class BasePage:
    """Lop co so cho Page Object Model."""

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # ---- dieu huong ----
    def open(self, path="/"):
        self.driver.get(BASE_URL + path)
        return self

    @property
    def path(self):
        from urllib.parse import urlparse
        return urlparse(self.driver.current_url).path

    # ---- tim phan tu ----
    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def scroll_to(self, element):
        """Cuon phan tu ra giua man hinh ngay lap tuc. Trang co cuon muot nen neu de Selenium
        tu cuon thi phan tu chua toi noi khi bam."""
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'})", element)

    def click(self, locator):
        element = self.clickable(locator)
        self.scroll_to(element)
        element.click()

    def type(self, locator, text, clear=True):
        el = self.visible(locator)
        if clear:
            el.clear()
        el.send_keys(text)

    def by_label(self, label_text):
        """Tim o nhap theo chu cua nhan (label) - an toan voi form khong co name/id."""
        return (
            By.XPATH,
            f"//label[contains(normalize-space(.), '{label_text}')]//input"
            f" | //label[contains(normalize-space(.), '{label_text}')]//textarea"
            f" | //label[contains(normalize-space(.), '{label_text}')]//select"
            f" | //label[contains(normalize-space(.), '{label_text}')]/following::*[self::input or self::textarea or self::select][1]",
        )

    def button(self, text):
        return (By.XPATH, f"//button[normalize-space(.)='{text}']")

    # ---- noi dung trang ----
    def main_text(self):
        return self.driver.find_element(By.TAG_NAME, "main").text

    def has_text(self, text, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: text in d.find_element(By.TAG_NAME, "main").text
            )
            return True
        except TimeoutException:
            return False

    def toast_or_alert_text(self, timeout=5):
        """Doc thong bao (toast hoac role=alert/status) vua hien."""
        locator = (By.CSS_SELECTOR, "[data-sonner-toast], [role=alert], [role=status]")
        try:
            els = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_all_elements_located(locator)
            )
            return " | ".join(e.text.strip() for e in els if e.text.strip())
        except TimeoutException:
            return ""

    # ---- hop xac nhan cua trinh duyet (window.confirm) ----
    def accept_native_confirm(self, action, timeout=5):
        """Chay action() (vi du bam nut) roi chap nhan hop confirm cua trinh duyet.
        Tra ve noi dung hop thoai."""
        action()
        alert = WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
        message = alert.text
        alert.accept()
        return message

    def dismiss_native_confirm(self, action, timeout=5):
        action()
        alert = WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
        message = alert.text
        alert.dismiss()
        return message

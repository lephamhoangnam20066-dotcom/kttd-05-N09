from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SearchPage(BasePage):
    """Trang /search. Loc bang tham so URL (nhanh va on dinh hon thao tac tung o)."""

    def load(self, **params):
        from urllib.parse import urlencode
        query = urlencode({k: v for k, v in params.items() if v not in (None, "")})
        return self.open("/search" + (f"?{query}" if query else ""))

    def venue_cards(self):
        return self.driver.find_elements(By.CSS_SELECTOR, "main a[href^='/venues/']")

    def venue_slugs(self):
        slugs = []
        for a in self.venue_cards():
            href = a.get_attribute("href").split("/venues/")[-1].split("?")[0]
            if href not in slugs:
                slugs.append(href)
        return slugs

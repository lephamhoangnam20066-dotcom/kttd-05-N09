import re
from datetime import date, timedelta

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


def add_30(hhmm):
    h, m = hhmm.split(":")
    total = int(h) * 60 + int(m) + 30
    return f"{total // 60:02d}:{total % 60:02d}"


class VenuePage(BasePage):
    """Trang chi tiet co so /venues/<slug> voi luoi gio.

    Moi o gio la <button aria-label="San N, HH:MM: Trong, 60k moi gio (...)">
    (da chon -> 'da chon', da dat -> 'Da dat'). O la 30 phut, dat toi thieu 60 phut = 2 o lien tiep.
    """

    BOOK_LINK = (By.XPATH, "//a[contains(normalize-space(.), 'Đặt sân')][contains(@href,'/book')]")

    def load(self, slug, date=None):
        path = f"/venues/{slug}" + (f"?date={date}" if date else "")
        return self.open(path)

    def cells(self):
        return self.driver.find_elements(By.CSS_SELECTOR, "button[aria-label^='Sân ']")

    def wait_for_grid(self):
        self.wait.until(lambda d: len(self.cells()) > 0)
        return self

    def courts(self):
        labels = [c.get_attribute("aria-label") for c in self.cells()]
        return sorted({int(re.match(r"Sân (\d+)", label).group(1)) for label in labels})

    def cell_label(self, court, hhmm):
        found = self.driver.find_elements(By.CSS_SELECTOR, f"button[aria-label^='Sân {court}, {hhmm}:']")
        if not found:
            return None, ""
        return found[0], found[0].get_attribute("aria-label")

    def is_free(self, court, hhmm):
        _, label = self.cell_label(court, hhmm)
        return ": Trống" in label

    def find_free_hour(self, slug, first_day=2, days=12,
                       starts=("19:00", "20:00", "10:00", "14:00", "08:00", "16:00")):
        """Mo lan luot cac ngay toi khi thay 60 phut lien tiep con trong.
        Tra ve (ngay, san, gio_bat_dau, gio_ket_thuc), hoac None."""
        for offset in range(first_day, first_day + days):
            day = (date.today() + timedelta(days=offset)).isoformat()
            self.load(slug, date=day).wait_for_grid()
            courts = self.courts()
            for start in starts:
                for court in courts:
                    if self.is_free(court, start) and self.is_free(court, add_30(start)):
                        return day, court, start, add_30(add_30(start))
        return None

    def select_range(self, court, start_hhmm, end_hhmm):
        """Chon cac o lien tiep tu start den (truoc) end, vi du 18:00 -> 19:00 = 2 o."""
        t = start_hhmm
        while t < end_hhmm:
            def selected(_, hhmm=t):
                cell, label = self.cell_label(court, hhmm)
                if "đã chọn" in label:
                    return True
                self.scroll_to(cell)
                cell.click()  # bam truoc khi trang san sang se khong an, nen thu lai
                return False
            self.wait.until(selected, f"khong chon duoc o San {court} {t}")
            t = add_30(t)

    def booking_href(self):
        return self.clickable(self.BOOK_LINK).get_attribute("href")

    def click_book(self):
        # 'Dat san' la mot lien ket, chi bam duoc khi da chon du 2 o
        self.click(self.BOOK_LINK)

from datetime import date, timedelta

import pytest
from selenium.webdriver.common.by import By

import config
from pages.search_page import SearchPage
from pages.venue_page import VenuePage


def _day(offset):
    return (date.today() + timedelta(days=offset)).isoformat()


def _results(driver, **params):
    page = SearchPage(driver).load(**params)
    page.wait.until(lambda d: len(page.venue_slugs()) > 0, f"khong co ket qua: {params}")
    return set(page.venue_slugs())


@pytest.mark.smoke
@pytest.mark.tc("TC-195")
def test_search_page_lists_venues(driver):
    assert config.VENUE_AUTO_PAY_AT_VENUE in _results(driver)


@pytest.mark.tc("TC-034")
def test_search_by_keyword_finds_known_venue(driver):
    assert config.VENUE_AUTO_PAY_AT_VENUE in _results(driver, q="Hà Đông")


@pytest.mark.tc("TC-035")
@pytest.mark.parametrize("accented,plain", [("sân", "san"), ("Cầu Giấy", "cau giay")])
def test_search_without_accents_gives_same_results(driver, accented, plain):
    assert _results(driver, q=accented) == _results(driver, q=plain)


@pytest.mark.tc("TC-036")
def test_search_no_match_shows_empty_state(driver):
    page = SearchPage(driver).load(q="zzzxxyy123")
    assert page.has_text("Không có cơ sở phù hợp")
    assert page.has_text("Xóa bộ lọc")


@pytest.mark.tc("TC-038")
def test_time_filter_only_lists_venues_with_free_court(driver):
    day = _day(1)
    slugs = _results(driver, date=day, time="18:00", duration=60)
    for slug in sorted(slugs):
        venue = VenuePage(driver).load(slug, date=day).wait_for_grid()
        assert any(venue.is_free(c, "18:00") and venue.is_free(c, "18:30") for c in venue.courts()), \
            f"{slug} khong con san trong luc 18:00"


@pytest.mark.tc("TC-044")
def test_venue_page_shows_required_sections(driver):
    venue = VenuePage(driver).load(config.VENUE_AUTO_PAY_AT_VENUE).wait_for_grid()
    assert driver.find_element(By.CSS_SELECTOR, "main h1").text.strip()
    text = venue.main_text()
    for section in ("Lịch trống", "Tiện ích", "Bảng giá", "Nội quy", "Đánh giá", "Hà Đông"):
        assert section in text, f"thieu muc: {section}"
    assert len(venue.courts()) > 1


@pytest.mark.tc("TC-045")
def test_venue_grid_distinguishes_cell_states(driver):
    states = {}  # nhan trang thai -> mau nen (class)
    for offset in range(0, 8):
        venue = VenuePage(driver).load(config.VENUE_AUTO_PAY_AT_VENUE, date=_day(offset)).wait_for_grid()
        for cell in venue.cells():
            label = cell.get_attribute("aria-label")
            state = label.split(": ", 1)[1].split(",")[0]
            assert cell.is_enabled() == (state == "Trống"), f"o sai trang thai bam: {label}"
            states.setdefault(state, cell.get_attribute("class"))
        if "Trống" in states and len(states) >= 2:
            break
    assert "Trống" in states and len(states) >= 2, f"chi thay trang thai: {list(states)}"
    assert len(set(states.values())) == len(states), "hai trang thai co cung kieu hien thi"


@pytest.mark.tc("TC-196")
def test_venue_grid_has_30_minute_cells(driver):
    venue = VenuePage(driver).load(config.VENUE_AUTO_PAY_AT_VENUE, date=_day(3)).wait_for_grid()
    labels = [c.get_attribute("aria-label") for c in venue.cells()]
    assert any(":00:" in label for label in labels) and any(":30:" in label for label in labels)

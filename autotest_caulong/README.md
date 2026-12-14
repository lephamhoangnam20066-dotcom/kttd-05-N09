# Bo autotest Selenium + pytest cho "Cau Long Thong Minh"

Mo hinh **Page Object Model**: `pages/` (doi tuong trang), `tests/` (kich ban), `conftest.py` (trinh duyet, dang nhap, chup anh khi loi).

## TRANG THAI

Lan chay ngay 13/12/2026 tren ban local (`npm run dev`, du lieu mau): **41 passed, 2 xfailed**.
2 xfail la BUG-001 (tham so `court` sai dinh dang lam may chu loi); khi bug duoc sua, pytest se bao that bai de nhac go danh dau xfail.

Moi test doi chieu voi file `../BoKiemThu_CauLongThongMinh.xlsx` qua nhan `@pytest.mark.tc`.
Anh bang chung cua bug nam trong `../Minhchung/`.

## Cai dat

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows;  Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
```

Can Chrome cai san. Selenium Manager tu tai chromedriver phu hop.

## Chay

Mat khau tai khoan demo **khong** nam trong ma nguon. Lay trong README cua ung dung (muc tai khoan demo) roi dat bien moi truong:

```bash
set CL_DEMO_PASSWORD=<mat-khau-demo>      # Linux/Mac: export CL_DEMO_PASSWORD=...
set CL_BASE_URL=http://localhost:3000      # tuy chon
set CL_HEADLESS=0                          # tuy chon, de xem trinh duyet
pytest                                     # chay tat ca
pytest -m smoke                            # chi bo chay nhanh
pytest tests/test_owner_scope.py           # mot tep
```

Bao cao HTML: `reports/report.html`; anh chup man hinh khi loi: `reports/screenshots/`.

## Luu y khi chay

- `test_booking.py::test_book_court_pay_at_venue_creates_confirmed_order` **tao don that** (test tu huy don o cuoi). Chi chay tren ban local/thu nghiem.
- Ung dung gioi han 40 lan dang nhap / 15 phut / IP va 10 lan dang ky / gio / IP. Bo test dung lai phien dang nhap, nhung chay ca bo nhieu lan lien tiep van co the cham gioi han.
- Cac hop xac nhan `window.confirm` (Thu tien, Da nhan CK, Mo lai khung gio, Doi ma moi, Roi nhom, Xoa nhom, Rut doi, Xoa banner, Duyet chu san) duoc xu ly bang `BasePage.accept_native_confirm`.
- Danh sach don cua chu san loc theo o "Co so dang xem"; test can chon dung co so (`OwnerBookingsPage.select_venue`).
- TC-098/110/137 can goi `/api/cron/sweep` voi `CRON_SECRET`; chua tu dong hoa vi khong dua bi mat vao ma.
- Moi test gan nhan `@pytest.mark.tc("TC-xxx")` de doi chieu voi file Excel.

## Cau truc

```
autotest_caulong/
  config.py  conftest.py  pytest.ini  requirements.txt
  pages/   base_page, login_page, register_page, search_page, venue_page, booking_page, owner_bookings_page, support_page
  tests/   test_auth, test_register, test_search, test_booking, test_owner_scope, test_security, test_ui
  reports/
```

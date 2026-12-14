"""Cau hinh chung. Mat khau KHONG de trong ma nguon: doc tu bien moi truong.

Bien moi truong:
  CL_BASE_URL       mac dinh http://localhost:3000
  CL_DEMO_PASSWORD  mat khau tai khoan demo (xem README cua ung dung, muc tai khoan demo)
  CL_HEADLESS       "0" de xem trinh duyet, mac dinh chay an
"""
import os

BASE_URL = os.environ.get("CL_BASE_URL", "http://localhost:3000").rstrip("/")
HEADLESS = os.environ.get("CL_HEADLESS", "1") != "0"
DEMO_PASSWORD = os.environ.get("CL_DEMO_PASSWORD")

# Tai khoan demo co san trong du lieu mau (README ung dung)
ACCOUNTS = {
    "admin": "admin@sbb.demo",
    "owner1": "owner1@sbb.demo",
    "owner2": "owner2@sbb.demo",
    "staff1": "staff1@sbb.demo",
    "support": "support@sbb.demo",
    "customer1": "customer1@sbb.demo",
    "customer2": "customer2@sbb.demo",
}

# Slug co so trong du lieu mau
VENUE_AUTO_PAY_AT_VENUE = "xanh-ha-dong"       # tu dong xac nhan, thanh toan tai san
VENUE_PREPAY = "phuong-hoang-dong-da"          # thanh toan truoc, giu cho 30 phut
VENUE_MANUAL_CONFIRM = "xanh-thanh-xuan"       # chu san xac nhan thu cong

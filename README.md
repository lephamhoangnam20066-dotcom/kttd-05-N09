# Bài tập lớn: Kiểm thử hệ thống đặt sân "Cầu Lông Thông Minh"

- **Học phần:** Kiểm thử và đảm bảo chất lượng phần mềm (SE312), Trường Đại học Thăng Long
- **Giảng viên:** Đinh Thị Thúy
- **Sinh viên:** Lê Phạm Hoàng Nam - A51837 (Nhóm N09)

## Phần mềm được kiểm thử

Website tìm và đặt sân cầu lông (Next.js, Prisma, PostgreSQL), kiểm thử trên bản chạy local với dữ liệu mẫu, trình duyệt Chrome. Kho này chỉ chứa tài liệu và mã kiểm thử, không chứa mã nguồn của website.

## Nội dung

| Thư mục / file | Nội dung |
|---|---|
| [BoKiemThu_CauLongThongMinh.xlsx](BoKiemThu_CauLongThongMinh.xlsx) | Yêu cầu, test case, kết quả chạy, bug |
| [autotest_caulong/](autotest_caulong/) | Bộ autotest Selenium + pytest theo mô hình Page Object Model |
| [autotest_caulong/reports/report.html](autotest_caulong/reports/report.html) | Báo cáo autotest (tải về rồi mở bằng trình duyệt) |
| [Minhchung/](Minhchung/) | Ảnh và ghi chép minh chứng khi chạy test |
| [Slide_BaoCao_CauLong_A51837.pptx](Slide_BaoCao_CauLong_A51837.pptx) | Slide báo cáo |

## Kết quả (chạy ngày 13/12/2026)

- **19** yêu cầu (REQ), **196** test case: **191 Pass** (97,4%), **5 Fail** (2,6%)
- **10** bug kèm minh chứng
- Autotest **7 luồng**, **43** lần chạy: **41 passed**, **2 xfailed** (do BUG-001), thời gian 5 phút 48 giây
- Autotest gắn nhãn 32 test case, thuộc 8 yêu cầu

## Quản lý trên Jira

- [Space CAULONG](https://lephamhoangnam20066.atlassian.net/jira/software/projects/CAULONG/boards/36): yêu cầu, bug và test case (tab AIO Tests)
- [Dashboard](https://lephamhoangnam20066.atlassian.net/jira/dashboards/50196f2f-c1f2-4860-9431-a7d7c5f420dd)

Cần được mời vào site Jira mới xem được.

## Chạy autotest

Xem hướng dẫn trong [autotest_caulong/README.md](autotest_caulong/README.md).

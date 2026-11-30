# 09 - M3 Danh sách phiên mô phỏng

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Cho người dùng xem lại các phiên mô phỏng đã chạy, lọc theo thời gian/vùng/người tạo và mở lại kết quả.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M3 / Desktop / Danh sách phiên` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Mô phỏng |
| Topbar title | Mô phỏng what-if |
| Topbar search | Tìm phiên mô phỏng hoặc khu vực |
| Content subnav | Tabs: Tạo kịch bản, Kết quả, Danh sách phiên active, So sánh thực tế |
| Liên kết chính | Nút Tạo kịch bản mở `M3 / Desktop / Tạo kịch bản / Empty`; action Mở mở `M3 / Desktop / Kết quả mô phỏng`; action So sánh mở `M3 / Desktop / So sánh thực tế` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header | Danh sách phiên mô phỏng, nút tạo kịch bản |
| Tabs trong content | Tạo kịch bản, Kết quả, Danh sách phiên, So sánh thực tế |
| Filter bar | Thời gian, vùng, trạng thái, người tạo |
| Table | Danh sách phiên |
| Pagination | Phân trang |

## Bảng

| Mã phiên | Tên kịch bản | Vùng | Người tạo | Thời điểm | Trạng thái | So sánh | Thao tác |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SIM-2026-0001 | Tăng nhiệt Bắc Bộ | Bắc Bộ | Nguyễn An | 24/08/2026 10:00 | Hoàn tất | Sẵn sàng | Mở |
| SIM-2026-0002 | Mưa lớn ven biển | Trung Bộ | Trần Bình | 24/08/2026 09:30 | Đang chạy | Chưa | Xem |

## Actions

```text
Mở
So sánh
Tạo bản sao kịch bản
Xem ghi chú
```

## States

| State | UI |
| --- | --- |
| Loading | Skeleton table |
| Empty | Chưa có phiên mô phỏng nào |
| Đang chạy | Badge info |
| Lỗi | Badge danger, action thử lại nếu phù hợp |

# 13 - M5 Quản lý phiên bản model AI

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Hiển thị model AI đang sử dụng, lịch sử phiên bản và cho Quản trị viên kích hoạt model mới.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M5 / Desktop / Model AI / Researcher` | 1440 x 1024 |
| `M5 / Desktop / Model AI / Admin` | 1440 x 1024 |
| `M5 / Desktop / Kích hoạt model / Confirm` | 560 x auto |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Dữ liệu & AI |
| Topbar title | Dữ liệu & AI |
| Topbar search | Tìm dữ liệu, nguồn hoặc model |
| Content subnav | Tabs: Dữ liệu đầu vào, Tra cứu, Model AI active, Nguồn dữ liệu |
| Liên kết chính | Tab Dữ liệu đầu vào mở `M5 / Desktop / Dữ liệu đầu vào`; tab Tra cứu mở `M5 / Desktop / Tra cứu dữ liệu`; tab Nguồn dữ liệu mở `M5 / Desktop / Nguồn dữ liệu` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header | Phiên bản model AI |
| Tabs trong content | Dữ liệu đầu vào, Tra cứu, Model AI, Nguồn dữ liệu |
| Summary | Model dự báo active, model mô phỏng active |
| Filter | Mục đích model, trạng thái |
| Table | Danh sách model |
| Confirm modal | Kích hoạt model, overlay trên App Shell hiện tại |

## Bảng

| Tên model | Mục đích | Phiên bản | Trạng thái | Triển khai | Changelog | Thao tác |
| --- | --- | --- | --- | --- | --- | --- |
| ForecastNet | Dự báo | v2.3 | Đang active | 20/08/2026 | Cải thiện mưa lớn | Xem |
| SimAI | What-if | v1.4 | Thử nghiệm | 18/08/2026 | Tối ưu gió mùa | Kích hoạt |

## Modal

```text
Kích hoạt model AI?
Thao tác này có thể ảnh hưởng đến kết quả dự báo và mô phỏng mới sau thời điểm kích hoạt.
Hủy
Xác nhận kích hoạt
```

## States

| State | Copy |
| --- | --- |
| Kích hoạt lỗi | Không thể kích hoạt model. Model hiện không khả dụng |
| Success | Đã kích hoạt model AI |
| No permission | Bạn chỉ có quyền xem phiên bản model AI |

# 14 - M5 Quản lý nguồn dữ liệu khí tượng

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Cho Quản trị viên theo dõi, thêm, sửa, kiểm tra kết nối và tạm ngừng nguồn dữ liệu khí tượng.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M5 / Desktop / Nguồn dữ liệu` | 1440 x 1024 |
| `M5 / Desktop / Tạm ngừng nguồn / Confirm` | 560 x auto |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Dữ liệu & AI |
| Topbar title | Dữ liệu & AI |
| Topbar search | Tìm dữ liệu, nguồn hoặc model |
| Content subnav | Tabs: Dữ liệu đầu vào, Tra cứu, Model AI, Nguồn dữ liệu active |
| Liên kết chính | Tab Dữ liệu đầu vào mở `M5 / Desktop / Dữ liệu đầu vào`; tab Tra cứu mở `M5 / Desktop / Tra cứu dữ liệu`; tab Model AI mở `M5 / Desktop / Model AI / Admin` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header | Nguồn dữ liệu, nút thêm nguồn |
| Tabs trong content | Dữ liệu đầu vào, Tra cứu, Model AI, Nguồn dữ liệu |
| Metric row | Nguồn hoạt động, gián đoạn, ngừng dùng |
| Table | Danh sách nguồn |
| Modal | Cảnh báo tạm ngừng nguồn, overlay trên App Shell hiện tại |

## Bảng

| Nguồn | Loại | Kết nối | Tần suất | Phạm vi | Trạng thái | Đồng bộ cuối | Thao tác |
| --- | --- | --- | --- | --- | --- | --- | --- |
| OpenWeather | API | `••••••89` | 5 phút | Toàn quốc | Hoạt động | Thành công | Sửa |
| Radar miền Trung | Ảnh | Stream | 10 phút | Trung Bộ | Gián đoạn | Thất bại | Kiểm tra |

## Actions

```text
Thêm nguồn dữ liệu
Sửa cấu hình
Kiểm tra kết nối
Tạm ngừng
```

## Modal tạm ngừng

```text
Tạm ngừng nguồn dữ liệu?
Các lớp Nhiệt độ và Lượng mưa tại phạm vi Toàn quốc có thể bị thiếu dữ liệu sau khi tạm ngừng nguồn này.
Hủy
Tạm ngừng nguồn
```

## States

| State | Copy |
| --- | --- |
| Connection fail | Không thể kết nối tới nguồn dữ liệu |
| Invalid config | Thông tin kết nối chưa hợp lệ |
| Pause success | Đã tạm ngừng nguồn dữ liệu |

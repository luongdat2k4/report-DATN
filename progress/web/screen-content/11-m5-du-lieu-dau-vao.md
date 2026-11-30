# 11 - M5 Theo dõi dữ liệu đầu vào

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Theo dõi dữ liệu khí tượng thô thu thập từ nhiều nguồn: bảng, văn bản, ảnh vệ tinh/radar.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M5 / Desktop / Dữ liệu đầu vào` | 1440 x 1024 |
| `M5 / Desktop / Chi tiết dữ liệu ảnh` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Dữ liệu & AI |
| Topbar title | Dữ liệu & AI |
| Topbar search | Tìm dữ liệu, nguồn hoặc model |
| Content subnav | Tabs: Dữ liệu đầu vào active, Tra cứu, Model AI, Nguồn dữ liệu |
| Liên kết chính | Tab Tra cứu mở `M5 / Desktop / Tra cứu dữ liệu`; tab Model AI mở `M5 / Desktop / Model AI / Researcher` hoặc `Admin`; tab Nguồn dữ liệu mở `M5 / Desktop / Nguồn dữ liệu` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header | Dữ liệu đầu vào |
| Tabs trong content | Dữ liệu đầu vào, Tra cứu, Model AI, Nguồn dữ liệu |
| Metric row | Bản ghi mới, lỗi đồng bộ, nguồn hoạt động, đang chờ xử lý |
| Filter bar | Nguồn, loại dữ liệu, trạng thái |
| Data table | Danh sách bản ghi |
| Detail drawer | Chi tiết bản ghi, mở bên phải trên App Shell hiện tại |

## Bảng

| Nguồn | Loại dữ liệu | Khu vực | Thu thập lúc | Trạng thái | Thao tác |
| --- | --- | --- | --- | --- | --- |
| OpenWeather | Số liệu quan trắc | Toàn quốc | 24/08/2026 10:00 | Đã nạp | Xem |
| Radar miền Trung | Hình ảnh | Trung Bộ | 24/08/2026 09:55 | Chờ xử lý | Xem |

## Drawer chi tiết

| Loại | UI |
| --- | --- |
| Bảng | Data table con |
| Văn bản | Khối nội dung bản tin |
| Hình ảnh | Thumbnail, preview lớn, metadata |

## States

| State | Copy |
| --- | --- |
| Lỗi nguồn | Nguồn dữ liệu không phản hồi trong lần thu thập gần nhất |
| Empty | Chưa có dữ liệu đầu vào |
| Loading | Đang tải dữ liệu đầu vào... |

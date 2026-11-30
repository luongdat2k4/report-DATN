# 12 - M5 Tra cứu dữ liệu và xuất Excel

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Tra cứu dữ liệu khí tượng theo bộ lọc và xuất tập dữ liệu đang xem ra Excel.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M5 / Desktop / Tra cứu dữ liệu` | 1440 x 1024 |
| `M5 / Desktop / Xuất Excel / Empty` | 1440 x 1024 |
| `M5 / Desktop / Xuất Excel / Đang tạo file` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Dữ liệu & AI |
| Topbar title | Dữ liệu & AI |
| Topbar search | Tìm dữ liệu, nguồn hoặc model |
| Content subnav | Tabs: Dữ liệu đầu vào, Tra cứu active, Model AI, Nguồn dữ liệu |
| Liên kết chính | Tab Dữ liệu đầu vào mở `M5 / Desktop / Dữ liệu đầu vào`; tab Model AI mở `M5 / Desktop / Model AI / Researcher` hoặc `Admin`; tab Nguồn dữ liệu mở `M5 / Desktop / Nguồn dữ liệu` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header | Tra cứu dữ liệu, nút xuất Excel nếu có dữ liệu |
| Tabs trong content | Dữ liệu đầu vào, Tra cứu, Model AI, Nguồn dữ liệu |
| Filter bar | Bộ lọc dữ liệu |
| Result table | Bảng kết quả, pagination |
| Export state | Toast hoặc banner trong content, không thay layout shell |

## Filter bar

| Bộ lọc | UI |
| --- | --- |
| Khoảng thời gian | Date range + time picker |
| Khu vực | Multi-select |
| Nguồn dữ liệu | Multi-select |
| Loại chỉ số | Checkbox/segmented |
| Trạng thái | Select |

Buttons:

```text
Tra cứu
Xuất Excel
Xóa bộ lọc
```

## Bảng kết quả

| Thời điểm | Khu vực | Chỉ số | Giá trị | Đơn vị | Nguồn |
| --- | --- | --- | --- | --- | --- |
| 24/08/2026 10:00 | Hà Nội | Nhiệt độ | 32 | °C | OpenWeather |
| 24/08/2026 10:00 | Đà Nẵng | Lượng mưa | 4.2 | mm | Radar |

## States

| State | Copy |
| --- | --- |
| Chưa lọc | Thiết lập bộ lọc để tra cứu dữ liệu |
| Không có dữ liệu | Không có dữ liệu phù hợp với điều kiện tra cứu |
| Query rộng | Bộ lọc hiện tại có thể trả về quá nhiều dữ liệu |
| Export disabled | Không có dữ liệu để xuất |
| Export processing | File đang được tạo. Bạn sẽ nhận thông báo khi hoàn tất. |
| Export ready | File Excel đã sẵn sàng |
| Export error | Không thể tạo file. Vui lòng thử lại. |

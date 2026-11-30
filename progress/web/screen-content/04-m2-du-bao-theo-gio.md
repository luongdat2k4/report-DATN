# 04 - M2 Dự báo theo giờ

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Hiển thị diễn biến thời tiết theo từng khung giờ tại vị trí đã chọn.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M2 / Desktop / Dự báo / Tab theo giờ` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Dự báo |
| Topbar title | Dự báo theo vị trí |
| Topbar search | Tìm địa điểm dự báo |
| Content subnav | Tabs: Chọn vị trí, Theo giờ active, 7 ngày, Đối chiếu hôm qua |
| Liên kết chính | Tab Chọn vị trí mở `M2 / Desktop / Dự báo / Chọn vị trí thủ công`; tab 7 ngày mở `M2 / Desktop / Dự báo / Tab 7 ngày`; tab Đối chiếu hôm qua mở `M2 / Desktop / Dự báo / Đối chiếu hôm qua` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Location header | Hà Nội, GPS, cập nhật lần cuối |
| Today summary | Nhiệt độ, mưa, gió, độ ẩm, UV |
| Tabs | Theo giờ, 7 ngày, Đối chiếu hôm qua |
| Hourly timeline | Danh sách giờ cuộn ngang |
| Detail panel | Chi tiết mốc giờ được chọn |

## Timeline item

| Trường | Dữ liệu mẫu |
| --- | --- |
| Giờ | 10:00 |
| Trạng thái | Mưa nhẹ |
| Nhiệt độ | 32°C |
| Mưa | 45% |
| Độ ẩm | 76% |
| Gió | 18 km/h |
| Áp suất | 1008 hPa |
| UV | 6 hoặc `--` ban đêm |
| Tầm nhìn | 8 km |

## States

| State | UI |
| --- | --- |
| Loading | Skeleton timeline |
| Có dữ liệu | Timeline tối đa 8 item mẫu |
| Không có dữ liệu | Empty state "Chưa có dữ liệu dự báo theo giờ cho vị trí này" |
| Mốc giờ hiện tại | Card highlight xanh nhạt |

## Guardrails layout

Timeline dùng scroll ngang. Không ép tất cả mốc giờ vào chiều rộng frame.

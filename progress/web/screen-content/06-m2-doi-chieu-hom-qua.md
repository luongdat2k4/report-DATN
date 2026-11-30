# 06 - M2 Đối chiếu hôm qua

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

So sánh dữ liệu quan trắc hôm qua với dữ liệu hôm nay tại cùng vị trí để người dùng nhận biết xu hướng thay đổi.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M2 / Desktop / Dự báo / Đối chiếu hôm qua` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Dự báo |
| Topbar title | Dự báo theo vị trí |
| Topbar search | Tìm địa điểm dự báo |
| Content subnav | Tabs: Chọn vị trí, Theo giờ, 7 ngày, Đối chiếu hôm qua active |
| Liên kết chính | Tab Chọn vị trí mở `M2 / Desktop / Dự báo / Chọn vị trí thủ công`; tab Theo giờ mở `M2 / Desktop / Dự báo / Tab theo giờ`; tab 7 ngày mở `M2 / Desktop / Dự báo / Tab 7 ngày` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Location header | Vị trí đang xem |
| Tabs | Theo giờ, 7 ngày, Đối chiếu hôm qua |
| Comparison summary | Tổng quan tăng/giảm nổi bật |
| Comparison table | Hôm qua, hôm nay, xu hướng |
| Mini chart | Biểu đồ delta theo chỉ số |

## Bảng dữ liệu mẫu

| Chỉ số | Hôm qua | Hôm nay | Xu hướng |
| --- | --- | --- | --- |
| Nhiệt độ | 31°C | 33°C | Tăng 2°C |
| Độ ẩm | 78% | 72% | Giảm 6% |
| Lượng mưa | 12 mm | 4 mm | Giảm 8 mm |
| Gió | 14 km/h | 18 km/h | Tăng 4 km/h |

## States

| State | Copy |
| --- | --- |
| Loading | Đang tải dữ liệu đối chiếu... |
| Không có dữ liệu | Chưa có dữ liệu đối chiếu cho khu vực này |
| Thiếu một phần | Một số chỉ số chưa có dữ liệu quan trắc |

## Guardrails layout

Bảng tối đa 6 dòng trong frame. Mini chart nằm trong panel riêng, không chồng lên bảng.

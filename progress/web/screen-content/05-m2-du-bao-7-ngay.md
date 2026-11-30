# 05 - M2 Dự báo 7/10 ngày

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Hiển thị xu hướng thời tiết theo ngày tại vị trí đã chọn.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M2 / Desktop / Dự báo / Tab 7 ngày` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Dự báo |
| Topbar title | Dự báo theo vị trí |
| Topbar search | Tìm địa điểm dự báo |
| Content subnav | Tabs: Chọn vị trí, Theo giờ, 7 ngày active, Đối chiếu hôm qua |
| Liên kết chính | Tab Chọn vị trí mở `M2 / Desktop / Dự báo / Chọn vị trí thủ công`; tab Theo giờ mở `M2 / Desktop / Dự báo / Tab theo giờ`; tab Đối chiếu hôm qua mở `M2 / Desktop / Dự báo / Đối chiếu hôm qua` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Location header | Vị trí đang xem |
| Today summary | Tổng quan hôm nay |
| Tabs | Theo giờ, 7 ngày, Đối chiếu hôm qua |
| Daily list/table | Dự báo từng ngày |
| Confidence note | Ghi chú về độ tin cậy dự báo xa |

## Bảng dữ liệu mẫu

| Ngày | Thời tiết | Nhiệt độ | Mưa | Độ ẩm | Gió | Độ tin cậy |
| --- | --- | --- | --- | --- | --- | --- |
| Hôm nay | Mưa rải rác | 33° / 26° | 45% | 76% | 18 km/h ĐB | Cao |
| Thứ Ba | Nhiều mây | 34° / 27° | 30% | 72% | 14 km/h | Cao |
| Thứ Tư | Nắng nhẹ | 35° / 27° | 20% | 68% | 12 km/h | Trung bình |
| Thứ Năm | Mưa vừa | 31° / 25° | 60% | 82% | 20 km/h | Trung bình |

## States

| State | UI |
| --- | --- |
| Loading | Skeleton list |
| Có dữ liệu | Card/table theo ngày |
| Model giới hạn ngày | Warning "Model hiện chỉ hỗ trợ dữ liệu đến ngày..." |
| Không có dữ liệu | Empty state |

## Ghi chú

Nếu chốt hiển thị 10 ngày, đổi title tab thành "10 ngày" và tăng số item bằng auto-layout.

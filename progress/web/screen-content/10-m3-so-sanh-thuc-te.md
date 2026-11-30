# 10 - M3 So sánh mô phỏng với thực tế

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Đánh giá độ chính xác của phiên mô phỏng sau khi đã có dữ liệu quan trắc thực tế tương ứng.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M3 / Desktop / So sánh thực tế` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Mô phỏng |
| Topbar title | Mô phỏng what-if |
| Topbar search | Tìm phiên mô phỏng hoặc khu vực |
| Content subnav | Tabs: Tạo kịch bản, Kết quả, Danh sách phiên, So sánh thực tế active |
| Liên kết chính | Tab Kết quả mở `M3 / Desktop / Kết quả mô phỏng`; tab Danh sách phiên mở `M3 / Desktop / Danh sách phiên` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header và tabs trong content | Mã phiên, tên kịch bản, model AI, tabs module Mô phỏng |
| Summary metrics | MAE, RMSE, số mốc giờ đã đối chiếu |
| Chart | Dự đoán và thực đo theo giờ |
| Error table | Sai số theo chỉ số và thời điểm |
| Data note | Nguồn quan trắc dùng đối chiếu |

## Bảng sai số mẫu

| Giờ | Chỉ số | Dự đoán | Thực tế | Sai số |
| --- | --- | --- | --- | --- |
| +1h | Nhiệt độ | 32°C | 31.5°C | 0.5°C |
| +2h | Lượng mưa | 4 mm | 5.2 mm | 1.2 mm |
| +3h | Gió | 18 km/h | 20 km/h | 2 km/h |

## States

| State | Copy |
| --- | --- |
| Chưa đủ dữ liệu | Chưa đủ dữ liệu thực tế để đối chiếu, vui lòng quay lại sau |
| Không có trạm | Không thể đối chiếu vì vùng mô phỏng chưa có dữ liệu quan trắc tương ứng |
| Loading | Đang tải dữ liệu đối chiếu... |

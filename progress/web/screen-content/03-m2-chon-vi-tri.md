# 03 - M2 Chọn vị trí dự báo

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Cho người dùng xác định vị trí dự báo bằng GPS, vị trí mặc định hoặc tìm kiếm thủ công.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M2 / Desktop / Dự báo / Chọn vị trí thủ công` | 1440 x 1024 |
| `M2 / Desktop / Dự báo / Có vị trí mặc định` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Dự báo |
| Topbar title | Dự báo theo vị trí |
| Topbar search | Tìm địa điểm dự báo |
| Content subnav | Tabs: Chọn vị trí active, Theo giờ, 7 ngày, Đối chiếu hôm qua |
| Liên kết chính | Tab Theo giờ mở `M2 / Desktop / Dự báo / Tab theo giờ`; tab 7 ngày mở `M2 / Desktop / Dự báo / Tab 7 ngày`; tab Đối chiếu hôm qua mở `M2 / Desktop / Dự báo / Đối chiếu hôm qua` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header | Dự báo theo vị trí |
| Tabs trong content | Chọn vị trí, Theo giờ, 7 ngày, Đối chiếu hôm qua |
| Location card | Chọn vị trí bằng GPS hoặc search |
| Search suggestions | Danh sách địa điểm khớp từ khóa |
| Recent locations | Lịch sử tìm kiếm gần đây |
| Watched locations | Vị trí thường theo dõi nếu đã đăng nhập |

## Nội dung card chọn vị trí

```text
Chọn vị trí dự báo
Cho phép định vị để xem dự báo tại nơi bạn đang ở, hoặc tìm địa điểm thủ công.
```

Buttons:

```text
Dùng vị trí hiện tại
Tìm địa điểm
Đặt làm mặc định
```

## Suggestion mẫu

| Địa điểm | Cấp |
| --- | --- |
| Ba Đình, Hà Nội | Quận |
| Đà Nẵng | Thành phố |
| Huế | Thành phố |
| Cần Thơ | Thành phố |
| Nha Trang, Khánh Hòa | Thành phố |

## States

| State | Copy |
| --- | --- |
| GPS bị từ chối | Không thể lấy vị trí hiện tại. Vui lòng chọn địa điểm thủ công. |
| Không tìm thấy | Không tìm thấy địa điểm phù hợp |
| Ngoài Việt Nam | Hệ thống hiện chỉ hỗ trợ dự báo trong phạm vi Việt Nam |
| Loading | Đang xác định vị trí... |

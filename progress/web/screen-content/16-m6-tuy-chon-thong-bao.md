# 16 - M6 Tùy chọn cá nhân và thông báo

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Cho người dùng cấu hình vị trí mặc định, đơn vị đo, ngôn ngữ, vị trí theo dõi và thông báo.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M6 / Desktop / Tùy chọn cá nhân` | 1440 x 1024 |
| `M6 / Desktop / Thông báo` | 1440 x 1024 |

## App shell áp dụng

Màn `Tùy chọn cá nhân` nằm trong sidebar item **Tài khoản**. Màn `Thông báo` có thể mở từ sidebar item **Thông báo** hoặc từ tab Thông báo trong nhóm Tài khoản, nhưng vẫn dùng cùng một App Shell.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Tài khoản cho `Tùy chọn cá nhân`; Thông báo cho `M6 / Desktop / Thông báo` nếu mở từ sidebar |
| Topbar title | Tài khoản hoặc Thông báo theo điểm vào |
| Topbar search | Tìm cài đặt hoặc thông báo |
| Content subnav | Tabs tài khoản: Thông tin, Đổi mật khẩu, Tùy chọn active, Thông báo active khi ở frame thông báo |
| Liên kết chính | Tab Thông tin/Đổi mật khẩu mở các frame trong `15-m6-tai-khoan-mat-khau.md`; sidebar Quản trị mở `M6 / Desktop / Quản lý người dùng` nếu có quyền |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header | Tài khoản hoặc Thông báo |
| Tabs trong content | Thông tin, Đổi mật khẩu, Tùy chọn, Thông báo |
| Settings sections | Các nhóm cấu hình dạng form/list trong content area |
| Notification tabs | Trung tâm thông báo và Cấu hình thông báo là tabs cấp hai bên trong tab Thông báo, không phải sidebar mới |

## Tùy chọn cá nhân

| Section | Control |
| --- | --- |
| Vị trí mặc định | Search địa điểm |
| Đơn vị nhiệt độ | °C / °F |
| Đơn vị gió | km/h / m/s |
| Đơn vị mưa | mm |
| Ngôn ngữ | Tiếng Việt |
| Vị trí thường theo dõi | List sortable, xóa, thêm |
| Kênh thông báo ưu tiên | Checkbox In-app, Email |

## Thông báo

Tabs:

```text
Trung tâm thông báo
Cấu hình thông báo
```

Notification list:

| Loại | Nội dung | Thời điểm | Trạng thái |
| --- | --- | --- | --- |
| Thời tiết | Mưa lớn tại Đà Nẵng | 10:00 | Chưa đọc |
| Mô phỏng | SIM-2026-0001 đã hoàn tất | 09:45 | Đã đọc |

Cấu hình:

| Nhóm | Toggle | Kênh |
| --- | --- | --- |
| Cảnh báo thời tiết bất thường | On | In-app, Email |
| Hoàn tất/lỗi mô phỏng | On | In-app |
| Cập nhật model AI | Off | In-app |
| Trạng thái nguồn dữ liệu | On với Admin | In-app, Email |

## States

| State | Copy |
| --- | --- |
| Tắt toàn bộ | Bạn đã tắt toàn bộ thông báo |
| Empty | Chưa có thông báo nào |
| Save success | Đã lưu thay đổi |

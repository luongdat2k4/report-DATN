# 01 - App Shell

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Tạo khung giao diện chung cho toàn bộ web app: topbar, sidebar, content area, trạng thái dữ liệu realtime, thông báo và tài khoản. Đây là nguồn sự thật cho navigation của mọi file trong thư mục `screen-content`; các màn hình còn lại chỉ thay nội dung trong content area.

## Frame

| Frame | Kích thước |
| --- | --- |
| `App Shell / Desktop / Default` | 1440 x 1024 |
| `App Shell / Desktop / Realtime warning` | 1440 x 1024 |
| `App Shell / Desktop / Realtime error` | 1440 x 1024 |

## Layout

| Khu vực | Kích thước | Nội dung |
| --- | --- | --- |
| Topbar | 64px cao, full width | Tên màn hình hiện tại, search toàn cục, trạng thái dữ liệu, chuông, avatar |
| Sidebar | 248px rộng, từ y=64 đến hết frame | Menu chính theo vai trò, luôn cùng vị trí giữa các màn |
| Content | x=248, y=64, rộng 1192px, cao 960px | Nội dung màn hình hiện tại, page header, tabs/subnav, bảng, map, form |

## Quy tắc thống nhất navigation

```text
Không tạo sidebar riêng cho từng màn hình.
Không dùng panel trái của màn hình như navigation app.
Mọi màn desktop phải giữ nguyên topbar 64px và sidebar 248px.
Mỗi màn chỉ thay đổi active menu item, title trong topbar và nội dung bên trong content area.
Điều hướng cấp con nằm trong PageHeader hoặc Tabs của content area.
Drawer phải mở từ mép phải của viewport hoặc mép phải content, không thay thế sidebar.
Modal là overlay trên App Shell hiện tại.
```

## Menu

| Item | Liên kết màn hình | Vai trò |
| --- | --- | --- |
| Bản đồ | `M1 / Desktop / Bản đồ realtime / Normal` | Khách, Người dùng, Nhà nghiên cứu, Quản trị viên |
| Dự báo | `M2 / Desktop / Dự báo / Chọn vị trí thủ công` | Khách giới hạn, Người dùng, Nhà nghiên cứu, Quản trị viên |
| Mô phỏng | `M3 / Desktop / Tạo kịch bản / Empty`, `M3 / Desktop / Danh sách phiên` | Nhà nghiên cứu, Quản trị viên |
| Dữ liệu & AI | `M5 / Desktop / Dữ liệu đầu vào`, `M5 / Desktop / Tra cứu dữ liệu`, `M5 / Desktop / Model AI` | Nhà nghiên cứu, Quản trị viên |
| Thông báo | `M6 / Desktop / Thông báo` | Người dùng, Nhà nghiên cứu, Quản trị viên |
| Tài khoản | `M6 / Desktop / Thông tin tài khoản` | Người dùng, Nhà nghiên cứu, Quản trị viên |
| Quản trị | `M6 / Desktop / Quản lý người dùng`, `M6 / Desktop / Lịch sử thao tác hệ thống` | Quản trị viên |

## Subnav trong content area

| Module | Subnav/tabs |
| --- | --- |
| Dự báo | Chọn vị trí, Theo giờ, 7 ngày, Đối chiếu hôm qua |
| Mô phỏng | Tạo kịch bản, Kết quả, Danh sách phiên, So sánh thực tế |
| Dữ liệu & AI | Dữ liệu đầu vào, Tra cứu, Model AI, Nguồn dữ liệu |
| Tài khoản | Thông tin, Đổi mật khẩu, Tùy chọn, Thông báo |
| Quản trị | Người dùng, Lịch sử thao tác hệ thống |

## Component cần có

| Component | States |
| --- | --- |
| Sidebar item | default, active, hover, disabled |
| Search input | default, focus, suggestion-open |
| Realtime badge | live, delayed, disconnected |
| Notification icon | unread, empty |
| Avatar menu | closed, opened |

## Copy UI

| Ngữ cảnh | Copy |
| --- | --- |
| Search placeholder | Tìm địa điểm, dữ liệu hoặc phiên mô phỏng |
| Live | Dữ liệu đang đồng bộ |
| Delayed | Dữ liệu có thể đang trễ |
| Disconnected | Mất kết nối dữ liệu |
| Retry | Thử lại |

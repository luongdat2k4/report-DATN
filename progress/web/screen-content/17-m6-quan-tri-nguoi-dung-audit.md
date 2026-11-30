# 17 - M6 Quản lý người dùng và audit log

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Cho Quản trị viên quản lý vai trò người dùng và xem lịch sử thao tác toàn hệ thống.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M6 / Desktop / Quản lý người dùng` | 1440 x 1024 |
| `M6 / Desktop / Đổi vai trò / Confirm` | 560 x auto |
| `M6 / Desktop / Lịch sử thao tác hệ thống` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default` và chỉ hiển thị với Quản trị viên.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Quản trị |
| Topbar title | Quản trị |
| Topbar search | Tìm người dùng hoặc lịch sử thao tác |
| Content subnav | Tabs: Người dùng active ở frame quản lý người dùng, Lịch sử thao tác hệ thống active ở frame audit log |
| Liên kết chính | Sidebar Tài khoản mở `M6 / Desktop / Thông tin tài khoản`; sidebar Dữ liệu & AI mở `M5 / Desktop / Dữ liệu đầu vào` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header | Quản trị |
| Tabs trong content | Người dùng, Lịch sử thao tác hệ thống |
| Main table | Bảng người dùng hoặc audit log theo tab active |
| Filter bar | Chỉ hiện với tab Lịch sử thao tác hệ thống |
| Confirm modal | Đổi vai trò, overlay trên App Shell hiện tại |

## Quản lý người dùng

| Người dùng | Email | Đơn vị | Vai trò | Trạng thái | Thao tác |
| --- | --- | --- | --- | --- | --- |
| Nguyễn An | an@example.com | Viện khí tượng | Nhà nghiên cứu | Hoạt động | Đổi vai trò |
| Trần Bình | binh@example.com | Trung tâm dữ liệu | Quản trị viên | Hoạt động | Xem log |

Actions:

```text
Đổi vai trò
Xem log
Khóa tài khoản nếu có chính sách
```

Modal đổi vai trò:

```text
Đổi vai trò người dùng?
Vai trò mới sẽ thay đổi phạm vi truy cập của người dùng trong hệ thống.
Hủy
Xác nhận
```

Lỗi:

```text
Không thể thay đổi vai trò của quản trị viên cuối cùng trong hệ thống.
```

## Audit log

Filter:

```text
Khoảng thời gian
Người thực hiện
Loại thao tác
Đối tượng
Kết quả
```

Bảng:

| Thời điểm | Người thực hiện | Hành động | Đối tượng | Kết quả |
| --- | --- | --- | --- | --- |
| 24/08/2026 10:00 | Admin | Kích hoạt model | ForecastNet v2.3 | Thành công |
| 24/08/2026 09:40 | Nguyễn An | Chạy mô phỏng | SIM-2026-0001 | Thành công |

## States

| State | Copy |
| --- | --- |
| No permission | Bạn không có quyền truy cập chức năng này |
| Empty log | Chưa có lịch sử thao tác phù hợp |
| Loading | Đang tải lịch sử thao tác... |

## Guardrails

Audit log là dữ liệu bất biến, không có nút sửa/xóa trong UI.

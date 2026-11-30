# 06 - Stitch prompt: M6 Người dùng, thông báo và cài đặt

## Prompt dán vào Stitch

```text
Dựa trên brief UI/UX Digital Twin Thời tiết, chỉ thiết kế module M6 "Người dùng, thông báo và cài đặt".
Không thiết kế bản đồ, dự báo, mô phỏng hoặc dữ liệu AI.

Frame desktop 1440x1024.
Ngôn ngữ UI: tiếng Việt.
Tone sáng, form rõ ràng, dễ thao tác.

Bố cục chung:
- Header 64px, sidebar 248px.
- Content padding 24px.
- Dùng tabs hoặc sidebar con cho các mục: Thông tin tài khoản, Đổi mật khẩu, Tùy chọn cá nhân, Thông báo, Lịch sử thao tác.
- Form không được overlap, mỗi field cao tối thiểu 40px, khoảng cách field 16px.
- Bảng log có container riêng, tối đa 5 dòng mẫu, pagination.

Thiết kế các frame riêng:
1. Thông tin tài khoản.
2. Đổi mật khẩu.
3. Tùy chọn cá nhân.
4. Thông báo.
5. Lịch sử thao tác cá nhân.
6. Quản lý người dùng.
7. Modal đổi vai trò.
8. Lịch sử thao tác hệ thống.

Thông tin tài khoản:
- Họ tên
- Email + trạng thái xác thực
- Số điện thoại
- Đơn vị công tác
- Vai trò hiện tại readonly badge
- Button "Lưu thay đổi"

Đổi mật khẩu:
- Mật khẩu hiện tại
- Mật khẩu mới
- Xác nhận mật khẩu mới
- Checklist độ mạnh mật khẩu
- Button "Cập nhật mật khẩu"

Tùy chọn cá nhân:
- Vị trí mặc định
- Đơn vị nhiệt độ °C/°F
- Đơn vị gió km/h hoặc m/s
- Ngôn ngữ mặc định Tiếng Việt
- Vị trí thường theo dõi dạng list sortable
- Kênh thông báo ưu tiên

Thông báo:
- Tabs: Trung tâm thông báo, Cấu hình thông báo.
- Notification list có loại, nội dung, thời điểm, trạng thái đọc.
- Setting rows có toggle và checkbox kênh nhận.

Quản lý người dùng:
- Table columns: Người dùng, Email, Đơn vị, Vai trò, Trạng thái, Thao tác.
- Action "Đổi vai trò".
- Modal xác nhận đổi vai trò.

Lịch sử thao tác:
- Filter: Khoảng thời gian, Người thực hiện, Loại thao tác, Đối tượng, Kết quả.
- Table columns: Thời điểm, Người thực hiện, Hành động, Đối tượng, Kết quả.
- Không có nút sửa/xóa log.

Bắt buộc không để form, table, modal hoặc notification card overlap.
Text tiếng Việt dài phải wrap hoặc truncate.
```

## Frame cần tạo

| Frame | Kích thước |
| --- | --- |
| `M6 / Desktop / Thông tin tài khoản` | 1440 x 1024 |
| `M6 / Desktop / Đổi mật khẩu` | 1440 x 1024 |
| `M6 / Desktop / Tùy chọn cá nhân` | 1440 x 1024 |
| `M6 / Desktop / Thông báo` | 1440 x 1024 |
| `M6 / Desktop / Lịch sử thao tác cá nhân` | 1440 x 1024 |
| `M6 / Desktop / Quản lý người dùng` | 1440 x 1024 |
| `M6 / Desktop / Đổi vai trò / Confirm` | 560 x auto |
| `M6 / Desktop / Lịch sử thao tác hệ thống` | 1440 x 1024 |

## Microcopy

| Ngữ cảnh | Copy |
| --- | --- |
| Save | Lưu thay đổi |
| Save success | Đã lưu thay đổi |
| Email duplicate | Email này đã tồn tại trong hệ thống |
| Password updated | Mật khẩu đã được cập nhật |
| Role confirm | Vai trò mới sẽ thay đổi phạm vi truy cập của người dùng trong hệ thống |
| Last admin | Không thể thay đổi vai trò của quản trị viên cuối cùng trong hệ thống |
| No permission | Bạn không có quyền truy cập chức năng này |


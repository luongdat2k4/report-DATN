### 2.11. Quản lý hồ sơ và tùy chọn cá nhân

Chức năng này cho phép người dùng đã đăng nhập cập nhật hồ sơ, đổi hoặc đặt mật khẩu và xem lịch sử hoạt động cá nhân. Người dùng cũng có thể điều chỉnh vị trí mặc định, đơn vị đo, ngôn ngữ và giao diện.

Kịch bản chung cho chức năng được trình bày trong Bảng 2.12.

**Bảng 2.12: Kịch bản use case quản lý hồ sơ và tùy chọn cá nhân**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý hồ sơ và tùy chọn cá nhân</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập và có phiên còn hiệu lực.</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Yêu cầu không hợp lệ không làm thay đổi hồ sơ, mật khẩu hoặc tùy chọn đã lưu</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Giao diện hiển thị hồ sơ mới và áp dụng tùy chọn sau khi hệ thống lưu thành công theo tài khoản</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở mục <strong>Tài khoản</strong>.<br>
    2. Giao diện hiển thị hồ sơ và thông tin tài khoản được phép xem.<br>
    3. Người dùng chọn <strong>Sửa</strong>, thay đổi các trường hồ sơ được phép rồi chọn <strong>Lưu</strong>.<br>
    4. Hệ thống xác nhận cập nhật và hiển thị thông tin hồ sơ mới.<br>
    5. Người dùng mở phần <strong>Tùy chọn</strong>, chọn vị trí mặc định, đơn vị đo, ngôn ngữ hoặc chế độ giao diện.<br>
    6. Người dùng chọn <strong>Lưu</strong>; hệ thống áp dụng tùy chọn mới trên hệ thống.<br>
    7. Người dùng mở phần <strong>Lịch sử hoạt động</strong> để xem các thao tác gần đây của chính mình.<br>
    Người dùng có thể đổi hoặc đặt mật khẩu, chỉnh đơn vị nhiệt độ, gió và ngôn ngữ, rồi xem lịch sử cá nhân. Sau khi đổi mật khẩu thành công, phiên được cập nhật.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    1.1 Phiên đăng nhập không hợp lệ và không thể làm mới phiên: giao diện yêu cầu đăng nhập lại trước khi chỉnh sửa.<br>
    3.1 Họ tên rỗng, số điện thoại sai định dạng hoặc đơn vị công tác quá dài: giao diện đánh dấu trường cần sửa và giữ dữ liệu cũ.<br>
    6.1 Tùy chọn không hợp lệ hoặc không có thay đổi nào: giao diện thông báo và giữ cài đặt trước đó.<br>
    Hồ sơ, mật khẩu hoặc tùy chọn không hợp lệ; kết nối hoặc lưu thất bại: thông báo lỗi và không báo đã lưu thành công.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    1. Người dùng mở phần <strong>Mật khẩu</strong> để đổi hoặc đặt mật khẩu lần đầu. Hệ thống yêu cầu mật khẩu hiện tại khi tài khoản đã có mật khẩu, kiểm tra mật khẩu mới và xác nhận, thông báo thành công sau khi lưu và trả về cặp mã mới để hệ thống cập nhật phiên đăng nhập.<br>
    Tài khoản chưa có mật khẩu có thể đặt lần đầu; người dùng cũng có thể đăng xuất để kết thúc phiên. Các tùy chọn được áp dụng theo cấu hình của ứng dụng.
  </td></tr>
</table>

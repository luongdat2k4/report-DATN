### 2.12. Quản lý thông báo

Chức năng thông báo cho phép người dùng đã đăng nhập xem các thông báo thời tiết và thông báo hệ thống được gửi đến tài khoản. Người dùng có thể lọc danh sách, theo dõi số thông báo chưa đọc, đánh dấu đã đọc, ẩn thông báo và điều chỉnh cài đặt nhận thông báo. Quản trị viên có thêm quyền gửi thông báo hệ thống và xem danh sách thông báo đã gửi.

**Bảng 15: Kịch bản use case quản lý thông báo**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý thông báo</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập; quản trị viên có thêm quyền gửi thông báo</td></tr>
  <tr><td><strong>Kênh giao diện</strong></td><td>Web; backend cung cấp API quản lý thông báo và đăng ký thiết bị nhận thông báo đẩy cho ứng dụng di động</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng có phiên đăng nhập hợp lệ; thao tác gửi thông báo hệ thống yêu cầu vai trò quản trị</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Người dùng chỉ thay đổi trạng thái thông báo của chính mình; yêu cầu cài đặt sai không ghi đè giá trị đã lưu</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Danh sách, trạng thái đã đọc và cài đặt thông báo được cập nhật theo tài khoản</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở mục <strong>Thông báo</strong> hoặc chọn biểu tượng chuông trên web.<br>
    2. Hệ thống hiển thị số thông báo chưa đọc và danh sách thông báo theo thời gian.<br>
    3. Người dùng chọn bộ lọc trạng thái hoặc loại thông báo để thu hẹp danh sách.<br>
    4. Người dùng mở một thông báo; giao diện hiển thị nội dung và đánh dấu thông báo đã đọc.<br>
    5. Người dùng có thể chọn đánh dấu tất cả đã đọc hoặc ẩn một thông báo khỏi danh sách cá nhân.<br>
    6. Người dùng mở phần <strong>Cài đặt thông báo</strong>, chọn loại muốn nhận, phạm vi địa điểm, mức cảnh báo và giờ yên lặng.<br>
    7. Người dùng chọn <strong>Lưu</strong>; hệ thống xác nhận và hiển thị cài đặt đang có hiệu lực.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    1.1 Chưa đăng nhập hoặc phiên hết hạn: giao diện yêu cầu đăng nhập để xem thông báo.<br>
    4.1 Thông báo không thuộc tài khoản hoặc không còn tồn tại: giao diện thông báo không thể mở hay cập nhật mục đó.<br>
    7.1 Cài đặt sai định dạng: giao diện đánh dấu lựa chọn cần sửa và giữ cài đặt đã lưu.<br>
    7.2 Người dùng chưa cấp quyền nhận thông báo, thiết bị chưa đăng ký, token không còn hợp lệ hoặc dịch vụ đẩy chưa được cấu hình: thông báo đẩy có thể không tới thiết bị; việc xem danh sách thông báo qua API vẫn là luồng riêng.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    Quản trị viên mở phần <strong>Thông báo hệ thống</strong> trong mục <strong>Quản trị</strong>, nhập tiêu đề, nội dung, mức độ và thời hạn, rồi chọn gửi. Giao diện xác nhận và hiển thị thông báo trong danh sách đã gửi.<br>
    Trên ứng dụng di động, khi người dùng cấp quyền nhận thông báo, ứng dụng đăng ký hoặc làm mới token thiết bị sau khi đăng nhập và mỗi lần mở. Khi có thông báo mới, backend có thể đẩy qua Firebase Cloud Messaging (FCM) tới thiết bị đã đăng ký nếu dịch vụ được cấu hình. Ứng dụng hủy đăng ký thiết bị trước khi đăng xuất. Đăng ký và hủy đăng ký được kiểm tra theo tài khoản hiện tại.
  </td></tr>
</table>

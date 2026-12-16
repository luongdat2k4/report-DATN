### 2.12. Quản lý thông báo

Chức năng này cho phép người dùng đã đăng nhập xem, đánh dấu đã đọc, ẩn và cài đặt thông báo. Người dùng có vai trò quản trị có thể gửi thông báo hệ thống và xem danh sách đã gửi.

Kịch bản chung cho chức năng được trình bày trong Bảng 2.13.

**Bảng 2.13: Kịch bản use case quản lý thông báo**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý thông báo</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập; người dùng có vai trò quản trị có thêm quyền gửi thông báo</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng có phiên đăng nhập hợp lệ; thao tác gửi thông báo hệ thống yêu cầu vai trò quản trị</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Người dùng chỉ thay đổi trạng thái thông báo của chính mình; yêu cầu cài đặt sai không ghi đè giá trị đã lưu</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Danh sách, trạng thái đã đọc và cài đặt thông báo được cập nhật theo tài khoản</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở mục <strong>Thông báo</strong> hoặc chọn biểu tượng chuông.<br>
    2. Giao diện hiển thị số thông báo chưa đọc và danh sách thông báo theo thời gian.<br>
    3. Người dùng lọc danh sách theo trạng thái hoặc loại thông báo.<br>
    4. Người dùng mở một thông báo; giao diện hiển thị nội dung và đánh dấu thông báo đã đọc.<br>
    5. Người dùng có thể đánh dấu tất cả đã đọc hoặc ẩn thông báo khỏi danh sách cá nhân.<br>
    6. Người dùng mở phần <strong>Cài đặt thông báo</strong>, chọn loại muốn nhận, phạm vi địa điểm, mức cảnh báo và giờ yên lặng.<br>
    7. Người dùng chọn <strong>Lưu</strong>; hệ thống xác nhận và hiển thị cài đặt đang có hiệu lực.<br>
    Người dùng có thể làm mới hoặc tải thêm thông báo, đánh dấu tất cả đã đọc và chỉnh loại, phạm vi, mức nhận cùng giờ yên lặng.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    1.1 Chưa đăng nhập hoặc phiên hết hạn: giao diện yêu cầu đăng nhập để xem thông báo.<br>
    4.1 Thông báo không thuộc tài khoản hoặc không còn tồn tại: giao diện thông báo không thể mở hay cập nhật mục đó.<br>
    7.1 Cài đặt sai định dạng: giao diện đánh dấu lựa chọn cần sửa và giữ cài đặt đã lưu.<br>
    Không tải hoặc cập nhật được thông báo: thông báo lỗi và cho thử lại. Giờ yên lặng bật nhưng giờ bắt đầu trùng giờ kết thúc thì không chấp nhận lưu.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    1. Người dùng có vai trò quản trị mở phần <strong>Thông báo hệ thống</strong> trong mục <strong>Quản trị</strong>, nhập tiêu đề, nội dung, mức độ và thời hạn, rồi chọn gửi. Giao diện xác nhận và hiển thị thông báo trong danh sách đã gửi.<br>
    Người dùng có thể mở cài đặt thông báo trực tiếp từ mục tài khoản mà không cần mở một thông báo cụ thể.
  </td></tr>
</table>

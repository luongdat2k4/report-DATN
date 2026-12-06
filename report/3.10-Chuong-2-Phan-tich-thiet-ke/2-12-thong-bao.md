### 2.12. Quản lý thông báo

Chức năng này cho phép người dùng đã đăng nhập xem, đánh dấu đã đọc, ẩn và cài đặt thông báo. Người dùng có vai trò quản trị có thể gửi thông báo hệ thống và xem danh sách đã gửi.

Kịch bản trên web và ứng dụng di động lần lượt được trình bày trong Bảng 26 và Bảng 27.

**Bảng 26: Kịch bản use case quản lý thông báo (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý thông báo (trên web)</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập; người dùng có vai trò quản trị có thêm quyền gửi thông báo</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng có phiên đăng nhập hợp lệ; thao tác gửi thông báo hệ thống yêu cầu vai trò quản trị</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Người dùng chỉ thay đổi trạng thái thông báo của chính mình; yêu cầu cài đặt sai không ghi đè giá trị đã lưu</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Danh sách, trạng thái đã đọc và cài đặt thông báo được cập nhật theo tài khoản</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
    1. Người dùng mở mục <strong>Thông báo</strong> hoặc chọn biểu tượng chuông trên web.<br>
    2. Trang web hiển thị số thông báo chưa đọc và danh sách thông báo theo thời gian.<br>
    3. Người dùng chọn bộ lọc trạng thái hoặc loại thông báo để thu hẹp danh sách.<br>
    4. Người dùng mở một thông báo; giao diện web hiển thị nội dung và đánh dấu thông báo đã đọc.<br>
    5. Người dùng có thể chọn đánh dấu tất cả đã đọc hoặc ẩn một thông báo khỏi danh sách cá nhân.<br>
    6. Người dùng mở phần <strong>Cài đặt thông báo</strong>, chọn loại muốn nhận, phạm vi địa điểm, mức cảnh báo và giờ yên lặng.<br>
    7. Người dùng chọn <strong>Lưu</strong>; hệ thống xác nhận và hiển thị cài đặt đang có hiệu lực.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên web:</strong><br>
    1.1 Chưa đăng nhập hoặc phiên hết hạn: giao diện web yêu cầu đăng nhập để xem thông báo.<br>
    4.1 Thông báo không thuộc tài khoản hoặc không còn tồn tại: giao diện web thông báo không thể mở hay cập nhật mục đó.<br>
    7.1 Cài đặt sai định dạng: giao diện web đánh dấu lựa chọn cần sửa và giữ cài đặt đã lưu.<br>
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên web:</strong><br>
    1. Người dùng có vai trò quản trị mở phần <strong>Thông báo hệ thống</strong> trong mục <strong>Quản trị</strong>, nhập tiêu đề, nội dung, mức độ và thời hạn, rồi chọn gửi. Giao diện web xác nhận và hiển thị thông báo trong danh sách đã gửi.
  </td></tr>
</table>

**Bảng 27: Kịch bản use case quản lý thông báo (trên ứng dụng di động)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý thông báo — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập vào app và có kết nối tới dịch vụ thông báo.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Danh sách, số chưa đọc và trạng thái thông báo được cập nhật; cài đặt hợp lệ được lưu theo tài khoản.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Người dùng mở Tài khoản rồi chọn biểu tượng chuông để vào màn hình Thông báo.<br>
    2. App tải trang thông báo đầu tiên cùng tổng số và số thông báo chưa đọc.<br>
    3. Người dùng chọn Tất cả hoặc Chưa đọc, kết hợp bộ lọc loại thông báo; app tải lại danh sách.<br>
    4. Người dùng chạm một thông báo; app gửi cập nhật đã đọc nếu cần, tải lại danh sách và mở hộp thoại nội dung chi tiết.<br>
    5. Người dùng chọn Đọc tất cả hoặc mở menu của một thông báo để xóa khỏi danh sách cá nhân.<br>
    6. Người dùng kéo xuống để làm mới hoặc chọn Tải thêm khi còn thông báo.<br>
    7. Người dùng mở biểu tượng cài đặt trên màn hình Thông báo, hoặc vào Tài khoản → Cài đặt thông báo, điều chỉnh bật/tắt, loại, phạm vi, mức và giờ yên lặng rồi chọn Lưu.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên app:</strong><br>
    1. Tải hoặc cập nhật thông báo thất bại: app hiển thị lỗi và có thao tác thử lại; không mặc định coi cập nhật đã thành công.<br>
    2. Danh sách không có mục phù hợp: app hiển thị chưa có thông báo.<br>
    3. Giờ yên lặng được bật nhưng giờ bắt đầu trùng giờ kết thúc: app báo lỗi trước khi gửi; backend từ chối cài đặt thì app giữ màn hình chỉnh sửa.<br>
    4. Không thể làm mới phiên: app chuyển về Đăng nhập.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên app:</strong><br>
    1. Người dùng mở trực tiếp Cài đặt thông báo từ mục Tài khoản để thay đổi cách nhận thông báo, không cần mở một thông báo cụ thể.
  </td></tr>
</table>

**Phạm vi thông báo đẩy trên ứng dụng di động:** App hiện chưa tích hợp FCM. Backend có API đăng ký và hủy đăng ký thiết bị; việc nhận thông báo đẩy còn phụ thuộc tích hợp FCM trên app, quyền nhận thông báo, token thiết bị hợp lệ và cấu hình dịch vụ đẩy. Khi triển khai tích hợp, app cần cập nhật đăng ký theo tài khoản và hủy đăng ký thiết bị trước khi đăng xuất. Danh sách thông báo trong app được tải riêng từ dịch vụ thông báo.

## 2. Một số chức năng chính của hệ thống

### 2.1. Đăng ký tài khoản

Chức năng đăng ký cho phép người dùng tạo tài khoản bằng thư điện tử, họ tên và mật khẩu. Tài khoản mới có vai trò người dùng thông thường và được đăng nhập ngay sau khi đăng ký thành công.

Kịch bản trên web và ứng dụng di động lần lượt được trình bày trong Bảng 4 và Bảng 5.

**Bảng 4: Kịch bản use case đăng ký tài khoản (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Đăng ký tài khoản (trên web)</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng chưa có tài khoản</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đang mở trang đăng ký trên trình duyệt, chưa có tài khoản trong hệ thống; website kết nối được dịch vụ tài khoản</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không tạo bản ghi trùng định danh, không lưu mật khẩu ở dạng đọc được; khi xảy ra lỗi không để lại tài khoản tạo dở</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Tài khoản mới hoạt động với vai trò người dùng; website lưu phiên đăng nhập và chuyển người dùng tới trang chính sau khi hệ thống ghi nhận đăng ký thành công</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
    1. Người dùng truy cập website bằng trình duyệt và chọn <strong>Đăng ký</strong> từ trang chào hoặc trang đăng nhập.<br>
    2. Trang web hiển thị biểu mẫu gồm họ tên, thư điện tử, số điện thoại tùy chọn, mật khẩu và xác nhận mật khẩu.<br>
    3. Người dùng điền thông tin và chọn <strong>Đăng ký</strong>.<br>
    4. Hệ thống kiểm tra trường bắt buộc, định dạng thư điện tử, số điện thoại nếu có, sự trùng khớp của hai mật khẩu và việc trùng định danh; khi hợp lệ, hệ thống tạo tài khoản với vai trò người dùng thông thường.<br>
    5. Trang web thông báo tạo tài khoản thành công, đăng nhập cho người dùng và chuyển tới trang chính của website.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên web:</strong><br>
    3.1 Thiếu thông tin hoặc dữ liệu sai định dạng: giao diện web đánh dấu trường cần sửa và giữ nguyên thông tin đã nhập.<br>
    4.1 Thư điện tử hoặc số điện thoại đã được sử dụng: trang web hiển thị thông báo tại trường tương ứng để người dùng chọn thông tin khác.<br>
    4.2 Không thể tạo tài khoản do lỗi hệ thống: giao diện web thông báo thử lại; người dùng vẫn ở trang đăng ký.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên web:</strong><br>
    1. Người dùng chọn Google hoặc Microsoft trên trang đăng ký nếu phương thức đó được hiển thị. Trình duyệt chuyển tới trang xác thực của nhà cung cấp; khi xác thực thành công, hệ thống tạo hoặc liên kết tài khoản, sau đó trình duyệt trở về website với phiên đăng nhập hợp lệ.
  </td></tr>
</table>

**Bảng 5: Kịch bản use case đăng ký tài khoản (trên ứng dụng di động)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Đăng ký tài khoản — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng chưa có tài khoản</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đang ở màn hình Đăng nhập và chưa có tài khoản; thiết bị kết nối được dịch vụ tài khoản.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Tài khoản mới có vai trò USER; app lưu cặp mã thông báo và mở màn hình Dự báo.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Người dùng chọn Đăng ký ngay trên màn hình Đăng nhập.<br>
    2. App mở màn hình Đăng ký gồm họ tên, thư điện tử, mật khẩu, xác nhận mật khẩu và ô đồng ý điều khoản.<br>
    3. Người dùng nhập thông tin, đồng ý điều khoản rồi chọn Đăng ký.<br>
    4. App kiểm tra họ tên, định dạng thư điện tử, mật khẩu tối thiểu tám ký tự có chữ và số, xác nhận mật khẩu và sự đồng ý điều khoản; hợp lệ mới gửi yêu cầu tạo tài khoản.<br>
    5. Hệ thống tạo tài khoản và trả về phiên đăng nhập; app lưu mã truy cập, mã làm mới.<br>
    6. Màn hình Đăng ký trả kết quả thành công về màn hình Đăng nhập; app mở Dự báo và xóa các màn hình xác thực khỏi ngăn xếp điều hướng.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên app:</strong><br>
    1. Thiếu thông tin, mật khẩu không đạt yêu cầu, xác nhận không khớp hoặc chưa đồng ý điều khoản: app đánh dấu lỗi và chưa gửi yêu cầu.<br>
    2. Thư điện tử đã được dùng hoặc backend từ chối dữ liệu: app hiển thị lỗi trường tương ứng hoặc lỗi chung và giữ màn hình Đăng ký.<br>
    3. Mất mạng, quá thời gian chờ hoặc lỗi hệ thống: app báo lỗi để người dùng thử lại.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên app:</strong><br>
    1. Người dùng chọn quay lại hoặc liên kết Đăng nhập thì đóng màn hình Đăng ký mà không tạo tài khoản. Đăng nhập Google thực hiện từ màn hình Đăng nhập.
  </td></tr>
</table>

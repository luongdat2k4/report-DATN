### 2.2. Đăng nhập và cấp lại phiên đăng nhập

Chức năng đăng nhập cho phép người dùng xác thực bằng mật khẩu, mã OTP hoặc tài khoản Google/Microsoft khi phương thức tương ứng khả dụng. Hệ thống hỗ trợ làm mới phiên để người dùng tiếp tục sử dụng khi mã truy cập hết hạn.

Kịch bản chung cho chức năng được trình bày trong Bảng 2.3.

**Bảng 2.3: Kịch bản use case đăng nhập và cấp lại phiên đăng nhập**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Đăng nhập và cấp lại phiên đăng nhập</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Với đăng nhập bằng mật khẩu, tài khoản đã tồn tại và đang hoạt động. Với mã xác thực điện thoại hoặc nhà cung cấp bên ngoài, phương thức tương ứng phải khả dụng; hệ thống có thể tạo tài khoản khi xác thực thành công nếu phương thức đó hỗ trợ. Tài khoản đã có không được ở trạng thái bị khóa</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không cấp mã thông báo khi thông tin xác thực không đúng; thông điệp lỗi không tiết lộ tài khoản có tồn tại hay không; mọi lần thử đều được ghi nhật ký</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Giao diện nhận thông tin tài khoản và cặp mã thông báo, lưu phiên đăng nhập và chuyển tới trang chính; hệ thống lưu mã làm mới ở dạng băm và ghi nhật ký xác thực</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở trang <strong>Đăng nhập</strong>.<br>
    2. Giao diện hiển thị các phương thức đăng nhập đang khả dụng.<br>
    3. Người dùng nhập thư điện tử hoặc số điện thoại cùng mật khẩu, rồi chọn <strong>Đăng nhập</strong>.<br>
    4. Hệ thống xác thực, thông báo thành công và mở trang chính.<br>
    5. Khi mã truy cập hết hạn, hệ thống dùng mã làm mới còn hiệu lực để lấy cặp mã mới và duy trì phiên.<br>
    Khi mở ứng dụng, hệ thống có thể kiểm tra phiên đã lưu và mở màn hình chính nếu phiên hợp lệ. Người dùng có thể chọn ghi nhớ đăng nhập trước khi xác thực.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Bỏ trống định danh hoặc mật khẩu: giao diện yêu cầu nhập đủ thông tin.<br>
    4.1 Thông tin đăng nhập không đúng: giao diện hiển thị thông báo chung và cho phép nhập lại.<br>
    4.2 Tài khoản bị khóa: hệ thống thông báo tài khoản không thể đăng nhập.<br>
    5.1 Không thể duy trì phiên: hệ thống đưa người dùng về trạng thái chưa đăng nhập và yêu cầu đăng nhập lại.<br>
    Không lấy được trạng thái phiên do lỗi mạng: hiển thị lỗi và cho thử lại; nếu phiên không thể làm mới thì xóa phiên và yêu cầu đăng nhập lại.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    1. Người dùng có thể chọn đăng nhập bằng mã gửi tới số điện thoại hoặc bằng Google/Microsoft khi phương thức đó được hiển thị. Giao diện hiển thị ô nhập mã đối với đăng nhập bằng số điện thoại. Với Google/Microsoft, giao diện chuyển tới trang xác thực của nhà cung cấp rồi trở về hệ thống khi xác thực thành công.<br>
    Nếu người dùng hủy xác thực với nhà cung cấp, hệ thống giữ màn hình đăng nhập.
  </td></tr>
</table>

### 2.2. Đăng nhập và cấp lại phiên đăng nhập

Chức năng đăng nhập cho phép người dùng xác thực bằng mật khẩu, mã OTP hoặc tài khoản Google/Microsoft khi phương thức tương ứng khả dụng. Hệ thống hỗ trợ làm mới phiên để người dùng tiếp tục sử dụng khi mã truy cập hết hạn.

Kịch bản trên web và ứng dụng di động lần lượt được trình bày trong Bảng 6 và Bảng 7.

**Bảng 6: Kịch bản use case đăng nhập (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Đăng nhập và cấp lại phiên đăng nhập (trên web)</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Với đăng nhập bằng mật khẩu, tài khoản đã tồn tại và đang hoạt động. Với mã xác thực điện thoại hoặc nhà cung cấp bên ngoài, phương thức tương ứng phải khả dụng; hệ thống có thể tạo tài khoản khi xác thực thành công nếu phương thức đó hỗ trợ. Tài khoản đã có không được ở trạng thái bị khóa</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không cấp mã thông báo khi thông tin xác thực không đúng; thông điệp lỗi không tiết lộ tài khoản có tồn tại hay không; mọi lần thử đều được ghi nhật ký</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Website nhận thông tin tài khoản và cặp mã thông báo, lưu phiên đăng nhập và chuyển tới trang chính; hệ thống lưu mã làm mới ở dạng băm và ghi nhật ký xác thực</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
    1. Người dùng truy cập website bằng trình duyệt và mở trang <strong>Đăng nhập</strong>.<br>
    2. Trang web hiển thị các phương thức đăng nhập đang khả dụng.<br>
    3. Người dùng nhập thư điện tử hoặc số điện thoại cùng mật khẩu, rồi chọn <strong>Đăng nhập</strong>.<br>
    4. Hệ thống kiểm tra thông tin, hiển thị trạng thái đăng nhập thành công và chuyển người dùng tới trang chính của website.<br>
    5. Khi mã truy cập hết hạn, website dùng mã làm mới còn hiệu lực để yêu cầu cấp lại phiên; hệ thống kiểm tra và cấp cặp mã mới để người dùng tiếp tục thao tác.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên web:</strong><br>
    3.1 Bỏ trống định danh hoặc mật khẩu: giao diện web yêu cầu nhập đủ thông tin.<br>
    4.1 Thông tin đăng nhập không đúng: trang web hiển thị thông báo chung và cho phép nhập lại.<br>
    4.2 Tài khoản bị khóa: hệ thống thông báo tài khoản không thể đăng nhập.<br>
    5.1 Không thể duy trì phiên: website đưa người dùng về trạng thái chưa đăng nhập và yêu cầu đăng nhập lại.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên web:</strong><br>
    1. Người dùng có thể chọn đăng nhập bằng mã gửi tới số điện thoại hoặc bằng Google/Microsoft khi phương thức đó được hiển thị. Trang web hiển thị ô nhập mã đối với đăng nhập bằng số điện thoại. Với Google/Microsoft, trình duyệt chuyển tới trang xác thực của nhà cung cấp rồi trở về website khi xác thực thành công.
  </td></tr>
</table>

**Bảng 7: Kịch bản use case đăng nhập (trên ứng dụng di động)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Đăng nhập và cấp lại phiên đăng nhập — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Để đăng nhập bằng mật khẩu, tài khoản phải tồn tại và hoạt động; đăng nhập Google cần cấu hình Google phù hợp với thiết bị.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>App lưu phiên theo lựa chọn ghi nhớ và đưa người dùng tới Dự báo; khi làm mới thành công, yêu cầu đang lỗi phiên được gọi lại.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Người dùng mở app; màn hình khởi động kiểm tra phiên đã lưu.<br>
    2. Nếu có phiên, app kiểm tra thông tin tài khoản; phiên hợp lệ thì mở Dự báo. Nếu chưa có phiên thì mở Đăng nhập.<br>
    3. Người dùng nhập thư điện tử hoặc số điện thoại cùng mật khẩu, chọn trạng thái Ghi nhớ đăng nhập rồi chọn Đăng nhập.<br>
    4. App kiểm tra định danh và mật khẩu trước khi gửi yêu cầu xác thực.<br>
    5. Xác thực thành công, app lưu cặp mã thông báo theo lựa chọn ghi nhớ, mở Dự báo và xóa các màn hình xác thực khỏi ngăn xếp điều hướng.<br>
    6. Trong quá trình sử dụng, app đính kèm mã truy cập cho yêu cầu cần xác thực. Khi gặp lỗi phiên có thể làm mới, app dùng mã làm mới để lấy cặp mã mới và gọi lại yêu cầu.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên app:</strong><br>
    1. Định danh sai định dạng hoặc thiếu mật khẩu: app hiển thị lỗi trước khi gọi dịch vụ.<br>
    2. Sai thông tin đăng nhập hoặc tài khoản bị khóa: app hiển thị thông báo trả về và không mở Dự báo.<br>
    3. Không thể làm mới phiên do phiên không còn hợp lệ: app xóa phiên và chuyển về Đăng nhập; lỗi mạng khi kiểm tra phiên ở màn hình khởi động được hiển thị kèm nút Thử lại.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên app:</strong><br>
    1. Người dùng chọn Google, chọn tài khoản trong giao diện xác thực của Google; app lấy Google ID token và gửi tới backend để đổi lấy phiên của hệ thống, sau đó lưu phiên và mở Dự báo. Nếu người dùng hủy chọn tài khoản Google, app giữ màn hình Đăng nhập và không báo lỗi.
  </td></tr>
</table>

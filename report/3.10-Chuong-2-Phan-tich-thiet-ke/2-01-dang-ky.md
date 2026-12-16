## 2. Một số chức năng chính của hệ thống

### 2.1. Đăng ký tài khoản

Chức năng đăng ký cho phép người dùng tạo tài khoản bằng thư điện tử, họ tên và mật khẩu. Tài khoản mới có vai trò người dùng thông thường và được đăng nhập ngay sau khi đăng ký thành công.

Kịch bản chung cho chức năng được trình bày trong Bảng 2.2.

**Bảng 2.2: Kịch bản use case đăng ký tài khoản**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Đăng ký tài khoản</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng chưa có tài khoản</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng chưa có tài khoản, đang mở màn hình đăng ký và kết nối được dịch vụ tài khoản.</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không tạo bản ghi trùng định danh, không lưu mật khẩu ở dạng đọc được; khi xảy ra lỗi không để lại tài khoản tạo dở</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Tài khoản mới hoạt động với vai trò người dùng; hệ thống lưu phiên đăng nhập và chuyển người dùng tới trang chính sau khi hệ thống ghi nhận đăng ký thành công</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng chọn <strong>Đăng ký</strong> từ trang chào hoặc Đăng nhập.<br>
    2. Giao diện hiển thị biểu mẫu gồm họ tên, thư điện tử, số điện thoại tùy chọn, mật khẩu và xác nhận mật khẩu.<br>
    3. Người dùng điền thông tin và chọn <strong>Đăng ký</strong>.<br>
    4. Hệ thống kiểm tra thông tin bắt buộc, định dạng, xác nhận mật khẩu và trùng định danh; hợp lệ thì tạo tài khoản người dùng.<br>
    5. Giao diện thông báo thành công, thiết lập phiên đăng nhập và mở trang chính.<br>
    Biểu mẫu có thể yêu cầu người dùng đồng ý điều khoản; mật khẩu được kiểm tra theo quy định trước khi tạo tài khoản.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Thiếu thông tin hoặc dữ liệu sai định dạng: giao diện đánh dấu trường cần sửa và giữ nguyên thông tin đã nhập.<br>
    4.1 Thư điện tử hoặc số điện thoại đã được sử dụng: giao diện hiển thị thông báo tại trường tương ứng để người dùng chọn thông tin khác.<br>
    4.2 Không thể tạo tài khoản do lỗi hệ thống: giao diện thông báo thử lại; người dùng vẫn ở trang đăng ký.<br>
    Chưa đồng ý điều khoản khi được yêu cầu hoặc mật khẩu chưa đạt yêu cầu: hệ thống báo lỗi và chưa tạo tài khoản. Mất mạng hoặc quá thời gian chờ: thông báo để thử lại.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    1. Người dùng chọn Google hoặc Microsoft trên trang đăng ký nếu phương thức đó được hiển thị. Giao diện chuyển tới trang xác thực của nhà cung cấp; khi xác thực thành công, hệ thống tạo hoặc liên kết tài khoản, sau đó giao diện trở về hệ thống với phiên đăng nhập hợp lệ.<br>
    Người dùng có thể quay lại màn hình đăng nhập mà không tạo tài khoản.
  </td></tr>
</table>

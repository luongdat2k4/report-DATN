## 2. Một số chức năng chính của hệ thống

### 2.1. Đăng ký tài khoản

Chức năng đăng ký cho phép khách tạo tài khoản mới bằng địa chỉ thư điện tử, kèm số điện thoại tùy chọn, sau đó sử dụng ngay mà không phải chờ phê duyệt. Hệ thống bắt buộc thư điện tử, còn số điện thoại chỉ cần hợp lệ khi được nhập; các trường khác như tổ chức công tác và ảnh đại diện được cập nhật sau trong phần hồ sơ. Tài khoản tạo mới luôn nhận vai trò `USER`, muốn có quyền nghiên cứu hoặc quản trị phải do quản trị viên gán. Dữ liệu vào gồm họ tên, thư điện tử, số điện thoại tùy chọn, mật khẩu và xác nhận mật khẩu; dữ liệu ra là thông tin tài khoản cùng cặp mã thông báo truy cập.

**Bảng 4: Kịch bản use case đăng ký tài khoản**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Đăng ký tài khoản</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Khách chưa có tài khoản</td></tr>
  <tr><td><strong>Kênh giao diện</strong></td><td>Web và ứng dụng di động</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng chưa có tài khoản trong hệ thống; dịch vụ tài khoản đang hoạt động và kết nối được cơ sở dữ liệu</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không tạo bản ghi trùng định danh, không lưu mật khẩu ở dạng đọc được; khi xảy ra lỗi không để lại tài khoản tạo dở</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Tài khoản mới ở trạng thái hoạt động với vai trò người dùng, có bản ghi thông tin đăng nhập, có nhật ký đăng ký và trả về cặp mã thông báo</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Khách chọn <strong>Đăng ký</strong> từ màn hình chào hoặc màn hình đăng nhập.<br>
    2. Hệ thống hiển thị biểu mẫu gồm họ tên, thư điện tử, số điện thoại tùy chọn, mật khẩu và xác nhận mật khẩu.<br>
    3. Khách điền thông tin và chọn <strong>Đăng ký</strong>.<br>
    4. Hệ thống kiểm tra trường bắt buộc, định dạng thư điện tử, số điện thoại nếu có, sự trùng khớp của hai mật khẩu và việc trùng định danh; khi hợp lệ, hệ thống tạo tài khoản với vai trò người dùng thông thường.<br>
    5. Hệ thống thông báo tạo tài khoản thành công, đăng nhập cho khách và chuyển tới màn hình chính của web hoặc ứng dụng di động.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Thiếu thông tin hoặc dữ liệu sai định dạng: giao diện đánh dấu trường cần sửa và giữ nguyên thông tin đã nhập.<br>
    4.1 Thư điện tử hoặc số điện thoại đã được sử dụng: hệ thống hiển thị thông báo tại trường tương ứng để khách chọn thông tin khác.<br>
    4.2 Không thể tạo tài khoản do lỗi hệ thống: giao diện thông báo thử lại; khách vẫn ở màn hình đăng ký.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    Khách chọn đăng ký qua Google hoặc Microsoft nếu phương thức đó được hiển thị. Sau khi xác thực tại nhà cung cấp, hệ thống tạo hoặc liên kết tài khoản và đưa khách về màn hình chính.
  </td></tr>
</table>

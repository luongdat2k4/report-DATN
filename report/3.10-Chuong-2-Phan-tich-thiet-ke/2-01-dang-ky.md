## 2. Một số chức năng chính của hệ thống

### 2.1. Đăng ký tài khoản

Chức năng đăng ký cho phép khách tạo tài khoản mới bằng địa chỉ thư điện tử, kèm số điện thoại tùy chọn, sau đó sử dụng ngay mà không phải chờ phê duyệt. Hệ thống bắt buộc thư điện tử, còn số điện thoại chỉ cần hợp lệ khi được nhập; các trường khác như tổ chức công tác và ảnh đại diện được cập nhật sau trong phần hồ sơ. Tài khoản tạo mới luôn nhận vai trò `USER`, muốn có quyền nghiên cứu hoặc quản trị phải do quản trị viên gán. Dữ liệu vào gồm họ tên, thư điện tử, số điện thoại tùy chọn, mật khẩu và xác nhận mật khẩu; dữ liệu ra là thông tin tài khoản cùng cặp mã thông báo truy cập.

Module dùng chung nghiệp vụ và dịch vụ xử lý cho hai nền tảng. Phần mô tả tổng quát nêu các khả năng của hệ thống; bảng đầu trình bày kịch bản trên web, còn kịch bản và phạm vi ứng dụng di động được đặc tả riêng ở cuối mục theo mã nguồn hiện tại.

**Bảng 4: Kịch bản use case đăng ký tài khoản (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Đăng ký tài khoản</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Khách chưa có tài khoản</td></tr>
  <tr><td><strong>Kênh giao diện của module</strong></td><td>Web và ứng dụng di động; biểu mẫu và cách điều hướng được đặc tả riêng bên dưới</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng chưa có tài khoản trong hệ thống; dịch vụ tài khoản đang hoạt động và kết nối được cơ sở dữ liệu</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không tạo bản ghi trùng định danh, không lưu mật khẩu ở dạng đọc được; khi xảy ra lỗi không để lại tài khoản tạo dở</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Tài khoản mới ở trạng thái hoạt động với vai trò người dùng, có bản ghi thông tin đăng nhập, có nhật ký đăng ký và trả về cặp mã thông báo</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
    1. Khách chọn <strong>Đăng ký</strong> từ màn hình chào hoặc màn hình đăng nhập.<br>
    2. Hệ thống hiển thị biểu mẫu gồm họ tên, thư điện tử, số điện thoại tùy chọn, mật khẩu và xác nhận mật khẩu.<br>
    3. Khách điền thông tin và chọn <strong>Đăng ký</strong>.<br>
    4. Hệ thống kiểm tra trường bắt buộc, định dạng thư điện tử, số điện thoại nếu có, sự trùng khớp của hai mật khẩu và việc trùng định danh; khi hợp lệ, hệ thống tạo tài khoản với vai trò người dùng thông thường.<br>
    5. Hệ thống thông báo tạo tài khoản thành công, đăng nhập cho khách và chuyển tới màn hình chính của web.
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

**Kịch bản trên ứng dụng di động**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Đăng ký tài khoản — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Khách chưa có tài khoản</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Khách đang ở màn hình Đăng nhập và chưa có tài khoản; thiết bị kết nối được dịch vụ tài khoản.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Tài khoản mới có vai trò USER; app lưu cặp mã thông báo và mở màn hình Dự báo.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Khách chọn Đăng ký ngay trên màn hình Đăng nhập.<br>
    2. App mở màn hình Đăng ký gồm họ tên, thư điện tử, mật khẩu, xác nhận mật khẩu và ô đồng ý điều khoản.<br>
    3. Khách nhập thông tin, đồng ý điều khoản rồi chọn Đăng ký.<br>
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
    1. Khách chọn quay lại hoặc liên kết Đăng nhập thì đóng màn hình Đăng ký mà không tạo tài khoản. Đăng nhập Google thực hiện từ màn hình Đăng nhập theo mục 2.2.
  </td></tr>
</table>

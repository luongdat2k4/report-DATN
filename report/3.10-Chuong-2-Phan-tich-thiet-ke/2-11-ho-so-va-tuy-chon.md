### 2.11. Quản lý hồ sơ và tùy chọn cá nhân

Chức năng này cho phép người dùng đã đăng nhập xem và cập nhật hồ sơ, đổi hoặc đặt mật khẩu, xem lịch sử hoạt động của chính mình và lưu các tùy chọn hiển thị. Hồ sơ gồm họ tên, số điện thoại và đơn vị công tác; địa chỉ thư điện tử và vai trò chỉ được xem, không thay đổi qua chức năng cập nhật hồ sơ. Các tùy chọn gồm vị trí mặc định, đơn vị nhiệt độ, đơn vị tốc độ gió, ngôn ngữ và chế độ giao diện.

Module dùng chung nghiệp vụ và dịch vụ xử lý cho hai nền tảng. Phần mô tả tổng quát nêu các khả năng của hệ thống; bảng đầu trình bày kịch bản trên web, còn kịch bản và phạm vi ứng dụng di động được đặc tả riêng ở cuối mục theo mã nguồn hiện tại.

**Bảng 14: Kịch bản use case quản lý hồ sơ và tùy chọn cá nhân (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý hồ sơ và tùy chọn cá nhân</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập</td></tr>
  <tr><td><strong>Kênh giao diện của module</strong></td><td>Web và ứng dụng di động; cách lưu tùy chọn và điều hướng khác nhau</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng có phiên đăng nhập hợp lệ</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Yêu cầu không hợp lệ không làm thay đổi hồ sơ, mật khẩu hoặc tùy chọn đã lưu</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Dữ liệu được cập nhật theo tài khoản và trả về giá trị mới để giao diện hiển thị</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
    1. Người dùng mở mục <strong>Tài khoản</strong> trên web.<br>
    2. Hệ thống hiển thị họ tên, thư điện tử, số điện thoại, đơn vị công tác và các thông tin tài khoản được phép xem.<br>
    3. Người dùng chọn <strong>Sửa</strong>, thay đổi các trường hồ sơ được phép rồi chọn <strong>Lưu</strong>.<br>
    4. Hệ thống xác nhận cập nhật và hiển thị thông tin hồ sơ mới.<br>
    5. Người dùng mở phần <strong>Tùy chọn</strong>, chọn vị trí mặc định, đơn vị đo, ngôn ngữ hoặc chế độ giao diện.<br>
    6. Người dùng chọn <strong>Lưu</strong>; hệ thống áp dụng các tùy chọn mới cho những màn hình liên quan.<br>
    7. Người dùng mở phần <strong>Lịch sử hoạt động</strong> để xem các thao tác gần đây của chính mình.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    1.1 Phiên đăng nhập không hợp lệ và không thể cấp lại theo mục 2.2: giao diện yêu cầu đăng nhập lại trước khi chỉnh sửa.<br>
    3.1 Họ tên rỗng, số điện thoại sai định dạng hoặc đơn vị công tác quá dài: giao diện đánh dấu trường cần sửa và giữ dữ liệu cũ.<br>
    6.1 Tùy chọn không hợp lệ hoặc không có thay đổi nào: giao diện thông báo và giữ cài đặt trước đó.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    Người dùng mở phần <strong>Mật khẩu</strong> để đổi hoặc đặt mật khẩu lần đầu. Hệ thống yêu cầu mật khẩu hiện tại khi tài khoản đã có mật khẩu, kiểm tra mật khẩu mới và xác nhận, thông báo thành công sau khi lưu và trả về cặp mã mới để ứng dụng cập nhật phiên.
  </td></tr>
</table>

**Kịch bản trên ứng dụng di động**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý hồ sơ và tùy chọn cá nhân — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập vào app; chỉnh sửa hồ sơ và mật khẩu cần kết nối tới dịch vụ tài khoản.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Hồ sơ mới được cập nhật ở màn hình Tài khoản; đổi mật khẩu cập nhật phiên; tùy chọn hiển thị được lưu riêng cho tài khoản trên thiết bị.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Người dùng mở Tài khoản; app lấy thông tin người đăng nhập và hiển thị hồ sơ, vai trò, trạng thái.<br>
    2. Người dùng chọn Thông tin cá nhân, sửa họ tên, số điện thoại hoặc đơn vị công tác rồi chọn lưu.<br>
    3. App kiểm tra dữ liệu, gửi cập nhật và trả hồ sơ mới về màn hình Tài khoản sau khi thành công.<br>
    4. Người dùng mở Đổi mật khẩu hoặc Đặt mật khẩu lần đầu tùy tình trạng tài khoản, nhập các trường được yêu cầu rồi xác nhận.<br>
    5. Sau khi đổi hoặc đặt mật khẩu thành công, app lưu cặp mã mới và quay lại Tài khoản.<br>
    6. Người dùng mở Tùy chọn cá nhân, chọn đơn vị nhiệt độ, đơn vị gió hoặc ngôn ngữ; app tự lưu mỗi thay đổi và cập nhật hiển thị.<br>
    7. Người dùng mở Lịch sử hoạt động để xem thao tác của mình theo luồng tại mục 2.10.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên app:</strong><br>
    1. Hồ sơ hoặc mật khẩu không hợp lệ: app đánh dấu lỗi và giữ màn hình chỉnh sửa.<br>
    2. Backend từ chối hoặc kết nối lỗi: app hiển thị thông báo, không báo đã lưu thành công.<br>
    3. Không lưu được tùy chọn trên thiết bị: app báo lỗi và giữ giá trị trước khi lưu thất bại.<br>
    4. Không thể duy trì phiên: app chuyển về Đăng nhập.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên app:</strong><br>
    1. Tài khoản chưa có mật khẩu được mở luồng đặt mật khẩu lần đầu; khi đã có mật khẩu thì app yêu cầu mật khẩu hiện tại. Người dùng có thể đăng xuất từ Tài khoản; app gửi yêu cầu đăng xuất nếu có mã làm mới, sau đó kết thúc phiên trên thiết bị.
  </td></tr>
</table>

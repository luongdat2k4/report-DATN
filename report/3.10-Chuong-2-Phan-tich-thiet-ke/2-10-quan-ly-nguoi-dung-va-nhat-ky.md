### 2.10. Quản lý người dùng và nhật ký thao tác

Chức năng này dành cho quản trị viên, cho phép quản lý tài khoản và theo dõi toàn bộ thao tác có ảnh hưởng tới hệ thống. Phần quản lý người dùng gồm tìm kiếm theo họ tên, thư điện tử, số điện thoại hoặc mã tài khoản; lọc theo vai trò và trạng thái; tạo tài khoản mới; gán lại danh sách vai trò; khóa hoặc mở khóa tài khoản kèm lý do. Phần nhật ký cho phép tra cứu theo hành động, kết quả, người thực hiện và khoảng thời gian, hiển thị ảnh chụp trạng thái trước và sau của đối tượng bị tác động. Hai quy tắc an toàn được áp dụng ở mọi thao tác: quản trị viên không thể tự gỡ quyền quản trị hoặc tự khóa tài khoản của mình, và hệ thống luôn phải còn ít nhất một tài khoản quản trị đang hoạt động.

Module dùng chung nghiệp vụ và dịch vụ xử lý cho hai nền tảng. Phần mô tả tổng quát nêu các khả năng của hệ thống; bảng đầu trình bày kịch bản trên web, còn kịch bản và phạm vi ứng dụng di động được đặc tả riêng ở cuối mục theo mã nguồn hiện tại.

**Bảng 13: Kịch bản use case quản lý người dùng và nhật ký thao tác (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý người dùng và nhật ký thao tác</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Quản trị viên</td></tr>
  <tr><td><strong>Kênh giao diện của module</strong></td><td>Web cho quản trị người dùng và nhật ký toàn hệ thống; app chỉ có lịch sử hoạt động cá nhân</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập với vai trò quản trị; tài khoản trong cơ sở dữ liệu vẫn còn hiệu lực và vẫn giữ vai trò quản trị</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không để hệ thống rơi vào trạng thái không còn quản trị viên hoạt động; thao tác bị từ chối không làm thay đổi dữ liệu; mọi thay đổi quyền và trạng thái đều được ghi nhật ký</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Tài khoản được tạo hoặc cập nhật đúng; quyền mới có hiệu lực từ lần cấp mã thông báo kế tiếp; nhật ký hiển thị đúng thao tác kèm thông tin người thực hiện</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
    1. Quản trị viên mở mục <strong>Quản trị</strong> và chọn phần <strong>Người dùng</strong>.<br>
    2. Hệ thống hiển thị danh sách tài khoản cùng vai trò, trạng thái và thời điểm đăng nhập gần nhất.<br>
    3. Quản trị viên tìm kiếm hoặc lọc danh sách theo từ khóa, vai trò và trạng thái.<br>
    4. Quản trị viên mở chi tiết một tài khoản và chọn chỉnh sửa vai trò.<br>
    5. Hệ thống hiển thị vai trò hiện có; quản trị viên chọn vai trò mới rồi lưu.<br>
    6. Quản trị viên chọn khóa hoặc mở khóa tài khoản, nhập lý do khi cần và xác nhận thao tác.<br>
    7. Hệ thống cập nhật trạng thái tài khoản và hiển thị thông báo thành công.<br>
    8. Quản trị viên chuyển sang phần <strong>Nhật ký</strong>, đặt bộ lọc rồi xem danh sách thao tác cùng thông tin trước và sau thay đổi.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    1.1 Tài khoản không còn quyền quản trị: giao diện từ chối mở phần quản trị.<br>
    5.1 Quản trị viên tự gỡ quyền của mình hoặc thay đổi làm mất quản trị viên cuối cùng: giao diện thông báo không thể lưu.<br>
    6.1 Quản trị viên tự khóa tài khoản hoặc nhập lý do không hợp lệ: giao diện từ chối thao tác và giữ trạng thái cũ.<br>
    8.1 Khoảng thời gian lọc sai thứ tự hoặc từ khóa quá dài: giao diện yêu cầu chỉnh bộ lọc.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    Người dùng thông thường mở phần lịch sử hoạt động trong <strong>Tài khoản</strong> để xem các thao tác của chính mình; họ không thấy nhật ký của tài khoản khác.
  </td></tr>
</table>

**Kịch bản trên ứng dụng di động**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý người dùng và nhật ký thao tác — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập vào app và mở mục Tài khoản.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Người dùng xem được lịch sử và chi tiết hoạt động của chính tài khoản; không có thao tác quản trị tài khoản khác trên app.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Người dùng mở Tài khoản rồi chọn Lịch sử hoạt động.<br>
    2. App tải nhật ký của người dùng đang đăng nhập.<br>
    3. Người dùng chọn bộ lọc hành động và khoảng thời gian; app tải lại danh sách phù hợp.<br>
    4. App trình bày các hoạt động theo nhóm ngày; người dùng cuộn để tải thêm khi còn dữ liệu.<br>
    5. Người dùng chạm một hoạt động để mở bảng chi tiết, xem kết quả và thông tin thay đổi được trả về.<br>
    6. Người dùng đóng bảng chi tiết hoặc quay lại Tài khoản.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên app:</strong><br>
    1. Không tải được lịch sử: app hiển thị lỗi và nút thử lại.<br>
    2. Không có hoạt động khớp bộ lọc: app hiển thị trạng thái trống.<br>
    3. Phiên không còn hợp lệ và không thể làm mới: app chuyển về Đăng nhập.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên app:</strong><br>
    1. Người dùng đổi bộ lọc hoặc khoảng ngày để xem nhóm hoạt động khác của chính mình; luồng này dùng chung với phần lịch sử cá nhân ở mục 2.11.
  </td></tr>
</table>

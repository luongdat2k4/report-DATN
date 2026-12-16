### 2.10. Quản lý người dùng và nhật ký thao tác

Chức năng này cho phép người dùng có vai trò quản trị tạo tài khoản, phân quyền, khóa hoặc mở khóa tài khoản và tra cứu nhật ký thao tác. Hệ thống ngăn tự khóa, tự gỡ quyền quản trị và các thay đổi làm mất tài khoản quản trị hoạt động cuối cùng.

Kịch bản chung cho chức năng được trình bày trong Bảng 2.11.

**Bảng 2.11: Kịch bản use case quản lý người dùng và nhật ký thao tác**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý người dùng và nhật ký thao tác</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập; người dùng có vai trò quản trị đối với thao tác quản lý tài khoản và nhật ký toàn hệ thống</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Phiên đăng nhập hợp lệ; thao tác quản trị yêu cầu tài khoản vẫn còn hiệu lực và giữ vai trò quản trị.</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không để hệ thống rơi vào trạng thái không còn người dùng có vai trò quản trị hoạt động; thao tác bị từ chối không làm thay đổi dữ liệu; mọi thay đổi quyền và trạng thái đều được ghi nhật ký</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Tài khoản được tạo hoặc cập nhật đúng; quyền mới có hiệu lực từ lần cấp mã thông báo kế tiếp; nhật ký hiển thị đúng thao tác kèm thông tin người thực hiện</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở <strong>Quản trị</strong> → <strong>Người dùng</strong>.<br>
    2. Giao diện hiển thị danh sách tài khoản cùng vai trò, trạng thái và thời điểm đăng nhập gần nhất.<br>
    3. Người dùng tìm kiếm hoặc lọc danh sách theo từ khóa, vai trò và trạng thái.<br>
    4. Người dùng mở chi tiết một tài khoản và chọn chỉnh sửa vai trò.<br>
    5. Giao diện hiển thị vai trò hiện có; người dùng chọn vai trò mới rồi lưu.<br>
    6. Người dùng chọn khóa hoặc mở khóa tài khoản, nhập lý do khi cần và xác nhận thao tác.<br>
    7. Hệ thống cập nhật trạng thái tài khoản và hiển thị thông báo thành công.<br>
    8. Người dùng mở <strong>Nhật ký</strong>, lọc và xem thao tác cùng thông tin trước, sau thay đổi.<br>
    Người dùng đã đăng nhập có thể mở lịch sử cá nhân, lọc theo hành động và thời gian, sau đó chọn một hoạt động để xem chi tiết.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    1.1 Tài khoản không còn quyền quản trị: giao diện từ chối mở phần quản trị.<br>
    5.1 Người dùng có vai trò quản trị tự gỡ quyền của mình hoặc thay đổi làm mất người dùng có vai trò quản trị cuối cùng: giao diện thông báo không thể lưu.<br>
    6.1 Người dùng có vai trò quản trị tự khóa tài khoản hoặc nhập lý do không hợp lệ: giao diện từ chối thao tác và giữ trạng thái cũ.<br>
    8.1 Khoảng thời gian lọc sai thứ tự hoặc từ khóa quá dài: giao diện yêu cầu chỉnh bộ lọc.<br>
    Không tải được lịch sử hoặc không có hoạt động khớp bộ lọc: thông báo lỗi hoặc trạng thái trống; phiên không thể làm mới thì yêu cầu đăng nhập lại.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    1. Người dùng thông thường mở phần lịch sử hoạt động trong trang <strong>Tài khoản</strong> trên hệ thống để xem các thao tác của chính mình; người dùng không thấy nhật ký của tài khoản khác.<br>
    Người dùng xem lịch sử cá nhân; chức năng quản trị tài khoản khác chỉ dành cho người có quyền.
  </td></tr>
</table>

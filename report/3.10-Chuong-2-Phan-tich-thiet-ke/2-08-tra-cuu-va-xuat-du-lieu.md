### 2.8. Tra cứu và xuất dữ liệu khí tượng

Chức năng này cho phép người dùng có vai trò nghiên cứu hoặc quản trị tra cứu dữ liệu quan trắc, theo dõi các lượt thu thập và xuất Excel. Người dùng chọn bộ lọc, tạo yêu cầu xuất và tải tệp khi xử lý hoàn tất.

Kịch bản trên web và ứng dụng di động lần lượt được trình bày trong Bảng 18 và Bảng 19.

**Bảng 18: Kịch bản use case tra cứu và xuất dữ liệu khí tượng (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Tra cứu và xuất dữ liệu khí tượng (trên web)</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng có vai trò nghiên cứu hoặc quản trị</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập với vai trò nghiên cứu hoặc quản trị; dữ liệu cần tra cứu đã được các tác vụ nền ghi vào cơ sở dữ liệu</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không trả về dữ liệu ngoài khoảng thời gian cho phép; yêu cầu xuất lỗi không tạo tệp rỗng; tệp xuất chỉ do người yêu cầu hoặc người dùng có vai trò quản trị tải được</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Bảng số liệu đúng bộ lọc và đơn vị; tệp Excel có tiêu đề và chứa dữ liệu theo bộ lọc trong giới hạn số dòng cho phép, ghi rõ nếu bị cắt bớt; tệp hết hiệu lực sau thời hạn lưu trữ</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
    1. Người dùng mở trang <strong>Dữ liệu</strong> trên website và chọn phần tra cứu dữ liệu quan trắc.<br>
    2. Giao diện web hiển thị bộ lọc gồm tỉnh, khoảng thời gian và độ chi tiết.<br>
    3. Người dùng đặt bộ lọc rồi chọn <strong>Áp dụng</strong>.<br>
    4. Trang web hiển thị bảng số liệu phù hợp, tổng số bản ghi và các trang kết quả.<br>
    5. Người dùng chọn <strong>Xuất Excel</strong> để tạo tệp theo bộ lọc đang xem.<br>
    6. Trang web hiển thị yêu cầu xuất trong danh sách cùng trạng thái chờ, đang xử lý hoặc hoàn tất.<br>
    7. Khi tệp sẵn sàng, người dùng chọn <strong>Tải xuống</strong>; trình duyệt tải tệp Excel về máy theo thiết lập tải xuống của người dùng.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên web:</strong><br>
    3.1 Khoảng thời gian vượt giới hạn: giao diện web yêu cầu thu hẹp khoảng thời gian trước khi tra cứu hoặc xuất.<br>
    4.1 Không có dữ liệu khớp bộ lọc: giao diện web hiển thị trạng thái không có dữ liệu và giữ bộ lọc để chỉnh sửa.<br>
    6.1 Tệp xuất bị cắt bớt do quá nhiều dòng: giao diện web ghi rõ giới hạn để người dùng thu hẹp bộ lọc.<br>
    6.2 Hàng đợi xuất đầy: hệ thống xóa yêu cầu vừa tạo, không báo đã tiếp nhận công việc và hướng dẫn thử lại.<br>
    6.3 Tạo tệp thất bại: hệ thống lưu trạng thái thất bại cùng lý do để người dùng xem lại.<br>
    7.1 Tệp chưa hoàn tất, đã hết hạn hoặc không còn tồn tại: hệ thống không cho tải và hiển thị trạng thái tương ứng; chỉ người yêu cầu hoặc người dùng có vai trò quản trị được tải tệp hợp lệ.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên web:</strong><br>
    1. Người dùng chuyển sang phần lượt thu thập để lọc theo nguồn và trạng thái. Khi cần xuất kết quả mô phỏng, người dùng chọn phiên mô phỏng trong biểu mẫu xuất rồi theo dõi và tải tệp tại cùng danh sách yêu cầu xuất.
  </td></tr>
</table>

**Bảng 19: Kịch bản use case tra cứu và xuất dữ liệu khí tượng (trên ứng dụng di động)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Tra cứu và xuất dữ liệu khí tượng — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng có vai trò nghiên cứu hoặc quản trị</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng có quyền RESEARCHER hoặc ADMIN và có kết nối tới dịch vụ Dữ liệu &amp; AI.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>App hiển thị dữ liệu theo bộ lọc, tạo được yêu cầu xuất và cho chia sẻ hoặc lưu tệp Excel qua chức năng của thiết bị khi tệp sẵn sàng.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Người dùng chọn Dữ liệu trên thanh điều hướng dưới; app kiểm tra quyền trước khi mở Dữ liệu &amp; AI.<br>
    2. Người dùng chọn thẻ Đầu vào để xem các lượt thu thập, hoặc Thực đo để tra cứu số liệu quan trắc.<br>
    3. Ở Đầu vào, người dùng lọc theo nguồn, trạng thái, khoảng ngày; ở Thực đo, người dùng chọn tỉnh, khoảng ngày và độ chi tiết giờ/ngày.<br>
    4. App hiển thị các bản ghi có phân trang; phần Thực đo còn có biểu đồ chuỗi số liệu.<br>
    5. Người dùng chọn Xuất Excel theo dữ liệu đang tra cứu; app tạo yêu cầu và chuyển sang thẻ Xuất file.<br>
    6. App hiển thị danh sách yêu cầu và tự cập nhật khi còn công việc chờ hoặc đang xử lý; thông báo trong app xuất hiện khi công việc được theo dõi chuyển sang hoàn tất.<br>
    7. Khi tệp sẵn sàng, người dùng chọn tải; app tải tệp vào thư mục tạm rồi mở bảng chia sẻ của thiết bị để người dùng chọn cách lưu hoặc gửi tệp.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên app:</strong><br>
    1. Không đủ quyền: app thông báo và không mở chức năng dữ liệu.<br>
    2. Không có bản ghi: app hiển thị trạng thái trống; lỗi tải có thao tác thử lại.<br>
    3. Tạo yêu cầu hoặc tải tệp bị từ chối, tệp hết hạn hay kết nối lỗi: app hiển thị lỗi; tải lỗi thì tải lại danh sách yêu cầu.<br>
    4. Không mở được bảng chia sẻ hoặc tải tệp thất bại: app báo lỗi, chưa coi là đã lưu tệp ra nơi người dùng chọn.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên app:</strong><br>
    1. Người dùng mở biểu mẫu tạo yêu cầu ngay tại Xuất file, chọn tập Thực đo hoặc Lượt thu thập, phạm vi tỉnh, khoảng ngày và các chỉ số nếu có. Người dùng có vai trò quản trị có thể bật xem yêu cầu xuất của mọi người dùng.
  </td></tr>
</table>

### 2.8. Tra cứu và xuất dữ liệu khí tượng

Chức năng này phục vụ nhu cầu tra cứu lại dữ liệu đã thu thập và xuất dữ liệu ra tệp để phân tích ngoài hệ thống. Người dùng có thể xem danh sách các lượt thu thập theo nguồn, trạng thái và khoảng thời gian, kèm thống kê số lượt thành công, số lượt thất bại và thời điểm đồng bộ gần nhất của từng nguồn. Ở chế độ tra cứu quan trắc, người dùng chọn tỉnh, khoảng thời gian và độ chi tiết theo giờ hoặc theo ngày để nhận về bảng số liệu có phân trang. Khi cần phân tích sâu hơn, người dùng tạo yêu cầu xuất dữ liệu theo bộ lọc hiện tại; hệ thống sinh tệp Excel ở chế độ nền và thông báo khi tệp sẵn sàng để tải về.

Phạm vi use case này là tra cứu dữ liệu nghiệp vụ và xuất tệp phục vụ nghiên cứu, yêu cầu vai trò nghiên cứu hoặc quản trị. Việc xem thời tiết đã qua bằng API lịch sử công khai được đặc tả tại mục 2.4, không kế thừa điều kiện phân quyền của use case này.

**Bảng 11: Kịch bản use case tra cứu và xuất dữ liệu khí tượng**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Tra cứu và xuất dữ liệu khí tượng</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Nhà nghiên cứu hoặc quản trị viên</td></tr>
  <tr><td><strong>Kênh giao diện</strong></td><td>Web</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập với vai trò nghiên cứu hoặc quản trị; dữ liệu cần tra cứu đã được các tác vụ nền ghi vào cơ sở dữ liệu</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không trả về dữ liệu ngoài khoảng thời gian cho phép; yêu cầu xuất lỗi không tạo tệp rỗng; tệp xuất chỉ do người yêu cầu hoặc quản trị viên tải được</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Bảng số liệu đúng bộ lọc và đơn vị; tệp Excel có tiêu đề và chứa dữ liệu theo bộ lọc trong giới hạn số dòng cho phép, ghi rõ nếu bị cắt bớt; tệp hết hiệu lực sau thời hạn lưu trữ</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở mục <strong>Dữ liệu</strong> và chọn phần tra cứu dữ liệu quan trắc.<br>
    2. Giao diện hiển thị bộ lọc gồm tỉnh, khoảng thời gian và độ chi tiết.<br>
    3. Người dùng đặt bộ lọc rồi chọn <strong>Áp dụng</strong>.<br>
    4. Hệ thống hiển thị bảng số liệu phù hợp, tổng số bản ghi và các trang kết quả.<br>
    5. Người dùng chọn <strong>Xuất Excel</strong> để tạo tệp theo bộ lọc đang xem.<br>
    6. Hệ thống hiển thị yêu cầu xuất trong danh sách cùng trạng thái chờ, đang xử lý hoặc hoàn tất.<br>
    7. Khi tệp sẵn sàng, người dùng chọn <strong>Tải xuống</strong> để lưu tệp.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Khoảng thời gian vượt giới hạn: giao diện yêu cầu thu hẹp khoảng thời gian trước khi tra cứu hoặc xuất.<br>
    4.1 Không có dữ liệu khớp bộ lọc: giao diện hiển thị trạng thái không có dữ liệu và giữ bộ lọc để chỉnh sửa.<br>
    6.1 Tệp xuất bị cắt bớt do quá nhiều dòng: giao diện ghi rõ giới hạn để người dùng thu hẹp bộ lọc.<br>
    6.2 Hàng đợi xuất đầy: hệ thống xóa yêu cầu vừa tạo, không báo đã tiếp nhận công việc và hướng dẫn thử lại.<br>
    6.3 Tạo tệp thất bại: hệ thống lưu trạng thái thất bại cùng lý do để người dùng xem lại.<br>
    7.1 Tệp chưa hoàn tất, đã hết hạn hoặc không còn tồn tại: hệ thống không cho tải và hiển thị trạng thái tương ứng; chỉ người yêu cầu hoặc quản trị viên được tải tệp hợp lệ.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    Người dùng chuyển sang phần lượt thu thập để lọc theo nguồn và trạng thái. Khi cần xuất kết quả mô phỏng, người dùng chọn phiên mô phỏng trong biểu mẫu xuất rồi theo dõi và tải tệp tại cùng danh sách yêu cầu xuất.
  </td></tr>
</table>

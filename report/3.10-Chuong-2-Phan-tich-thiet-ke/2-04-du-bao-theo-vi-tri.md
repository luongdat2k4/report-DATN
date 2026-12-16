### 2.4. Xem dự báo thời tiết theo vị trí

Chức năng dự báo cho phép người dùng xem thời tiết theo giờ, theo ngày và đối chiếu với ngày hôm trước tại vị trí được chọn. Dữ liệu dự báo sử dụng nguồn Open-Meteo; hệ thống còn hỗ trợ tra cứu thời tiết đã qua và chất lượng không khí.

Kịch bản chung cho chức năng được trình bày trong Bảng 2.5.

**Bảng 2.5: Kịch bản use case xem dự báo thời tiết theo vị trí**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Xem dự báo thời tiết theo vị trí</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã hoặc chưa đăng nhập</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Vị trí được chọn thuộc danh mục đơn vị hành chính của hệ thống. Xem dự báo cần dữ liệu tương ứng; tra cứu thời tiết đã qua cần khoảng ngày hợp lệ và dữ liệu quan trắc. Một số thao tác cần phiên đăng nhập hợp lệ. Thiếu dữ liệu được xử lý bằng trạng thái thông báo.</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không hiển thị dự báo của vị trí không tồn tại; khi một chỉ số thiếu dữ liệu thì để trống có ghi chú thay vì thay bằng số không</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Dữ liệu dự báo hoặc lịch sử quan trắc của vị trí được hiển thị đúng chế độ và đơn vị đo, kèm thông tin thời gian phù hợp; dữ liệu lịch sử không được thay bằng dự báo tương lai</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở trang <strong>Dự báo</strong> trên hệ thống.<br>
    2. Giao diện hiển thị vị trí hiện tại hoặc vị trí mặc định cùng thời tiết hiện tại.<br>
    3. Người dùng tìm địa danh, chọn trên bản đồ hoặc dùng định vị để đổi vị trí.<br>
    4. Giao diện hiển thị dự báo theo giờ dưới dạng biểu đồ và các chỉ số thời tiết, kèm thời điểm phát hành.<br>
    5. Người dùng chuyển sang dự báo theo ngày để xem nhiệt độ cao nhất, thấp nhất và diễn biến từng ngày.<br>
    6. Người dùng chọn ngày hoặc giờ để xem chi tiết.<br>
    7. Người dùng có thể đối chiếu dự báo với quan trắc ngày hôm trước.<br>
    Người dùng có thể xem chi tiết theo giờ hoặc ngày và đối chiếu hôm qua với hôm nay khi có dữ liệu.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Người dùng không cấp quyền vị trí: giao diện giữ ô tìm kiếm để chọn địa điểm thủ công.<br>
    3.2 Không tìm thấy địa điểm: giao diện thông báo và giữ vị trí đang xem.<br>
    4.1 Vị trí chưa có dữ liệu dự báo: giao diện hiển thị trạng thái chưa có dữ liệu và thời điểm cập nhật gần nhất.<br>
    7.1 Thiếu số liệu quan trắc: phần đối chiếu chỉ hiển thị các giờ có dữ liệu và ghi rõ phần còn thiếu.<br>
    Nếu không lấy được tọa độ thì hệ thống thông báo và cho phép thử lại hoặc chọn địa điểm theo cách được hỗ trợ. Nếu chỉ tải phần so sánh thất bại, dự báo đã tải vẫn được giữ.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    1. Người dùng đã đăng nhập chọn một địa điểm yêu thích hoặc địa điểm xem gần đây. Giao diện mở ngay dự báo của địa điểm đó; người dùng cũng có thể mở phần chất lượng không khí khi vị trí cấp tỉnh có dữ liệu.<br>
    2. Khi tra cứu thời tiết đã qua, người dùng chọn vị trí, khoảng ngày và độ chi tiết theo giờ hoặc theo ngày. Hệ thống kiểm tra khoảng thời gian rồi trả số liệu lịch sử tương ứng; nếu không có dữ liệu hoặc khoảng ngày không hợp lệ thì thông báo rõ, không thay bằng dự báo tương lai.<br>
    Sau khi khắc phục quyền định vị hoặc kết nối, người dùng có thể chọn thử lại để tải dự báo.
  </td></tr>
</table>

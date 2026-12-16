### 2.7. Xem kết quả và đánh giá sai số của mô phỏng

Chức năng này cho phép người dùng có vai trò nghiên cứu hoặc quản trị xem kết quả mô phỏng theo thời gian và khu vực, đối chiếu với dữ liệu nền. Khi có số liệu quan trắc phù hợp, hệ thống hỗ trợ tính và hiển thị sai số.

Kịch bản chung cho chức năng được trình bày trong Bảng 2.8.

**Bảng 2.8: Kịch bản use case xem kết quả và đánh giá sai số của mô phỏng**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Xem kết quả và đánh giá sai số của mô phỏng</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng có vai trò nghiên cứu hoặc quản trị</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập với vai trò nghiên cứu hoặc quản trị; phiên mô phỏng ở trạng thái hoàn tất; với chức năng đánh giá thì cần có số liệu quan trắc tương ứng với khoảng thời gian của phiên</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Chỉ người tạo phiên hoặc người dùng có vai trò quản trị được xem; không hiển thị số liệu của tỉnh không thuộc phiên; không tính đánh giá cho các giờ chưa xảy ra</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Kết quả hiển thị đúng theo giờ và theo tỉnh, kèm đường nền và nguồn của đường nền; nếu yêu cầu đánh giá thì trả về bộ độ đo sai số kèm tỉ lệ phủ dữ liệu</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở <strong>Mô phỏng</strong> và xem danh sách phiên đã chạy.<br>
    2. Giao diện hiển thị kịch bản, thời điểm chạy, trạng thái và tiến độ từng phiên.<br>
    3. Người dùng chọn một phiên đã hoàn tất để mở trang kết quả.<br>
    4. Giao diện hiển thị bản đồ đối chiếu kết quả với dữ liệu nền và bảng giá trị theo tỉnh.<br>
    5. Người dùng chọn mốc trên thanh thời gian để xem kết quả tại giờ tương ứng.<br>
    6. Người dùng chọn một tỉnh để xem biểu đồ biến đổi trong toàn bộ phiên.<br>
    7. Người dùng có thể thêm ghi chú và chọn <strong>Lưu</strong> cho phiên.<br>
    8. Người dùng chọn <strong>Đánh giá</strong> để xem các chỉ số sai số và mức độ phủ của dữ liệu quan trắc.<br>
    Người dùng có thể chọn mốc thời gian và tỉnh để xem giá trị tương ứng trên bản đồ.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Phiên chưa hoàn tất hoặc đã thất bại: giao diện chỉ hiển thị trạng thái, tiến độ hoặc lý do lỗi.<br>
    5.1 Mốc giờ không có kết quả: giao diện chuyển về mốc khả dụng gần nhất.<br>
    6.1 Tỉnh thiếu dữ liệu nền: bảng và biểu đồ để trống giá trị tương ứng kèm ghi chú.<br>
    8.1 Chưa có số liệu quan trắc phù hợp: giao diện thông báo chưa thể đánh giá và vẫn cho xem kết quả mô phỏng.<br>
    Nếu phiên không thuộc phạm vi được phép hoặc kết quả chưa sẵn sàng, hệ thống từ chối hoặc thông báo trạng thái tương ứng.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    1. Người dùng mở lại một phiên đã được đánh giá. Giao diện hiển thị kết quả đánh giá đã lưu để xem ngay mà không yêu cầu tính lại.<br>
    2. Người dùng có thể mở khung trợ lý thời tiết trên hệ thống để yêu cầu giải thích kết quả của một phiên được phép truy cập. Hệ thống lấy kết quả phiên và chuỗi giá trị theo tỉnh để diễn giải, không tự tạo số liệu hoặc coi phần diễn giải là một lần tính đánh giá sai số mới.<br>
    Người dùng tiếp tục chọn chỉ số, thời điểm hoặc khu vực khác trong phạm vi phiên.
  </td></tr>
</table>

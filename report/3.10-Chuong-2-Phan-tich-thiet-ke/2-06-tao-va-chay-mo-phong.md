### 2.6. Tạo và chạy kịch bản mô phỏng thời tiết

Chức năng mô phỏng cho phép người dùng có vai trò nghiên cứu hoặc quản trị chọn khu vực, thời gian và điều chỉnh tham số khí tượng để tạo kịch bản. Hệ thống lưu kịch bản và chạy mô phỏng khi có mô hình AI sẵn sàng.

Kịch bản chung cho chức năng được trình bày trong Bảng 2.7.

**Bảng 2.7: Kịch bản use case tạo và chạy kịch bản mô phỏng thời tiết**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Tạo và chạy kịch bản mô phỏng thời tiết</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng có vai trò nghiên cứu hoặc quản trị</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập với vai trò nghiên cứu hoặc quản trị. Tạo và lưu kịch bản chỉ yêu cầu vùng, thời gian và tham số hợp lệ; khi yêu cầu chạy, người dùng phải được phép truy cập kịch bản và mô hình phù hợp phải được triển khai, nạp sẵn trong máy chủ suy luận đang khả dụng</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không ghi phiên chạy khi tham số nằm ngoài khoảng cho phép hoặc vùng tác động không giao với đơn vị hành chính nào; phiên lỗi được ghi nhận kèm mã lỗi thay vì để treo</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Kịch bản được lưu, phiên chạy hoàn tất với kết quả từng giờ cho từng tỉnh, có thể xem lại và đối chiếu với đường nền</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở chức năng <strong>Mô phỏng</strong> và chọn phạm vi tác động theo các lựa chọn được hỗ trợ.<br>
    2. Hệ thống hiển thị dữ liệu nền, tham số và giới hạn cho phép. Người dùng điều chỉnh tham số, thời điểm và thời lượng theo các lựa chọn được hỗ trợ.<br>
    3. Hệ thống kiểm tra cấu hình và điều kiện chạy. Kịch bản được tạo và lưu trước khi hệ thống tiếp nhận yêu cầu chạy.<br>
    4. Hệ thống tiếp nhận phiên, xử lý trong nền và hiển thị trạng thái chờ hoặc tiến độ.<br>
    5. Khi phiên hoàn tất, người dùng mở kết quả để xem tác động theo thời gian và khu vực và xem kết quả trên bản đồ khi chức năng này khả dụng.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    1.1 Vùng vẽ chưa khép kín hoặc không giao với tỉnh nào: giao diện hướng dẫn chỉnh lại vùng.<br>
    2.1 Tham số hoặc thời gian vượt giới hạn: giao diện đánh dấu trường sai và không cho lưu hoặc chạy.<br>
    3.1 Chưa có mô hình sẵn sàng: hệ thống thông báo chưa thể chạy; kịch bản đã lưu được giữ lại.<br>
    3.2 Khu vực chưa có dữ liệu, chưa xác định được tỉnh hoặc chưa thay đổi tham số: hệ thống không cho bắt đầu.<br>
    4.1 Hàng đợi đầy: hệ thống không tiếp nhận tác vụ, xóa phiên vừa tạo và thông báo thử lại; kịch bản đã lưu vẫn được giữ.<br>
    4.2 Phiên đã tiếp nhận nhưng xử lý thất bại: hệ thống lưu trạng thái cùng lý do và hiển thị lỗi. Khi lỗi mạng tạm thời lúc theo dõi, hệ thống tiếp tục kiểm tra trạng thái ở lần sau.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    1. Người dùng có thể chỉ lưu kịch bản để chạy sau. Từ danh sách đã lưu, người dùng mở lại kịch bản, sửa tham số hoặc chạy thêm một phiên mới để so sánh kết quả.<br>
    2. Người dùng có quyền nghiên cứu hoặc quản trị cũng có thể mở khung trợ lý thời tiết trên hệ thống để yêu cầu đề xuất mô phỏng theo tỉnh. Hệ thống kiểm tra tham số và hiển thị thẻ thông số; chỉ khi người dùng chọn xác nhận mới tạo kịch bản và chạy. Nếu chọn hủy thì không thực thi đề xuất. Luồng này dùng cùng dịch vụ mô phỏng và quyền của người dùng, vẫn yêu cầu mô hình sẵn sàng khi chạy.<br>
    Người dùng có thể hủy khi chỉnh tham số để kết thúc mà không chạy mô phỏng.
  </td></tr>
</table>

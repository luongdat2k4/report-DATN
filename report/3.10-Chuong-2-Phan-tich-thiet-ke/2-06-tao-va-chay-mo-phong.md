### 2.6. Tạo và chạy kịch bản mô phỏng thời tiết

Chức năng mô phỏng cho phép nhà nghiên cứu thay đổi một số tham số khí tượng trong một phạm vi xác định rồi quan sát hệ quả trong khoảng thời gian ngắn, phục vụ kiểm chứng giả thuyết. Kịch bản gồm ba phần: phạm vi tác động chọn theo một tỉnh, theo một vùng khí hậu trong bảy vùng được định nghĩa sẵn hoặc theo vùng tự vẽ trên bản đồ; khoảng thời gian mô phỏng tính từ thời điểm bắt đầu với số giờ từ một đến bảy mươi hai; và bộ sáu tham số điều chỉnh gồm nhiệt độ, độ ẩm, lượng mưa, tốc độ gió, khí áp và độ phủ mây. Cách điều chỉnh được quy định theo từng tham số: nhiệt độ và khí áp dùng độ chênh lệch theo đơn vị đo; độ ẩm và độ phủ mây dùng độ chênh lệch theo điểm phần trăm; lượng mưa và tốc độ gió dùng tỉ lệ thay đổi phần trăm. Hệ thống kiểm tra giới hạn, xác định danh sách tỉnh chịu ảnh hưởng, dựng chuỗi giá trị nền từ dữ liệu dự báo đã lưu rồi chuyển yêu cầu sang máy chủ suy luận AI.

**Bảng 9: Kịch bản use case tạo và chạy kịch bản mô phỏng**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Tạo và chạy kịch bản mô phỏng thời tiết</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Nhà nghiên cứu hoặc quản trị viên</td></tr>
  <tr><td><strong>Kênh giao diện</strong></td><td>Web</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập với vai trò nghiên cứu hoặc quản trị. Tạo và lưu kịch bản chỉ yêu cầu vùng, thời gian và tham số hợp lệ; khi yêu cầu chạy, người dùng phải được phép truy cập kịch bản và mô hình phù hợp phải được triển khai, nạp sẵn trong máy chủ suy luận đang khả dụng</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không ghi phiên chạy khi tham số nằm ngoài khoảng cho phép hoặc vùng tác động không giao với đơn vị hành chính nào; phiên lỗi được ghi nhận kèm mã lỗi thay vì để treo</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Kịch bản được lưu, phiên chạy hoàn tất với kết quả từng giờ cho từng tỉnh, có thể xem lại và đối chiếu với đường nền</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Nhà nghiên cứu mở mục <strong>Mô phỏng</strong> và chọn tạo kịch bản mới.<br>
    2. Hệ thống hiển thị biểu mẫu gồm phạm vi tác động, thời gian, các tham số khí tượng và giới hạn cho phép.<br>
    3. Nhà nghiên cứu chọn một tỉnh, một vùng khí hậu hoặc vẽ vùng tác động trên bản đồ.<br>
    4. Nhà nghiên cứu chọn thời điểm bắt đầu, số giờ mô phỏng rồi điều chỉnh các tham số bằng thanh trượt hoặc ô nhập.<br>
    5. Giao diện hiển thị bản xem trước dữ liệu nền để nhà nghiên cứu đối chiếu trước khi chạy.<br>
    6. Nhà nghiên cứu chọn <strong>Lưu kịch bản</strong>; hệ thống xác nhận và đưa kịch bản vào danh sách đã lưu.<br>
    7. Nhà nghiên cứu chọn <strong>Chạy mô phỏng</strong> trên kịch bản vừa lưu.<br>
    8. Hệ thống hiển thị trạng thái chờ, tiến độ xử lý và thông báo khi phiên hoàn tất.<br>
    9. Nhà nghiên cứu mở màn hình kết quả để xem tác động theo thời gian và khu vực.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Vùng vẽ chưa khép kín hoặc không giao với tỉnh nào: giao diện hướng dẫn chỉnh lại vùng.<br>
    4.1 Tham số hoặc thời gian vượt giới hạn: giao diện đánh dấu trường sai và không cho lưu.<br>
    7.1 Chưa có mô hình sẵn sàng: giao diện thông báo chưa thể chạy và giữ kịch bản đã lưu.<br>
    8.1 Hàng đợi đầy: hệ thống không tiếp nhận tác vụ, xóa phiên vừa tạo và thông báo để người dùng thử lại; kịch bản đã lưu vẫn được giữ.<br>
    8.2 Phiên đã được tiếp nhận nhưng xử lý thất bại: hệ thống lưu trạng thái thất bại cùng lý do, giao diện hiển thị lỗi của phiên.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    Nhà nghiên cứu có thể chỉ lưu kịch bản để chạy sau. Từ danh sách đã lưu, họ mở lại kịch bản, sửa tham số hoặc chạy thêm một phiên mới để so sánh kết quả.<br>
    Người dùng có quyền nghiên cứu hoặc quản trị cũng có thể yêu cầu trợ lý thời tiết đề xuất mô phỏng theo tỉnh (mục 2.13). Hệ thống kiểm tra tham số và hiển thị thẻ thông số; chỉ khi người dùng chọn xác nhận mới tạo kịch bản và chạy. Nếu chọn hủy thì không thực thi đề xuất. Luồng này dùng cùng dịch vụ mô phỏng và quyền của người dùng, vẫn yêu cầu mô hình sẵn sàng khi chạy.
  </td></tr>
</table>

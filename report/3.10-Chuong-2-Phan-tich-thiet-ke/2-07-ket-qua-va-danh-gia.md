### 2.7. Xem kết quả và đánh giá sai số của mô phỏng

Chức năng này cho phép nhà nghiên cứu xem kết quả của một phiên mô phỏng đã hoàn tất và so sánh với số liệu quan trắc thực tế. Kết quả được hiển thị theo ba cách: bản đồ so sánh trước và sau điều chỉnh tại một giờ được chọn, bảng giá trị theo tỉnh tại giờ đó, và biểu đồ chuỗi thời gian của một tỉnh trong toàn bộ khoảng mô phỏng. Song song với kết quả, hệ thống luôn hiển thị đường nền đã dùng để chạy mô hình, nhờ đó người dùng phân biệt được phần thay đổi do tham số điều chỉnh gây ra với phần biến đổi vốn có của dự báo. Khi yêu cầu đánh giá, hệ thống đối chiếu giá trị mô phỏng với số liệu quan trắc đã lưu cho các giờ đã qua và tính các độ đo sai số theo từng chỉ số và từng tỉnh.

Module dùng chung nghiệp vụ và dịch vụ xử lý cho hai nền tảng. Phần mô tả tổng quát nêu các khả năng của hệ thống; bảng đầu trình bày kịch bản trên web, còn kịch bản và phạm vi ứng dụng di động được đặc tả riêng ở cuối mục theo mã nguồn hiện tại.

**Bảng 10: Kịch bản use case xem kết quả và đánh giá sai số (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Xem kết quả và đánh giá sai số của mô phỏng</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Nhà nghiên cứu hoặc quản trị viên</td></tr>
  <tr><td><strong>Kênh giao diện của module</strong></td><td>Web; ứng dụng di động hỗ trợ xem kết quả trên bản đồ, chưa có giao diện đánh giá sai số riêng</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập với vai trò nghiên cứu hoặc quản trị; phiên mô phỏng ở trạng thái hoàn tất; với chức năng đánh giá thì cần có số liệu quan trắc tương ứng với khoảng thời gian của phiên</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Chỉ người tạo phiên hoặc quản trị viên được xem; không hiển thị số liệu của tỉnh không thuộc phiên; không tính đánh giá cho các giờ chưa xảy ra</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Kết quả hiển thị đúng theo giờ và theo tỉnh, kèm đường nền và nguồn của đường nền; nếu yêu cầu đánh giá thì trả về bộ độ đo sai số kèm tỉ lệ phủ dữ liệu</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
    1. Nhà nghiên cứu mở mục <strong>Mô phỏng</strong> và chuyển tới danh sách phiên đã chạy.<br>
    2. Hệ thống hiển thị từng phiên cùng kịch bản, thời điểm chạy, trạng thái và tiến độ.<br>
    3. Nhà nghiên cứu chọn một phiên đã hoàn tất để mở trang kết quả.<br>
    4. Hệ thống hiển thị bản đồ so sánh dữ liệu nền với kết quả mô phỏng và bảng giá trị theo tỉnh.<br>
    5. Nhà nghiên cứu chọn mốc trên thanh thời gian để xem kết quả tại giờ tương ứng.<br>
    6. Nhà nghiên cứu chọn một tỉnh để xem biểu đồ biến đổi trong toàn bộ phiên.<br>
    7. Nhà nghiên cứu thêm ghi chú và chọn <strong>Lưu</strong> nếu cần lưu nhận xét cho phiên.<br>
    8. Nhà nghiên cứu chọn <strong>Đánh giá</strong> để xem các chỉ số sai số và mức độ phủ của dữ liệu quan trắc.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Phiên chưa hoàn tất hoặc đã thất bại: giao diện chỉ hiển thị trạng thái, tiến độ hoặc lý do lỗi.<br>
    5.1 Mốc giờ không có kết quả: giao diện chuyển về mốc khả dụng gần nhất.<br>
    6.1 Tỉnh thiếu dữ liệu nền: bảng và biểu đồ để trống giá trị tương ứng kèm ghi chú.<br>
    8.1 Chưa có số liệu quan trắc phù hợp: giao diện thông báo chưa thể đánh giá và vẫn cho xem kết quả mô phỏng.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    Nhà nghiên cứu mở lại một phiên đã được đánh giá. Hệ thống hiển thị kết quả đánh giá đã lưu để xem ngay mà không yêu cầu tính lại.<br>
    Người dùng có thể yêu cầu trợ lý thời tiết giải thích kết quả của một phiên được phép truy cập (mục 2.13). Hệ thống lấy kết quả phiên và chuỗi giá trị theo tỉnh để diễn giải, không tự tạo số liệu hoặc coi phần diễn giải là một lần tính đánh giá sai số mới.
  </td></tr>
</table>

**Kịch bản trên ứng dụng di động**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Xem kết quả và đánh giá sai số của mô phỏng — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Nhà nghiên cứu hoặc quản trị viên</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã chạy mô phỏng từ bản đồ theo mục 2.6; phiên hoàn tất và có chuỗi kết quả cho tỉnh đang mô phỏng.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>App hiển thị kết quả từng giờ trên bản đồ cùng giá trị mô phỏng và đối chiếu với dữ liệu nền của giờ tương ứng.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Khi phiên đang theo dõi chuyển sang hoàn tất, app tự lấy chuỗi kết quả cho tỉnh mô phỏng.<br>
    2. App chuyển bảng thông tin sang chế độ kết quả và chọn mốc giờ đầu tiên.<br>
    3. Bản đồ tô màu tỉnh theo chỉ số của lớp đang chọn; bảng thông tin hiển thị các giá trị kết quả và so với dữ liệu nền tại giờ đó.<br>
    4. Người dùng kéo thanh thời gian để xem một giờ khác.<br>
    5. Người dùng chọn phát hoặc dừng để tự động duyệt các giờ của kết quả.<br>
    6. Người dùng đổi lớp dữ liệu bản đồ để xem chỉ số khác nếu kết quả mô phỏng có chỉ số đó.<br>
    7. Người dùng chọn Dừng mô phỏng để thoát chế độ kết quả và trở lại bản đồ thời tiết.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên app:</strong><br>
    1. Phiên thất bại: app hiển thị lý do thay vì chuyển sang kết quả.<br>
    2. Không lấy được kết quả hoặc chuỗi kết quả rỗng: app báo chưa có kết quả.<br>
    3. Lớp dữ liệu được chọn không có trong kết quả mô phỏng: app hiển thị ghi chú tương ứng, không tạo số liệu cho lớp đó.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên app:</strong><br>
    1. Người dùng có thể hỏi trợ lý giải thích một phiên mô phỏng được phép truy cập theo mục 2.13; phản hồi hội thoại là luồng riêng với phần hiển thị trên bản đồ.
  </td></tr>
</table>

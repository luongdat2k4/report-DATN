### 2.4. Xem dự báo thời tiết theo vị trí

Chức năng dự báo cho phép xem các chỉ số thời tiết tại một vị trí cụ thể theo ba chế độ: theo giờ trong ngày, theo ngày cho bảy đến mười ngày tiếp theo và đối chiếu với số liệu của ngày hôm trước. Mỗi chế độ trả về bộ chỉ số khác nhau: chế độ theo giờ tập trung vào diễn biến trong hai mươi bốn giờ gồm nhiệt độ, độ ẩm, xác suất mưa, lượng mưa, gió, khí áp, mây, tia cực tím và tầm nhìn; chế độ theo ngày trả về giá trị cao nhất, thấp nhất và tổng hợp của từng ngày; chế độ đối chiếu trả về song song giá trị dự báo đã phát hành và giá trị quan trắc thực tế. Vị trí có thể được xác định bằng cách tìm kiếm theo tên, chọn trực tiếp trên bản đồ hoặc chia sẻ vị trí hiện tại. Với vị trí cấp tỉnh, hệ thống còn có điểm cuối công khai cung cấp chất lượng không khí hiện tại và theo giờ.

Dự báo thông thường sử dụng dữ liệu Open-Meteo; mô hình AI phục vụ nghiệp vụ mô phỏng. Ngoài dự báo và đối chiếu hôm qua, backend cung cấp tra cứu thời tiết đã qua theo vị trí, khoảng ngày và độ chi tiết theo giờ hoặc theo ngày. Đây là dữ liệu lịch sử quan trắc, không phải dự báo tương lai hay bản dự báo cũ đã phát hành. Chức năng tra cứu lịch sử này công khai, khác với tra cứu dữ liệu nghiệp vụ và xuất Excel có phân quyền tại mục 2.8; API dùng chung cho web và ứng dụng di động, còn cách bố trí màn hình tùy từng client.

Module dùng chung nghiệp vụ và dịch vụ xử lý cho hai nền tảng. Phần mô tả tổng quát nêu các khả năng của hệ thống; bảng đầu trình bày kịch bản trên web, còn kịch bản và phạm vi ứng dụng di động được đặc tả riêng ở cuối mục theo mã nguồn hiện tại.

**Bảng 7: Kịch bản use case xem dự báo theo vị trí (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Xem dự báo thời tiết theo vị trí</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng hoặc khách</td></tr>
  <tr><td><strong>Kênh giao diện của module</strong></td><td>Web và ứng dụng di động; app có thẻ so sánh hôm qua/hôm nay</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Vị trí được chọn thuộc danh mục đơn vị hành chính của hệ thống. Xem dự báo cần dữ liệu dự báo tương ứng; tra cứu thời tiết đã qua cần khoảng ngày hợp lệ và dữ liệu quan trắc trong khoảng đó. Cả hai chức năng đều công khai; thiếu dữ liệu được xử lý bằng trạng thái thông báo</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không hiển thị dự báo của vị trí không tồn tại; khi một chỉ số thiếu dữ liệu thì để trống có ghi chú thay vì thay bằng số không</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Dữ liệu dự báo hoặc lịch sử quan trắc của vị trí được hiển thị đúng chế độ và đơn vị đo, kèm thông tin thời gian phù hợp; dữ liệu lịch sử không được thay bằng dự báo tương lai</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
    1. Người dùng mở mục <strong>Dự báo</strong>.<br>
    2. Hệ thống hiển thị vị trí hiện tại hoặc vị trí mặc định cùng thời tiết hiện tại.<br>
    3. Người dùng tìm địa danh, chọn trên bản đồ hoặc dùng vị trí thiết bị để đổi nơi cần xem.<br>
    4. Hệ thống hiển thị dự báo theo giờ dưới dạng biểu đồ và các chỉ số thời tiết, kèm thời điểm phát hành.<br>
    5. Người dùng chuyển sang dự báo theo ngày để xem nhiệt độ cao nhất, thấp nhất và diễn biến từng ngày.<br>
    6. Người dùng chọn một ngày hoặc giờ để xem chi tiết các chỉ số tại thời điểm đó.<br>
    7. Trên web, người dùng có thể mở chế độ đối chiếu ngày hôm trước để so sánh dự báo với quan trắc.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Người dùng không cấp quyền vị trí: giao diện giữ ô tìm kiếm để chọn địa điểm thủ công.<br>
    3.2 Không tìm thấy địa điểm: giao diện thông báo và giữ vị trí đang xem.<br>
    4.1 Vị trí chưa có dữ liệu dự báo: giao diện hiển thị trạng thái chưa có dữ liệu và thời điểm cập nhật gần nhất.<br>
    7.1 Thiếu số liệu quan trắc: phần đối chiếu chỉ hiển thị các giờ có dữ liệu và ghi rõ phần còn thiếu.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    Người dùng đã đăng nhập chọn một địa điểm yêu thích hoặc địa điểm xem gần đây. Hệ thống mở ngay dự báo của địa điểm đó; trên web, người dùng cũng có thể mở phần chất lượng không khí khi vị trí cấp tỉnh có dữ liệu.<br>
    Khi tra cứu thời tiết đã qua, người dùng chọn vị trí, khoảng ngày và độ chi tiết theo giờ hoặc theo ngày. Hệ thống kiểm tra khoảng thời gian rồi trả số liệu lịch sử tương ứng; nếu không có dữ liệu hoặc khoảng ngày không hợp lệ thì thông báo rõ, không thay bằng dự báo tương lai.
  </td></tr>
</table>

**Kịch bản trên ứng dụng di động**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Xem dự báo thời tiết theo vị trí — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập vào app; thiết bị bật dịch vụ vị trí, cấp quyền định vị và có kết nối mạng.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Dự báo tại vị trí thiết bị được hiển thị theo giờ, theo ngày; người dùng mở được các màn hình chi tiết từ dữ liệu đã tải.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Sau đăng nhập hoặc kiểm tra phiên thành công, app mở màn hình Dự báo; người dùng cũng có thể trở về bằng mục Dự báo trên thanh điều hướng dưới.<br>
    2. App lấy tọa độ thiết bị và yêu cầu hệ thống xác định địa điểm tương ứng.<br>
    3. App đồng thời lấy dự báo theo giờ và theo ngày cho địa điểm đó.<br>
    4. App tổng hợp và hiển thị thời tiết hiện tại, danh sách giờ/ngày, các ô chỉ số và biểu đồ diễn biến.<br>
    5. Người dùng chạm phần dự báo theo giờ hoặc theo ngày để mở màn hình chi tiết tương ứng, sử dụng dữ liệu dự báo đã tải.<br>
    6. Sau khi có dự báo, app tải thêm số liệu so sánh hôm qua/hôm nay; nếu có dữ liệu thì hiển thị thẻ so sánh.<br>
    7. Người dùng quay lại để tiếp tục xem màn hình Dự báo.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên app:</strong><br>
    1. Dịch vụ vị trí tắt, từ chối quyền hoặc không lấy được tọa độ: màn hình hiển thị lỗi và nút Thử lại.<br>
    2. Không có dự báo phù hợp: app hiển thị trạng thái chưa có dữ liệu.<br>
    3. Tải dự báo thất bại: app hiển thị lỗi và cho tải lại.<br>
    4. Không lấy được dữ liệu so sánh: app không hiển thị thẻ so sánh, vẫn giữ dự báo đã tải.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên app:</strong><br>
    1. Người dùng chọn Thử lại để lấy lại vị trí và tải lại dự báo sau khi đã khắc phục quyền định vị hoặc kết nối.
  </td></tr>
</table>

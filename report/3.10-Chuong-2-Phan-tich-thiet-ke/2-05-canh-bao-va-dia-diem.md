### 2.5. Xem cảnh báo thời tiết và quản lý địa điểm yêu thích

Chức năng cảnh báo tổng hợp các hiện tượng thời tiết nguy hiểm có khả năng xảy ra trong bốn mươi tám giờ tới cho từng đơn vị hành chính cấp tỉnh. Hệ thống đánh giá theo ngưỡng riêng của từng loại hiện tượng, gồm nắng nóng, rét đậm và rét hại, mưa lớn, gió mạnh, dông sét, sương mù, băng giá, biển động, bão và lũ sông, sau đó gán mức thông tin, cảnh báo hoặc nguy hiểm. Người dùng đã đăng nhập có thể lưu danh sách địa điểm quan tâm và khai báo khung giờ đi làm để hệ thống đánh giá khả năng gặp mưa trong đúng khung giờ đó. Dữ liệu vào gồm mã tỉnh và danh sách khung giờ; dữ liệu ra gồm danh sách cảnh báo, kết luận cho từng khung giờ đi làm và thời tiết hiện tại của các địa điểm đã lưu.

**Bảng 8: Kịch bản use case xem cảnh báo thời tiết và quản lý địa điểm yêu thích**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Xem cảnh báo thời tiết và quản lý địa điểm yêu thích</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng hoặc khách; cần đăng nhập để lưu địa điểm</td></tr>
  <tr><td><strong>Kênh giao diện</strong></td><td>Web</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Tác vụ đánh giá cảnh báo đã hoàn tất ít nhất một lượt; với thao tác lưu địa điểm và khung giờ thì người dùng đã đăng nhập</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không lưu địa điểm hoặc khung giờ không hợp lệ; thao tác lưu không làm mất danh sách hiện có khi yêu cầu bị từ chối</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Danh sách cảnh báo đúng mức và đúng thời gian hiệu lực; danh sách địa điểm yêu thích và khung giờ đi làm được lưu theo tài khoản và dùng cho lần đánh giá sau</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở phần <strong>Cảnh báo</strong> từ bản đồ hoặc trang dự báo trên web.<br>
    2. Hệ thống hiển thị các tỉnh có cảnh báo, mức độ, hiện tượng và thời gian hiệu lực.<br>
    3. Người dùng chọn một tỉnh để xem danh sách cảnh báo chi tiết và khả năng mưa trong khung giờ đi làm.<br>
    4. Người dùng đã đăng nhập chọn <strong>Lưu địa điểm</strong> để thêm tỉnh vào danh sách quan tâm.<br>
    5. Hệ thống cập nhật danh sách địa điểm yêu thích và thời tiết hiện tại của từng địa điểm.<br>
    6. Người dùng mở phần khung giờ đi làm, nhập thời gian và chọn <strong>Lưu</strong>.<br>
    7. Hệ thống xác nhận đã lưu và dùng khung giờ đó khi hiển thị đánh giá cảnh báo tiếp theo.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    2.1 Chưa có cảnh báo: giao diện hiển thị trạng thái không có cảnh báo hiện hành.<br>
    3.1 Tỉnh được chọn không còn trong danh mục: giao diện thông báo và bỏ lựa chọn đó.<br>
    4.1 Người dùng chưa đăng nhập: giao diện mời đăng nhập trước khi lưu địa điểm.<br>
    4.2 Danh sách địa điểm vượt giới hạn hoặc có địa điểm không hợp lệ: giao diện thông báo và giữ danh sách cũ.<br>
    6.1 Khung giờ sai định dạng hoặc vượt giới hạn: giao diện đánh dấu chỗ cần sửa và giữ giá trị đã lưu.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    Người dùng nhập khung giờ chỉ để xem cảnh báo trong lần tra cứu hiện tại. Giao diện cập nhật kết luận cho khung giờ đó mà không thêm vào cài đặt tài khoản.
  </td></tr>
</table>

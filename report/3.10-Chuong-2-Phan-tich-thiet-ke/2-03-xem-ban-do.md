### 2.3. Xem bản đồ thời tiết thời gian thực

Chức năng bản đồ là màn hình trung tâm của hệ thống, cho phép quan sát trạng thái thời tiết trên toàn lãnh thổ theo nhiều lớp dữ liệu và theo từng mốc thời gian. Người dùng chọn một trong mười hai lớp dữ liệu gồm nhiệt độ, mây, gió, lượng mưa, độ ẩm, khí áp, tầm nhìn, tia cực tím, điểm sương, gió giật, dông và cảm nhận nhiệt; mỗi lớp được hiển thị dưới dạng bản đồ nhiệt cho dữ liệu lưới hoặc bản đồ phân vùng theo đơn vị hành chính. Người dùng có thể thay đổi phạm vi giữa toàn quốc, cấp tỉnh và cấp xã, chọn thời điểm trên thanh thời gian theo cấu hình hiện hành, và bật thêm các lớp phủ chuyên biệt cho biển, bão và lũ. Chức năng này không yêu cầu đăng nhập; giao diện áp dụng đơn vị đo và ngôn ngữ theo tùy chọn hiện có của người dùng.

**Bảng 6: Kịch bản use case xem bản đồ thời tiết**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Xem bản đồ thời tiết thời gian thực</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng hoặc khách</td></tr>
  <tr><td><strong>Kênh giao diện</strong></td><td>Web và ứng dụng di động; lớp phủ chuyên biệt theo phạm vi web</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Thiết bị có kết nối mạng và trình duyệt hỗ trợ hiển thị bản đồ; dữ liệu thời tiết đã được tác vụ nền nạp vào cơ sở dữ liệu</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không hiển thị dữ liệu của lớp hoặc thời điểm không hợp lệ; khi dữ liệu quá cũ, giao diện phải chỉ rõ trạng thái thay vì hiển thị như dữ liệu mới</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Bản đồ hiển thị đúng lớp dữ liệu, đúng phạm vi và đúng thời điểm được chọn, kèm chú giải, đơn vị đo và thời điểm phát hành</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở mục <strong>Bản đồ</strong> trên web hoặc màn hình bản đồ của ứng dụng di động.<br>
    2. Hệ thống hiển thị bản đồ Việt Nam, lớp thời tiết mặc định, chú giải và thời điểm dữ liệu.<br>
    3. Người dùng mở danh sách lớp dữ liệu và chọn chỉ số muốn xem, chẳng hạn nhiệt độ, mưa hoặc gió.<br>
    4. Bản đồ đổi màu hoặc ký hiệu theo lớp đã chọn; chú giải và đơn vị đo được cập nhật tương ứng.<br>
    5. Người dùng tìm địa điểm, chọn tỉnh hoặc xã trên bản đồ và phóng to để xem thông tin tại khu vực đó.<br>
    6. Người dùng chọn mốc trên thanh thời gian; bản đồ cập nhật dữ liệu và hiển thị thời điểm đang xem.<br>
    7. Trên web, người dùng có thể bật thêm lớp phủ biển, bão hoặc lũ để theo dõi cùng bản đồ thời tiết.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Lớp dữ liệu chưa có tại mốc đang chọn: giao diện thông báo không có dữ liệu cho lớp đó.<br>
    6.1 Mốc thời gian nằm ngoài khoảng khả dụng: giao diện đưa thanh thời gian về mốc hợp lệ gần nhất.<br>
    6.2 Dữ liệu đã cũ: giao diện hiển thị cảnh báo về thời điểm phát hành.<br>
    7.1 Lớp phủ không tải được: giao diện thông báo lỗi của lớp phủ và vẫn giữ bản đồ chính.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    Người dùng nhập tên địa danh vào ô tìm kiếm hoặc cho phép ứng dụng dùng vị trí hiện tại. Bản đồ chuyển tới khu vực tìm được và mở thông tin thời tiết tại đó.
  </td></tr>
</table>

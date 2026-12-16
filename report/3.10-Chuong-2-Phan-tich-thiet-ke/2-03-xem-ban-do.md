### 2.3. Xem bản đồ thời tiết thời gian thực

Chức năng bản đồ cho phép người dùng xem thời tiết theo lớp dữ liệu, khu vực và thời điểm. Người dùng có thể tìm địa điểm, thay đổi phạm vi hiển thị và theo dõi các lớp phủ biển, bão, lũ.

Kịch bản chung cho chức năng được trình bày trong Bảng 2.4.

**Bảng 2.4: Kịch bản use case xem bản đồ thời tiết thời gian thực**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Xem bản đồ thời tiết thời gian thực</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã hoặc chưa đăng nhập</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Thiết bị có kết nối mạng và dữ liệu bản đồ, thời tiết khả dụng; các thao tác yêu cầu tài khoản cần phiên đăng nhập hợp lệ.</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không hiển thị dữ liệu của lớp hoặc thời điểm không hợp lệ; khi dữ liệu quá cũ, giao diện phải chỉ rõ trạng thái thay vì hiển thị như dữ liệu mới</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Bản đồ hiển thị đúng lớp dữ liệu, đúng phạm vi và đúng thời điểm được chọn, kèm chú giải, đơn vị đo và thời điểm phát hành</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở mục <strong>Bản đồ</strong>.<br>
    2. Giao diện hiển thị bản đồ Việt Nam, lớp thời tiết mặc định, chú giải và thời điểm dữ liệu.<br>
    3. Người dùng chọn lớp dữ liệu như nhiệt độ, mưa hoặc gió.<br>
    4. Bản đồ đổi màu hoặc ký hiệu theo lớp đã chọn; chú giải và đơn vị đo được cập nhật tương ứng.<br>
    5. Người dùng tìm địa điểm hoặc chọn tỉnh, xã và phóng to để xem chi tiết.<br>
    6. Người dùng chọn mốc trên thanh thời gian; bản đồ cập nhật dữ liệu và hiển thị thời điểm đang xem.<br>
    7. Người dùng có thể bật thêm lớp phủ biển, bão hoặc lũ.<br>
    Người dùng có thể mở danh sách cảnh báo và xem thông tin tỉnh hoặc xã từ bản đồ.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Lớp dữ liệu chưa có tại mốc đang chọn: giao diện thông báo không có dữ liệu cho lớp đó.<br>
    6.1 Mốc thời gian nằm ngoài khoảng khả dụng: giao diện đưa thanh thời gian về mốc hợp lệ gần nhất.<br>
    6.2 Dữ liệu đã cũ: giao diện hiển thị cảnh báo về thời điểm phát hành.<br>
    7.1 Lớp phủ không tải được: giao diện thông báo lỗi của lớp phủ và vẫn giữ bản đồ chính.<br>
    Không tải được ranh giới hoặc cảnh báo: hiển thị trạng thái lỗi và thao tác thử lại; khu vực ngoài phạm vi hoặc thiếu số liệu được thông báo rõ.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    1. Người dùng nhập tên địa danh vào ô tìm kiếm hoặc cấp quyền cho hệ thống truy cập vị trí hiện tại qua giao diện. Bản đồ chuyển tới khu vực tìm được và mở thông tin thời tiết tại đó.<br>
    Người dùng có quyền nghiên cứu hoặc quản trị có thể mở mô phỏng và xem kết quả theo khu vực.
  </td></tr>
</table>

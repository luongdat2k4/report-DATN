### 2.3. Xem bản đồ thời tiết thời gian thực

Chức năng bản đồ là màn hình trung tâm của hệ thống, cho phép quan sát trạng thái thời tiết trên toàn lãnh thổ theo nhiều lớp dữ liệu và theo từng mốc thời gian. Người dùng chọn một trong mười hai lớp dữ liệu gồm nhiệt độ, mây, gió, lượng mưa, độ ẩm, khí áp, tầm nhìn, tia cực tím, điểm sương, gió giật, dông và cảm nhận nhiệt; mỗi lớp được hiển thị dưới dạng bản đồ nhiệt cho dữ liệu lưới hoặc bản đồ phân vùng theo đơn vị hành chính. Người dùng có thể thay đổi phạm vi giữa toàn quốc, cấp tỉnh và cấp xã, chọn thời điểm trên thanh thời gian theo cấu hình hiện hành, và bật thêm các lớp phủ chuyên biệt cho biển, bão và lũ. Chức năng này không yêu cầu đăng nhập; giao diện áp dụng đơn vị đo và ngôn ngữ theo tùy chọn hiện có của người dùng.

Module dùng chung nghiệp vụ và dịch vụ xử lý cho hai nền tảng. Phần mô tả tổng quát nêu các khả năng của hệ thống; bảng đầu trình bày kịch bản trên web, còn kịch bản và phạm vi ứng dụng di động được đặc tả riêng ở cuối mục theo mã nguồn hiện tại.

**Bảng 6: Kịch bản use case xem bản đồ thời tiết (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Xem bản đồ thời tiết thời gian thực</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng hoặc khách</td></tr>
  <tr><td><strong>Kênh giao diện của module</strong></td><td>Web và ứng dụng di động; các thao tác và phạm vi hiển thị được tách theo nền tảng</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Thiết bị có kết nối mạng và trình duyệt hỗ trợ hiển thị bản đồ; dữ liệu thời tiết đã được tác vụ nền nạp vào cơ sở dữ liệu</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không hiển thị dữ liệu của lớp hoặc thời điểm không hợp lệ; khi dữ liệu quá cũ, giao diện phải chỉ rõ trạng thái thay vì hiển thị như dữ liệu mới</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Bản đồ hiển thị đúng lớp dữ liệu, đúng phạm vi và đúng thời điểm được chọn, kèm chú giải, đơn vị đo và thời điểm phát hành</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
    1. Người dùng mở mục <strong>Bản đồ</strong> trên web.<br>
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

**Kịch bản trên ứng dụng di động**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Xem bản đồ thời tiết thời gian thực — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã vào app bằng phiên đăng nhập hợp lệ; thiết bị kết nối được dịch vụ bản đồ.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>App hiển thị lớp thời tiết, khu vực được chọn và mốc thời gian tương ứng trên bản đồ cùng bảng thông tin.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Người dùng chọn Bản đồ trên thanh điều hướng dưới.<br>
    2. App tải cấu hình, ranh giới tỉnh, dữ liệu thời tiết và các mốc giờ khả dụng; hiển thị bản đồ và lớp mặc định, đồng thời tải cảnh báo.<br>
    3. Người dùng mở bộ chọn lớp và chọn chỉ số thời tiết; app cập nhật màu bản đồ và chú giải.<br>
    4. Người dùng kéo, phóng to bản đồ rồi chạm tỉnh hoặc xã; app xác định khu vực và mở bảng thông tin ở phía dưới.<br>
    5. Người dùng nhập địa danh, chọn gợi ý tìm kiếm hoặc chọn định vị để chuyển tới khu vực cần xem.<br>
    6. Người dùng kéo thanh thời gian hoặc chọn phát/dừng; app cập nhật màu bản đồ và thông tin khu vực theo mốc đang xem.<br>
    7. Người dùng mở danh sách cảnh báo từ bản đồ để xem các cảnh báo hiện hành theo mục 2.5.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên app:</strong><br>
    1. Không tải được ranh giới bản đồ: app hiển thị trạng thái lỗi hoặc không có dữ liệu cùng nút Thử lại.<br>
    2. Không xác định được vị trí thiết bị hoặc người dùng từ chối quyền: app thông báo; người dùng vẫn có thể tìm kiếm hoặc chọn trên bản đồ.<br>
    3. Khu vực ngoài phạm vi Việt Nam hoặc chưa có số liệu: bảng thông tin nêu trạng thái tương ứng.<br>
    4. Tải cảnh báo thất bại: phần cảnh báo có trạng thái lỗi và thao tác thử lại riêng.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên app:</strong><br>
    1. Từ bảng chi tiết khu vực, người dùng có quyền nghiên cứu hoặc quản trị mở Mô phỏng theo mục 2.6. Kết quả mô phỏng được xem trực tiếp trên bản đồ theo mục 2.7.
  </td></tr>
</table>

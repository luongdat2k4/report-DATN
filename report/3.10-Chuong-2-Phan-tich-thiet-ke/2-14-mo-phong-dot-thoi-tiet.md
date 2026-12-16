### 2.14. Mô phỏng trên đợt thời tiết có thật

Chức năng cho phép nhà nghiên cứu khảo sát ảnh hưởng của độ mạnh khối không khí lạnh trong các đợt đã xảy ra. Kết quả là mô phỏng giả định để so sánh, không phải dự báo.

Kịch bản chung cho chức năng được trình bày trong Bảng 2.15.

**Bảng 2.15: Kịch bản use case mô phỏng trên đợt thời tiết có thật**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Mô phỏng trên đợt thời tiết có thật</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng có vai trò nghiên cứu (RESEARCHER) hoặc quản trị (ADMIN)</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập và có quyền phù hợp; mô hình ở trạng thái DEPLOYED; dữ liệu đợt thời tiết có trên máy chủ AI.</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Yêu cầu không hợp lệ hoặc không đủ điều kiện được thông báo; phiên thất bại được ghi nhận trạng thái lỗi và không hiển thị như một phiên hoàn thành.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Phiên mô phỏng được tạo, chạy nền và lưu kết quả để người dùng theo dõi, xem lại và so sánh với dữ liệu thực tế.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở trang <strong>Mô phỏng</strong> và chọn thẻ mô phỏng trên đợt thời tiết có thật.<br>
    2. Hệ thống hiển thị danh sách các đợt thời tiết có thể mô phỏng.<br>
    3. Người dùng chọn một trong ba đợt không khí lạnh tháng 11/2026.<br>
    4. Người dùng chọn độ mạnh khối khí phía Bắc: không có, yếu hơn 50%, như thật hoặc mạnh hơn 50%, rồi bắt đầu mô phỏng.<br>
    5. Hệ thống kiểm tra điều kiện, tạo phiên ở trạng thái chờ và thực hiện mô phỏng trong nền.<br>
    6. Người dùng theo dõi trạng thái phiên; khi hoàn tất, hệ thống hiển thị bản đồ kết quả và phần so sánh với dữ liệu thực tế.<br>
    7. Người dùng xem số tỉnh rét hại theo từng ngày của đợt được chọn.<br>
    Người dùng chọn một đợt trong danh sách và mức độ mạnh của khối khí; hệ thống trả phiên ở trạng thái chờ trước khi xử lý nền.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    1.1 Phiên đăng nhập không hợp lệ hoặc tài khoản không có quyền: hệ thống từ chối truy cập và thông báo phù hợp.<br>
    2.1 Không tải được danh sách đợt thời tiết: hệ thống thông báo lỗi để người dùng thử lại.<br>
    5.1 Chưa có mô hình ở trạng thái DEPLOYED: hệ thống trả mã 409 và thông báo chưa thể chạy mô phỏng.<br>
    5.2 Dữ liệu của đợt chưa có trên máy chủ AI: hệ thống thông báo không thể thực hiện mô phỏng.<br>
    6.1 Phiên chạy thất bại: hệ thống hiển thị trạng thái thất bại cùng lý do lỗi.
  </td></tr>
</table>

Giao diện gọi `GET /api/v1/simulation/events` để lấy danh sách; `POST /api/v1/simulation/events/{eventId}/runs` trả 202 và phiên QUEUED; `GET /api/v1/simulation/sessions/{id}/severe-cold` cung cấp số tỉnh rét hại. Ngưỡng rét hại được tính khi nhiệt độ trung bình ngày dưới 13 °C theo Quyết định 18/2021/QĐ-TTg.

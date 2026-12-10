## 1. Giới thiệu

### 1.1. Định nghĩa và tính chất cơ bản

**Bản sao số** (Digital Twin) thể hiện sự liên kết giữa đối tượng thực, mô hình số đại diện và dữ liệu trao đổi giữa hai phía [1]. Đối với bài toán thời tiết, trạng thái khí quyển được biểu diễn bằng các chỉ số như nhiệt độ, độ ẩm, lượng mưa, gió, khí áp và độ phủ mây, gắn với vị trí và thời điểm cụ thể. Dữ liệu khí tượng kết hợp với mô hình tính toán tạo cơ sở cho việc theo dõi diễn biến, dự báo và thử nghiệm tình huống giả định. Sáng kiến Destination Earth là một hướng nghiên cứu liên quan đến việc xây dựng bản sao số của Trái Đất [2].

Trong phạm vi đồ án, ứng dụng tiếp cận bản sao số thời tiết thông qua việc tích hợp dữ liệu khí tượng, bản đồ tương tác và mô hình AI cho khu vực Việt Nam. Hệ thống tập trung vào biểu diễn trạng thái thời tiết và khảo sát kịch bản trong giới hạn dữ liệu, mô hình được triển khai. Mức độ cập nhật và độ chi tiết của kết quả phụ thuộc vào nguồn dữ liệu; kết quả mô phỏng cần được đánh giá trước khi sử dụng để nhận định về diễn biến thực tế.

Các nhóm chức năng gồm bản đồ và cảnh báo thời tiết, dự báo theo vị trí, thiết lập và lưu kịch bản mô phỏng, cùng quản lý dữ liệu và tài khoản. Ứng dụng web và app di động truy cập các dịch vụ phía máy chủ dùng chung, với phạm vi chức năng phù hợp từng nền tảng.

Dữ liệu trong hệ thống cần được phân biệt theo nguồn, địa điểm và thời điểm, đồng thời xác định rõ đâu là quan trắc, dự báo hoặc kết quả mô phỏng. Bản đồ thể hiện sự khác nhau giữa các khu vực; chuỗi số liệu theo giờ, ngày thể hiện diễn biến theo thời gian. Đối với mô phỏng, việc lưu tham số đầu vào và kết quả giúp kiểm tra, so sánh các lần chạy và đối chiếu với quan trắc khi có dữ liệu phù hợp.

### 1.2. Ứng dụng và phát triển

Đối với người dùng phổ thông, hệ thống hỗ trợ tra cứu thời tiết tại địa điểm quan tâm, theo dõi dự báo và nhận biết cảnh báo để sắp xếp hoạt động hằng ngày. Đối với nhà nghiên cứu, hệ thống cung cấp môi trường khảo sát dữ liệu, điều chỉnh tham số kịch bản và xem lại kết quả theo khu vực, thời gian. Việc quản lý dữ liệu và lịch sử mô phỏng trong cùng hệ thống giúp quá trình đối chiếu thuận tiện hơn.

Khả năng phát triển của ứng dụng gắn với việc nâng cao chất lượng dữ liệu, đánh giá sai số và cải thiện cách trình bày kết quả. Các hướng mở rộng như tương tác bằng ngôn ngữ tự nhiên, mô phỏng ba chiều và xử lý ảnh vệ tinh được trình bày ở phần hướng phát triển của báo cáo.

## 1. Phát biểu bài toán

Thời tiết ảnh hưởng trực tiếp đến sinh hoạt, đi lại và sản xuất. Sự khác biệt về địa hình, khí hậu giữa các vùng ở Việt Nam tạo ra nhu cầu theo dõi thông tin theo vị trí và thời gian cụ thể. Dữ liệu dự báo, chất lượng không khí và cảnh báo thiên tai được cung cấp từ nhiều nguồn; người dùng cần một cách tra cứu tổng hợp để nhận biết diễn biến tại khu vực quan tâm.

Đối với người dùng phổ thông, thông tin cần gắn với địa điểm và khoảng thời gian dự kiến hoạt động, thay vì chỉ phản ánh điều kiện chung của cả vùng hoặc cả ngày. Đối với nhà nghiên cứu, việc xem dự báo có sẵn cần được bổ sung bằng khả năng thiết lập kịch bản, điều chỉnh điều kiện đầu vào và so sánh kết quả giữa các lần thử.

Quá trình đối chiếu đòi hỏi phân biệt thời điểm ghi nhận dữ liệu, thời điểm tạo dự báo và thời điểm hiện tượng xảy ra. Mỗi lần mô phỏng cũng cần lưu tham số và phiên bản mô hình để có thể kiểm tra, tái lập kết quả. Việc đánh giá chỉ có ý nghĩa khi sử dụng dữ liệu phù hợp với lần dự báo hoặc mô phỏng đang xét.

Từ đó, bài toán đặt ra là xây dựng hệ thống gồm ứng dụng web và app di động cho phép theo dõi thời tiết Việt Nam trên bản đồ và theo vị trí, đồng thời hỗ trợ nhà nghiên cứu thiết lập, lưu và đánh giá kịch bản giả định trên bản web. Hai ứng dụng sử dụng chung các dịch vụ phía máy chủ, với phạm vi chức năng phù hợp từng nền tảng. Dữ liệu và kết quả cần gắn với nguồn, địa điểm, thời gian; khả năng đối chiếu với quan trắc phụ thuộc vào dữ liệu thực tế thu thập được.

Đề tài **“Xây dựng ứng dụng web và app di động Digital Twin sử dụng AI đa mô thức để dự báo và mô phỏng thời tiết theo thời gian thực”** lựa chọn hướng tiếp cận bản sao số để kết nối dữ liệu thời tiết với biểu diễn trực quan và mô hình tính toán. Mục tiêu và giới hạn triển khai được xác định ở các mục tiếp theo.

## 2. Hướng phát triển trong tương lai

### 2.1. Nâng độ tin cậy của dữ liệu khí tượng

- Bổ sung nhiều nguồn dữ liệu dự phòng và cơ chế đánh giá chất lượng từng nguồn để giảm phụ thuộc một dịch vụ công khai.
- Gắn thời điểm cập nhật, mức độ đầy đủ và nguồn gốc vào từng kết quả; phát hiện trường hợp dữ liệu quan trắc thiếu giờ trước khi đối chiếu.

### 2.2. Nâng chất lượng bản đồ và cảnh báo địa phương

- Chuyển các phép nội suy nặng sang xử lý nền hoặc máy chủ, lưu lớp bản đồ đã tạo để cải thiện thời gian vẽ trên thiết bị cấu hình thấp.
- Hiệu chỉnh ngưỡng cảnh báo theo địa phương và tăng độ chi tiết của dữ liệu khung giờ đi làm khi có nguồn quan trắc cấp xã đáng tin cậy.

### 2.3. Hoàn thiện kiểm định mô phỏng và vận hành mô hình

- Tách các độ đo sai số theo tầm dự báo và khu vực, chỉ đánh giá khi đã có đủ quan trắc cho từng mốc thời gian.
- Thêm kiểm tra tình trạng nạp mô hình trước và sau khi triển khai phiên bản, có cơ chế khôi phục phiên bản hoạt động gần nhất khi nạp thất bại.

### 2.4. Tăng an toàn cho tài khoản và dữ liệu quản trị

- Xây dựng xác thực thư điện tử, đặt lại mật khẩu có thời hạn và giới hạn tần suất yêu cầu xác thực.
- Mở rộng nhật ký để lưu biến động có cấu trúc, cho phép xuất và lưu trữ theo chính sách truy cập của quản trị viên.

### 2.5. Mở rộng khả năng khai thác dữ liệu và kênh tương tác

- Chuyển tệp xuất sang kho lưu trữ có thời hạn cấu hình được và mở rộng hàng đợi xuất để xử lý nhiều yêu cầu cùng lúc.
- Khi dữ liệu và mô hình đã ổn định, nghiên cứu trợ lý hội thoại để chuyển yêu cầu ngôn ngữ tự nhiên thành tham số kịch bản có bước xác nhận của nhà nghiên cứu; khảo sát kết nối trạm IoT và kênh cập nhật thời gian thực cho những luồng cần độ trễ thấp.

### 2.6. Kiểm chứng trước khi triển khai rộng

- Xây dựng bộ đánh giá trên nhiều mùa và khu vực, kiểm thử tải đồng thời cho các dịch vụ bản đồ, dự báo và mô phỏng.
- Hoàn thiện quy trình triển khai, theo dõi lỗi, sao lưu và khôi phục trước khi phục vụ người dùng ngoài môi trường thử nghiệm.

## 2. Hướng phát triển trong tương lai

### 2.1. Nâng độ tin cậy của dữ liệu khí tượng

- Bổ sung nhiều nguồn dữ liệu dự phòng và cơ chế đánh giá chất lượng từng nguồn để giảm phụ thuộc một dịch vụ công khai.
- Gắn thời điểm cập nhật, mức độ đầy đủ và nguồn gốc vào từng kết quả; phát hiện trường hợp dữ liệu quan trắc thiếu giờ trước khi đối chiếu.

### 2.2. Nâng chất lượng bản đồ và cảnh báo địa phương

- Chuyển các phép nội suy nặng sang xử lý nền hoặc máy chủ, lưu lớp bản đồ đã tạo để cải thiện thời gian vẽ trên thiết bị cấu hình thấp.
- Hiệu chỉnh ngưỡng cảnh báo theo địa phương và tăng độ chi tiết của dữ liệu khung giờ đi làm khi có nguồn quan trắc cấp xã đáng tin cậy.

### 2.3. Hoàn thiện kiểm định mô phỏng và vận hành mô hình

- Tách các độ đo sai số theo tầm dự báo và khu vực, chỉ đánh giá khi đã có đủ quan trắc cho từng mốc thời gian.
- Mở rộng kiểm tra tình trạng nạp mô hình hiện có thành quy trình triển khai có xác nhận khả năng suy luận, kèm cơ chế khôi phục phiên bản hoạt động gần nhất khi nạp thất bại.
- Thực nghiệm các kiến trúc mô hình trên cùng tập dữ liệu và điều kiện đánh giá, ghi nhận sai số, thời gian suy luận và tài nguyên sử dụng trước khi lựa chọn phiên bản phục vụ.

### 2.4. Tăng an toàn cho tài khoản và dữ liệu quản trị

- Xây dựng xác thực thư điện tử, đặt lại mật khẩu có thời hạn và giới hạn tần suất yêu cầu xác thực.
- Chuyển việc lưu token trên thiết bị di động sang kho lưu trữ bí mật phù hợp với hệ điều hành và kiểm thử luồng hết hạn, đăng xuất, đổi tài khoản.
- Mở rộng nhật ký để lưu biến động có cấu trúc, cho phép xuất và lưu trữ theo chính sách truy cập của quản trị viên.

### 2.5. Hoàn thiện trải nghiệm trên web và di động

- Bổ sung trình tạo kịch bản, theo dõi phiên và phân tích kết quả mô phỏng trên app; hoàn thiện quản lý địa điểm yêu thích và các thao tác quản trị phù hợp với vai trò người dùng.
- Đồng bộ đơn vị và ngôn ngữ theo tài khoản giữa web/app, đồng thời quy định cách xử lý tùy chọn khi mất mạng hoặc đăng nhập trên nhiều thiết bị.
- Hoàn thiện đăng ký token thiết bị, quyền nhận thông báo và xử lý thông báo FCM trên app; kiểm thử khi ứng dụng đang mở, chạy nền và khi token thiết bị thay đổi.

### 2.6. Nâng độ đúng của trợ lý và mở rộng khai thác dữ liệu

- Chuyển tệp xuất sang kho lưu trữ có thời hạn cấu hình được và mở rộng hàng đợi xuất để xử lý nhiều yêu cầu cùng lúc.
- Mở rộng bộ câu hỏi đánh giá trợ lý theo địa danh, thời gian và cách diễn đạt; kiểm tra liên kết giữa số liệu với chỉ số, đơn vị và ngữ cảnh, đồng thời hoàn thiện phản hồi tiếng Việt/tiếng Anh.
- Kiểm thử đầu cuối hành động mô phỏng qua trợ lý với mô hình thực tế; bổ sung cơ chế tiếp nhận xác nhận an toàn khi nhiều yêu cầu đồng thời và cách theo dõi phiên sau khi hết thời gian chờ phản hồi.
- Khảo sát kết nối trạm IoT và kênh cập nhật thời gian thực khi có nguồn dữ liệu, thiết bị và yêu cầu độ trễ phù hợp.

### 2.7. Kiểm chứng trước khi triển khai rộng

- Xây dựng bộ đánh giá trên nhiều mùa và khu vực, kiểm thử tải đồng thời cho các dịch vụ bản đồ, dự báo và mô phỏng.
- Bổ sung kiểm thử đầu cuối trên web và thiết bị Android, đối chiếu hồ sơ, thông báo và tùy chọn khi sử dụng cùng tài khoản. Mỗi kết quả cần ghi rõ phiên bản, môi trường, dữ liệu và thời điểm chạy.
- Hoàn thiện quy trình triển khai, theo dõi lỗi, sao lưu và khôi phục trước khi phục vụ người dùng ngoài môi trường thử nghiệm.

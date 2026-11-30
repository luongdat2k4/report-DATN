### 2.4. Hazelcast

#### 2.4.1. Giới thiệu

Hazelcast là nền tảng quản lý dữ liệu trong bộ nhớ, cho phép nhiều tiến trình ứng dụng truy cập dữ liệu được chia sẻ [10]. Khi những kết quả giống nhau được yêu cầu nhiều lần, dữ liệu có thể được lấy từ bộ nhớ đệm thay vì phải truy vấn lại cơ sở dữ liệu hoặc xử lý lại từ đầu. Khả năng này hữu ích đối với hệ thống cần phản hồi nhanh cho nhiều yêu cầu đọc dữ liệu.

Trong đồ án, Hazelcast được sử dụng làm bộ nhớ đệm cho một số dữ liệu thời tiết thường được tra cứu. Thành phần này hỗ trợ tăng tốc độ truy cập đối với những thông tin được sử dụng lặp lại. MongoDB tiếp tục đảm nhiệm việc lưu trữ dữ liệu gốc và lịch sử cần quản lý lâu dài, còn dữ liệu trong Hazelcast được cập nhật hoặc loại bỏ khi không còn phù hợp.

#### 2.4.2. Đặc điểm của Hazelcast

Hazelcast có những đặc điểm phù hợp với vai trò bộ nhớ đệm trong hệ thống nhiều dịch vụ:

- **Lưu trữ trong bộ nhớ:** dữ liệu được truy cập trực tiếp từ bộ nhớ, giúp giảm thời gian phản hồi đối với những yêu cầu có thể dùng lại kết quả đã có.
- **Chia sẻ dữ liệu giữa các tiến trình:** các dịch vụ có thể truy cập dữ liệu dùng chung thay vì mỗi dịch vụ tự lưu một bản sao riêng.
- **Giảm số lần truy vấn lặp:** những thông tin được xem thường xuyên có thể được phục vụ từ bộ nhớ đệm, qua đó giảm tải cho cơ sở dữ liệu và nguồn dữ liệu bên ngoài.
- **Quản lý thời hạn dữ liệu:** bản ghi trong bộ nhớ đệm có thể được đặt thời gian tồn tại hoặc thay thế khi dữ liệu mới được cập nhật, phù hợp với thông tin thời tiết có tính thời điểm.
- **Phù hợp với kiến trúc nhiều dịch vụ:** dữ liệu được chia sẻ giúp các dịch vụ phối hợp khi cùng cần sử dụng một kết quả đã chuẩn bị.

#### 2.4.3. Lý do lựa chọn Hazelcast

- Các trang bản đồ và dự báo có thể tạo ra nhiều yêu cầu đọc cùng một dữ liệu trong thời gian ngắn. Hazelcast giúp sử dụng lại kết quả đã có, từ đó cải thiện tốc độ phản hồi cho người dùng.
- Dữ liệu khí tượng có thể được lấy từ cơ sở dữ liệu hoặc nguồn bên ngoài. Bộ nhớ đệm giúp hạn chế những lần truy xuất giống nhau, giảm khối lượng xử lý không cần thiết ở các thành phần này.
- Hệ thống được tổ chức thành nhiều dịch vụ nên một số kết quả có thể cần được dùng chung. Hazelcast cung cấp cơ chế chia sẻ dữ liệu trong bộ nhớ, giúp các dịch vụ truy cập thông tin nhất quán hơn.
- Thông tin thời tiết cần gắn với thời điểm cập nhật rõ ràng. Khả năng đặt thời hạn cho dữ liệu đệm hỗ trợ loại bỏ kết quả cũ và hạn chế việc hiển thị thông tin đã hết giá trị sử dụng.
- Hazelcast phù hợp với vai trò tăng tốc truy cập, trong khi MongoDB lưu giữ dữ liệu cần tra cứu lâu dài. Sự kết hợp này đáp ứng cả nhu cầu phản hồi nhanh và nhu cầu đối chiếu dữ liệu về sau.

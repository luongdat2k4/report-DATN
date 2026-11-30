## 4. Phạm vi đồ án

Đồ án được thực hiện trên hai phương diện: nghiên cứu các cơ sở lý thuyết, công nghệ cần thiết và xây dựng hệ thống ứng dụng thời tiết cho người dùng. Hệ thống gồm ứng dụng web, ứng dụng di động và các dịch vụ phía máy chủ dùng chung.

### 4.1. Phạm vi nghiên cứu lý thuyết

Đồ án tập trung tìm hiểu và áp dụng những nội dung liên quan trực tiếp đến việc dự báo, mô phỏng và trình bày dữ liệu thời tiết:

- **Bản sao số và dữ liệu khí tượng:** nghiên cứu cách biểu diễn trạng thái thời tiết từ dữ liệu quan trắc, dự báo và dữ liệu không gian; cách liên kết dữ liệu với vị trí và thời điểm để phục vụ tra cứu, so sánh.
- **Mô hình dự báo và đánh giá kết quả:** tìm hiểu phương pháp học sâu cho dữ liệu khí tượng trên lưới, cách tạo kịch bản với điều kiện đầu vào thay đổi và các độ đo dùng để đối chiếu kết quả mô phỏng với quan trắc.
- **Kiến trúc hệ thống:** nghiên cứu cách tổ chức ứng dụng web, ứng dụng di động và các dịch vụ phía máy chủ; phân chia trách nhiệm giữa giao diện, xử lý nghiệp vụ, lưu trữ dữ liệu và máy chủ suy luận AI.
- **Trực quan hóa và thiết kế giao diện:** tìm hiểu cách thể hiện các lớp thời tiết trên bản đồ, trình bày dự báo theo thời gian và tổ chức thao tác phù hợp với màn hình web cũng như thiết bị di động.

### 4.2. Phạm vi ứng dụng thực tế

Trong phạm vi ứng dụng thực tế, đồ án xây dựng hệ thống giúp người dùng theo dõi thời tiết Việt Nam và giúp nhà nghiên cứu thử nghiệm các kịch bản thời tiết. **Bản web** được phát triển bằng React, phục vụ cả tra cứu phổ thông lẫn các thao tác nghiên cứu, quản trị. **Bản di động** được phát triển bằng Flutter, tập trung vào các thao tác theo dõi và quản lý tài khoản trên điện thoại. Hai ứng dụng sử dụng các API của hệ thống phía máy chủ xây dựng bằng Java Spring Boot; phân hệ mô phỏng và suy luận AI được tổ chức riêng bằng Python.

Các chức năng chính trong phạm vi đồ án gồm:

- **Theo dõi thời tiết trên bản đồ:** bản web hiển thị nhiều lớp dữ liệu và lớp phủ trên bản đồ Việt Nam, cho phép chọn thời điểm và khu vực theo đơn vị hành chính. Bản di động có màn hình bản đồ để xem các lớp thời tiết cơ bản, tìm kiếm địa điểm và xem thông tin tại tỉnh, xã được chọn.
- **Xem dự báo theo vị trí:** người dùng tra cứu thời tiết hiện tại, dự báo theo giờ và theo ngày tại địa điểm quan tâm. Bản di động tập trung trình bày dự báo và các chỉ số chính dưới dạng phù hợp với màn hình điện thoại; bản web có thêm các chế độ đối chiếu và tra cứu chi tiết.
- **Cảnh báo và địa điểm cá nhân:** bản web hiển thị cảnh báo theo khu vực, quản lý địa điểm yêu thích và hỗ trợ xem khả năng mưa trong khung giờ đi làm.
- **Mô phỏng kịch bản:** trên bản web, nhà nghiên cứu chọn vùng, điều chỉnh các chỉ số khí tượng, chạy mô phỏng bằng mô hình đã triển khai, xem lại kết quả và đánh giá sai số khi có dữ liệu quan trắc.
- **Quản lý dữ liệu và hệ thống:** bản web hỗ trợ tra cứu, xuất dữ liệu, quản lý nguồn dữ liệu, phiên bản mô hình AI, người dùng và nhật ký thao tác. Bản di động có các màn hình đăng ký, đăng nhập, xem và chỉnh sửa thông tin tài khoản, đổi mật khẩu, xem lịch sử hoạt động.

### 4.3. Giới hạn phạm vi

Ứng dụng di động hiện tập trung vào tài khoản, dự báo và bản đồ; các màn hình mô phỏng, quản lý nguồn dữ liệu và quản trị người dùng thuộc phạm vi bản web. Đồ án chưa triển khai trợ lý hội thoại để nhập giả thuyết bằng ngôn ngữ tự nhiên, thu nhận trực tiếp từ trạm IoT qua MQTT, mô phỏng thời tiết ba chiều hoặc triển khai hệ thống ở môi trường vận hành chính thức. Kết quả mô phỏng phụ thuộc vào dữ liệu và phiên bản mô hình được nạp trên máy chủ, nên không thay thế cho bản tin dự báo, cảnh báo khí tượng chính thức.


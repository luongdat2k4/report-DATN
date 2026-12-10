## 4. Phạm vi đồ án

Đồ án gồm nghiên cứu cơ sở lý thuyết, xây dựng mô hình và phát triển ứng dụng thời tiết cho khu vực Việt Nam. Hệ thống gồm ứng dụng web, app di động và các dịch vụ phía máy chủ dùng chung.

### 4.1. Phạm vi nghiên cứu lý thuyết

- **Bản sao số và dữ liệu khí tượng:** biểu diễn trạng thái thời tiết, liên kết quan trắc, dự báo và dữ liệu không gian theo vị trí, thời điểm.
- **Mô hình và đánh giá:** học sâu trên dữ liệu khí tượng dạng lưới, thiết lập kịch bản đầu vào và lựa chọn độ đo để đối chiếu kết quả với quan trắc.
- **Kiến trúc và trực quan hóa:** phân chia trách nhiệm giữa giao diện, dịch vụ nghiệp vụ, lưu trữ và suy luận AI; trình bày dữ liệu bằng bản đồ, bảng, biểu đồ trên web và thiết bị di động.

### 4.2. Phạm vi ứng dụng thực tế

**Bản web** phục vụ tra cứu bản đồ, dự báo, cảnh báo và địa điểm cá nhân, đồng thời cung cấp các nghiệp vụ nghiên cứu, quản trị. Nhà nghiên cứu có thể thiết lập kịch bản theo vùng, điều chỉnh tham số, chạy mô hình được triển khai và xem lại kết quả. Các chức năng quản lý gồm tra cứu, xuất dữ liệu, theo dõi nguồn, phiên bản mô hình, người dùng và nhật ký thao tác.

**App di động** tập trung vào tài khoản, dự báo và bản đồ: tra cứu thời tiết hiện tại, xem dự báo theo giờ, ngày, chọn lớp dữ liệu và địa điểm; quản lý hồ sơ, mật khẩu và lịch sử hoạt động. Phạm vi này không yêu cầu cung cấp đầy đủ các nghiệp vụ của bản web trên điện thoại.

Ứng dụng web sử dụng React, app di động sử dụng Flutter và cùng truy cập các API phía máy chủ Java Spring Boot. Phần suy luận AI sử dụng Python, được tổ chức riêng để tích hợp mô hình với dịch vụ mô phỏng. Chi tiết công nghệ và kết quả triển khai được trình bày ở các chương sau.

### 4.3. Giới hạn phạm vi

Các nghiệp vụ chạy mô phỏng, quản lý nguồn dữ liệu và quản trị người dùng thuộc phạm vi bản web. Đồ án chưa triển khai trợ lý hội thoại để nhập giả thuyết bằng ngôn ngữ tự nhiên, thu nhận trực tiếp từ trạm IoT qua MQTT, mô phỏng thời tiết ba chiều hoặc vận hành hệ thống chính thức.

Mức độ cập nhật và độ chi tiết của thông tin phụ thuộc vào nguồn dữ liệu. Kết quả mô phỏng phụ thuộc vào dữ liệu đầu vào và phiên bản mô hình được nạp; việc đánh giá cần có quan trắc phù hợp. Kết quả của đồ án không thay thế bản tin dự báo, cảnh báo khí tượng chính thức.

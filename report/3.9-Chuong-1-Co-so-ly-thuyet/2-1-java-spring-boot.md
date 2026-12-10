## 2. Các công nghệ và công cụ sử dụng

### 2.1. Java và Spring Boot

#### 2.1.1. Giới thiệu

Java là ngôn ngữ lập trình hướng đối tượng chạy trên máy ảo Java (JVM), có hệ sinh thái thư viện phục vụ phát triển ứng dụng phía máy chủ. Spring Boot được xây dựng trên nền tảng Spring, hỗ trợ cấu hình tự động và triển khai ứng dụng Java độc lập [6]. Trong đồ án, Java 17 và Spring Boot 3.2.4 được dùng để xây dựng các dịch vụ nghiệp vụ cung cấp API cho ứng dụng web và di động.

#### 2.1.2. Đặc điểm của Java và Spring Boot

- **Tổ chức mã nguồn theo lớp:** kết hợp lập trình hướng đối tượng với các lớp điều khiển, nghiệp vụ và truy cập dữ liệu, giúp phân định trách nhiệm khi xử lý yêu cầu.
- **Cấu hình và triển khai:** cấu hình tự động cùng máy chủ nhúng giúp giảm thao tác thiết lập, thuận tiện khởi chạy và kiểm tra từng dịch vụ.
- **Xây dựng và kết nối dịch vụ:** hỗ trợ xử lý yêu cầu HTTP, kiểm tra dữ liệu và truy cập cơ sở dữ liệu; các thành phần Spring Cloud bổ sung khả năng định tuyến, khám phá dịch vụ và quản lý cấu hình [7].

#### 2.1.3. Lý do lựa chọn Java và Spring Boot

Hệ thống gồm nhiều nhóm nghiệp vụ như tài khoản, bản đồ, dự báo và mô phỏng. Java và Spring Boot phù hợp với việc tổ chức các nhóm này thành những dịch vụ có trách nhiệm rõ ràng, dùng chung quy tắc xử lý cho cả hai giao diện. Hệ sinh thái thư viện hỗ trợ các yêu cầu về lưu trữ, xác thực và kiểm tra đầu vào, còn khả năng triển khai riêng giúp từng dịch vụ được phát triển, bảo trì theo tiến độ của đồ án.

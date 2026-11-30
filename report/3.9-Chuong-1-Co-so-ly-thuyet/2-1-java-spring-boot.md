## 2. Các công nghệ và công cụ sử dụng

### 2.1. Java và Spring Boot

#### 2.1.1. Giới thiệu

Java là ngôn ngữ lập trình hướng đối tượng được sử dụng rộng rãi trong phát triển ứng dụng phía máy chủ. Nhờ cơ chế chạy trên máy ảo Java (JVM), hệ sinh thái thư viện phong phú và khả năng tổ chức mã nguồn theo các lớp, Java phù hợp với những hệ thống cần xử lý nhiều nghiệp vụ và duy trì hoạt động ổn định. Spring Boot là framework được xây dựng trên nền tảng Spring, giúp đơn giản hóa việc cấu hình và triển khai các ứng dụng Java độc lập [6].

Trong đồ án, Java 17 và Spring Boot 3.2.4 được sử dụng để xây dựng các dịch vụ quản lý tài khoản, bản đồ, dự báo, mô phỏng và dữ liệu. Các dịch vụ cung cấp API để ứng dụng web và ứng dụng di động truy cập cùng một hệ thống nghiệp vụ. Bên cạnh đó, một số thành phần của Spring Cloud hỗ trợ việc tổ chức và kết nối các dịch vụ trong kiến trúc nhiều dịch vụ [7].

#### 2.1.2. Đặc điểm của Java và Spring Boot

Java và Spring Boot cung cấp những đặc điểm phù hợp với quá trình phát triển hệ thống phía máy chủ:

- **Lập trình hướng đối tượng:** Java cho phép mô hình hóa dữ liệu và nghiệp vụ bằng các lớp, giúp mã nguồn có cấu trúc rõ ràng và thuận tiện cho việc mở rộng.
- **Cấu hình tự động:** Spring Boot thiết lập nhiều thành phần thông dụng dựa trên các thư viện đã khai báo, giảm lượng cấu hình thủ công khi khởi tạo dịch vụ.
- **Xây dựng API:** Spring Boot hỗ trợ tiếp nhận yêu cầu HTTP, xử lý dữ liệu và trả kết quả có cấu trúc để các ứng dụng phía người dùng sử dụng.
- **Phân tách các lớp xử lý:** mã nguồn có thể được tổ chức thành lớp điều khiển, lớp nghiệp vụ và lớp truy cập dữ liệu. Cách tổ chức này giúp mỗi thành phần có trách nhiệm cụ thể.
- **Hỗ trợ hệ thống nhiều dịch vụ:** Spring Cloud cung cấp các công cụ phục vụ định tuyến yêu cầu, khám phá dịch vụ và quản lý cấu hình khi hệ thống được chia thành nhiều dịch vụ [7].

#### 2.1.3. Lý do lựa chọn Java và Spring Boot

- Hệ thống của đồ án gồm nhiều nhóm chức năng như quản lý tài khoản, tra cứu bản đồ, dự báo và mô phỏng. Spring Boot giúp tổ chức mỗi nhóm thành dịch vụ có trách nhiệm rõ ràng, từ đó thuận tiện cho việc phát triển và bảo trì.
- Ứng dụng web và ứng dụng di động cần sử dụng cùng dữ liệu và quy tắc xử lý. Việc cung cấp API từ các dịch vụ Spring Boot giúp hai giao diện truy cập nghiệp vụ thống nhất, đồng thời hạn chế việc viết lặp logic ở phía người dùng.
- Cơ chế cấu hình tự động và máy chủ nhúng giúp các dịch vụ dễ khởi chạy, kiểm tra và triển khai riêng. Điều này phù hợp với quá trình phát triển đồ án khi các thành phần có thể được hoàn thiện theo từng giai đoạn.
- Java có hệ sinh thái thư viện lớn và hỗ trợ tốt việc kết nối cơ sở dữ liệu, kiểm tra dữ liệu đầu vào cũng như quản lý quyền truy cập. Những khả năng này cần thiết đối với các chức năng tài khoản và quản lý dữ liệu của hệ thống.
- Việc phân chia mã nguồn thành các lớp và sử dụng các thành phần của Spring Cloud tạo điều kiện mở rộng hệ thống khi số lượng dịch vụ, nguồn dữ liệu hoặc chức năng dự báo tăng lên trong tương lai.

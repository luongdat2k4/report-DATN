## 4.1. Môi trường và tổ chức triển khai

### 4.1.1. Công nghệ và môi trường phát triển

WeatherTwin AI gồm giao diện web, ứng dụng Android, các dịch vụ nghiệp vụ và máy chủ suy luận. Web được xây dựng bằng React, app sử dụng Flutter, còn backend sử dụng Java Spring Boot. Phần suy luận được tách thành dịch vụ Python để nạp trọng số và thực thi mô hình. Bảng 40 tổng hợp các công nghệ chính theo cấu hình phát triển.

**Bảng 40: Công nghệ chính sử dụng trong ứng dụng**

| Thành phần | Công nghệ và phiên bản khai báo | Vai trò |
|---|---|---|
| Backend | Java 17; Spring Boot 3.2.4; Spring Cloud 2023.0.1 | Xử lý nghiệp vụ, định tuyến, đăng ký dịch vụ và cấu hình tập trung |
| Xác thực | Spring Security; JJWT 0.11.5 | Kiểm tra tài khoản, token và quyền truy cập |
| Lưu trữ và bộ đệm | MongoDB 8 theo tài liệu vận hành; Hazelcast theo quản lý phụ thuộc Spring Boot | Lưu dữ liệu nghiệp vụ và dùng lại dữ liệu đệm |
| Web | React ^18.3.1; React Router ^6.28.0; Vite ^5.4.11 | Xây dựng giao diện, điều hướng và đóng gói |
| Giao diện và kết nối web | PrimeReact ^10.8.5; Axios ^1.7.9 | Biểu mẫu, bảng, hộp thoại và kết nối API |
| Bản đồ web | Leaflet ^1.9.4; React Leaflet ^4.2.1; MapLibre GL ^5.24.0 | Hiển thị bản đồ nền, địa giới và lớp thời tiết |
| App Android | Flutter >=3.29.3 và <3.30.0; Dart >=3.0.0 và <4.0.0 | Giao diện di động và điều hướng |
| Trạng thái, kết nối và bản đồ app | Provider ^6.1.5; Dio ^5.9.2; maplibre_gl ^0.27.1 | Quản lý trạng thái màn hình, gọi API và bản đồ native |
| Dịch vụ suy luận | FastAPI >=0.115 và <1.0; NumPy >=1.26 và <3.0; PyTorch cài theo gói mô hình | Tiếp nhận kịch bản, chuẩn bị dữ liệu và chạy mô hình |
| Xuất dữ liệu | Apache POI 5.2.5 | Tạo tệp Excel tại máy chủ |

Git được sử dụng để quản lý mã nguồn; Maven, npm và công cụ Flutter phục vụ cài đặt thư viện, xây dựng và khởi chạy. Các phiên bản có ký hiệu khoảng là ràng buộc phụ thuộc, chưa đại diện cho một bản cài đặt đã khóa phiên bản. Web chạy qua máy chủ Vite tại cổng 5174 và kết nối cổng vào backend tại 8080. App hướng đến Android, sử dụng API biên dịch 36 và hỗ trợ tối thiểu API 24; khi chạy trên thiết bị thật, địa chỉ backend phải truy cập được từ mạng của thiết bị.

### 4.1.2. Tổ chức các thành phần triển khai

Web và app gửi yêu cầu nghiệp vụ qua api-gateway. Phía sau cổng vào, authen-service xử lý tài khoản và phiên; service1 phụ trách địa lý, bản đồ, cảnh báo, địa điểm và thông báo; service2 cung cấp dự báo và dữ liệu dự báo lưu trữ. simulation-service quản lý kịch bản, phiên, kết quả, tài nguyên mô hình và tác vụ xuất; chatbot-service điều phối hội thoại và truy vấn các dịch vụ nghiệp vụ.

AI engine được triển khai riêng bằng Python và nhận yêu cầu suy luận từ simulation-service. MongoDB lưu tài khoản cùng dữ liệu nghiệp vụ, Hazelcast hỗ trợ bộ đệm. Các dịch vụ Java đăng ký với service-registry và nhận cấu hình từ config-service. Mối liên hệ giữa các thành phần được thể hiện tại Hình 34.

> **Mô tả sơ đồ cần bổ sung — Hình 34:** Bố trí web và app ở bên trái, api-gateway ở giữa, các dịch vụ nghiệp vụ ở bên phải. Thể hiện simulation-service kết nối AI engine; các dịch vụ kết nối MongoDB và Hazelcast theo cấu hình thực tế. Đặt service-registry và config-service trong nhóm hạ tầng, dùng nét khác cho liên kết đăng ký/cấu hình. Web và app không kết nối trực tiếp cơ sở dữ liệu hoặc AI engine.

*Hình 34: Sơ đồ tổ chức triển khai WeatherTwin AI trên web và app*

Trong môi trường phát triển, cơ sở dữ liệu, dịch vụ đăng ký và cấu hình được khởi động trước; tiếp theo là bộ đệm, các dịch vụ nghiệp vụ và gateway. AI engine cùng dịch vụ mô hình ngôn ngữ được khởi động khi sử dụng mô phỏng hoặc trợ lý. Dự báo thông thường lấy từ Open-Meteo; các nguồn không khí, biển, bão và sông được tích hợp theo chức năng tương ứng. Các địa chỉ kết nối, thông tin xác thực và cấu hình nhà cung cấp được tách theo môi trường sử dụng.

### 4.1.3. Kết nối và xử lý dùng chung

Hai giao diện sử dụng chung quy tắc nghiệp vụ tại backend. Thông tin xác thực được gắn vào yêu cầu cần đăng nhập; gateway và dịch vụ tiếp nhận tiếp tục kiểm tra token, vai trò hoặc chủ sở hữu tùy thao tác. Giao diện ẩn chức năng theo quyền để hỗ trợ điều hướng, còn quyết định cho phép truy cập được thực hiện tại máy chủ.

Access token được dùng khi gọi API, refresh token dùng để cấp lại phiên. Các yêu cầu đồng thời được phối hợp để hạn chế gửi lặp thao tác làm mới. Theo quy ước phản hồi của dự án, token hết hạn sử dụng HTTP 403; các lỗi xác thực hoặc quyền khác sử dụng HTTP 401 kèm mã nghiệp vụ. Giao diện phân biệt lỗi dữ liệu, lỗi quyền và lỗi kết nối để hiển thị phản hồi phù hợp.

Thời gian được trao đổi theo ISO-8601, sau đó quy đổi khi tổng hợp theo ngày hoặc hiển thị. Tốc độ gió sử dụng m/s và có thể đổi sang km/h theo tùy chọn. Giá trị thiếu được thể hiện bằng trạng thái chưa có dữ liệu. Mỗi màn hình duy trì trạng thái tải, có dữ liệu, rỗng hoặc lỗi; khi người dùng thay đổi lựa chọn liên tiếp, phản hồi cũ được hủy hoặc bỏ qua để tránh ghi đè kết quả mới.

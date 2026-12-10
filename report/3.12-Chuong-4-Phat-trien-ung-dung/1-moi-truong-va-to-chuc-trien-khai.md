## 4.1. Môi trường và tổ chức triển khai

### 4.1.1. Công nghệ và môi trường phát triển

WeatherTwin AI gồm giao diện web, ứng dụng Android, backend xử lý nghiệp vụ và dịch vụ suy luận AI. Các công nghệ chính được tổng hợp trong Bảng 34.

**Bảng 34: Công nghệ chính sử dụng trong ứng dụng**

| Thành phần | Công nghệ chính | Vai trò |
|---|---|---|
| Backend | Java 17, Spring Boot 3.2.4, Spring Cloud | Xử lý nghiệp vụ và tổ chức dịch vụ |
| Xác thực | Spring Security, JWT | Quản lý phiên và phân quyền |
| Lưu trữ | MongoDB, Hazelcast | Lưu dữ liệu và hỗ trợ bộ đệm |
| Web | React 18, Vite, PrimeReact, Axios | Xây dựng giao diện và kết nối API |
| Bản đồ | Leaflet, MapLibre | Hiển thị địa giới và các lớp thời tiết |
| Android | Flutter, Dart, Provider, Dio | Phát triển ứng dụng di động |
| Suy luận AI | Python, FastAPI, PyTorch, NumPy | Nạp mô hình và thực hiện suy luận |
| Xuất dữ liệu | Apache POI | Tạo tệp Excel |

Mã nguồn được quản lý bằng Git; Maven, npm và công cụ Flutter phục vụ xây dựng ứng dụng. Trong môi trường phát triển, web chạy tại cổng 5174 và kết nối backend qua cổng 8080. Khi sử dụng thiết bị Android thật, địa chỉ backend cần truy cập được từ mạng của thiết bị.

### 4.1.2. Tổ chức các thành phần triển khai

Web và app gửi yêu cầu qua api-gateway đến các dịch vụ tài khoản, thời tiết, mô phỏng và trợ lý. simulation-service quản lý kịch bản, phiên và kết quả, đồng thời kết nối AI engine để thực hiện suy luận. MongoDB lưu dữ liệu nghiệp vụ; Hazelcast hỗ trợ bộ đệm; service-registry và config-service phục vụ đăng ký dịch vụ và cấu hình tập trung. Hình 34 thể hiện mối liên hệ giữa các thành phần.

> **Mô tả sơ đồ cần bổ sung — Hình 34:** Bố trí web và app ở bên trái, api-gateway ở giữa, các dịch vụ nghiệp vụ ở bên phải. Thể hiện simulation-service kết nối AI engine; các dịch vụ kết nối MongoDB và Hazelcast theo cấu hình thực tế. Đặt service-registry và config-service trong nhóm hạ tầng, dùng nét khác cho liên kết đăng ký/cấu hình. Web và app không kết nối trực tiếp cơ sở dữ liệu hoặc AI engine.

*Hình 34: Sơ đồ tổ chức triển khai WeatherTwin AI trên web và app*

Khi triển khai, các thành phần lưu trữ và hạ tầng được khởi động trước, sau đó đến dịch vụ nghiệp vụ và gateway. AI engine và dịch vụ mô hình ngôn ngữ được sử dụng cho mô phỏng và trợ lý. Dự báo thông thường lấy từ Open-Meteo, còn dữ liệu không khí, biển, bão và sông được tích hợp theo từng chức năng.

### 4.1.3. Kết nối và xử lý dùng chung

Hai nền tảng dùng chung API và quy tắc nghiệp vụ. Backend kiểm tra token, vai trò và quyền sở hữu dữ liệu đối với các thao tác cần bảo vệ. Access token phục vụ truy cập API, còn refresh token dùng để cấp lại phiên.

Giao diện thể hiện các trạng thái đang tải, có dữ liệu, rỗng và lỗi; phản hồi cũ được bỏ qua khi người dùng thay đổi lựa chọn. Thời gian và đơn vị được thống nhất khi trao đổi dữ liệu, sau đó chuyển đổi theo tùy chọn hiển thị. Giá trị thiếu được phân biệt với giá trị bằng không.

## 4.1. Môi trường và tổ chức triển khai

### 4.1.1. Công nghệ và môi trường phát triển

WeatherTwin AI gồm web, Android, backend nghiệp vụ và dịch vụ suy luận AI.

**Bảng 4.1: Công nghệ chính sử dụng trong ứng dụng**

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

Mã nguồn được quản lý bằng Git, xây dựng bằng Maven, npm và Flutter. Web phát triển chạy tại cổng 5174, backend tại 8080; thiết bị Android cần truy cập được địa chỉ backend.

### 4.1.2. Tổ chức các thành phần triển khai

Web và app truy cập các dịch vụ qua api-gateway. simulation-service quản lý kịch bản, phiên, kết quả và kết nối AI engine. MongoDB lưu dữ liệu, Hazelcast hỗ trợ bộ đệm; service-registry và config-service quản lý đăng ký, cấu hình.

> **Mô tả sơ đồ cần bổ sung — Hình 4.1:** Bố trí web và app ở bên trái, api-gateway ở giữa, các dịch vụ nghiệp vụ ở bên phải. Thể hiện simulation-service kết nối AI engine; các dịch vụ kết nối MongoDB và Hazelcast theo cấu hình thực tế. Đặt service-registry và config-service trong nhóm hạ tầng, dùng nét khác cho liên kết đăng ký/cấu hình. Web và app không kết nối trực tiếp cơ sở dữ liệu hoặc AI engine.

*Hình 4.1: Sơ đồ tổ chức triển khai WeatherTwin AI trên web và app*

Lưu trữ và hạ tầng được khởi động trước các dịch vụ nghiệp vụ và gateway. Dự báo lấy từ Open-Meteo; dữ liệu chuyên đề, AI engine và mô hình ngôn ngữ phục vụ từng chức năng.

### 4.1.3. Kết nối và xử lý dùng chung

Hai nền tảng dùng chung API. Backend kiểm tra token, vai trò và quyền sở hữu; access token dùng truy cập, refresh token dùng cấp lại phiên.

Giao diện xử lý trạng thái tải, rỗng, lỗi và bỏ phản hồi cũ khi đổi lựa chọn. Thời gian, đơn vị được thống nhất; dữ liệu thiếu được phân biệt với giá trị không.

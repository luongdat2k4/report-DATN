## 3.1. Môi trường phát triển và công cụ sử dụng

### 3.1.1. Công nghệ triển khai

WeatherTwin AI được phát triển với giao diện web bằng React, ứng dụng di động bằng Flutter và các dịch vụ nghiệp vụ bằng Java Spring Boot. Hai nền tảng kết nối đến cùng hệ thống máy chủ qua giao diện lập trình ứng dụng (Application Programming Interface — API), trong khi xử lý suy luận mô phỏng được thực hiện bằng Python. Bảng 30 tổng hợp công nghệ, phiên bản khai báo và vai trò của từng thành phần trong quá trình phát triển.

**Bảng 30: Công nghệ và công cụ được sử dụng trong hệ thống**

| Thành phần | Công nghệ/công cụ | Phiên bản hoặc ràng buộc khai báo | Vai trò trong hệ thống |
|---|---|---|---|
| Backend nghiệp vụ | Java, Spring Boot | Java 17; Spring Boot 3.2.4 | Phát triển xác thực, bản đồ, dự báo, mô phỏng, dữ liệu và trợ lý |
| Hạ tầng dịch vụ | Spring Cloud | 2023.0.1 | Gateway, Eureka và cấu hình tập trung |
| Xác thực backend | Spring Security, JJWT | Spring Security theo Spring Boot; JJWT 0.11.5 | Kiểm tra JSON Web Token (JWT), xác thực và phân quyền |
| Cơ sở dữ liệu | MongoDB, Spring Data MongoDB | MongoDB 8 theo tài liệu vận hành; Spring Data theo Spring Boot | Lưu tài khoản, dữ liệu khí tượng, kịch bản, phiên và hội thoại |
| Bộ nhớ đệm | Hazelcast | Theo quản lý phụ thuộc của Spring Boot | Dùng chung dữ liệu đệm giữa các dịch vụ Java |
| Giao diện web | React, React DOM, React Router | ^18.3.1; ^18.3.1; ^6.28.0 | Thành phần giao diện, định tuyến và kiểm soát truy cập trang |
| Thành phần web | PrimeReact, PrimeFlex, PrimeIcons | ^10.8.5; ^3.3.1; ^7.0.0 | Bảng dữ liệu, biểu mẫu, hộp thoại, bố cục và biểu tượng |
| Kết nối và ngôn ngữ web | Axios, i18next, react-i18next | ^1.7.9; ^26.4.2; ^17.0.15 | Gọi API, phục hồi phiên và hiển thị tiếng Việt/tiếng Anh |
| Bản đồ web | Leaflet, React Leaflet, MapLibre GL | ^1.9.4; ^4.2.1; ^5.24.0 | Bản đồ tương tác, lớp địa lý và bản đồ nền vector |
| Đóng gói web | Vite | ^5.4.11 | Máy chủ phát triển, chia gói và tạo bản dựng web |
| Ứng dụng di động | Flutter, Dart | Flutter >=3.29.3 và <3.30.0; Dart >=3.0.0 và <4.0.0 | Giao diện app và điều hướng giữa các màn hình |
| Trạng thái và kết nối app | Provider, Dio | ^6.1.5; ^5.9.2 | Cung cấp trạng thái, gọi API và chặn lỗi phiên |
| Bản đồ và định vị app | maplibre_gl, geolocator | ^0.27.1; >=12.0.0 và <16.0.0 | Bản đồ native, quyền định vị và lấy tọa độ |
| Lưu trữ và chia sẻ app | shared_preferences, path_provider, share_plus | ^2.3.0; ^2.1.5; ^12.0.2 | Lưu phiên/tùy chọn; lưu tệp tạm và chia sẻ Excel |
| Đăng nhập Google trên app | google_sign_in; firebase_core; firebase_auth | ^7.2.0; ^5.0.0; ^7.0.0 | Lấy Google ID token và tích hợp cấu hình Firebase của ứng dụng |
| Dịch vụ suy luận | FastAPI, Uvicorn, Pydantic, NumPy | >=0.115 và <1.0; >=0.30 và <1.0; >=2.7 và <3.0; >=1.26 và <3.0 | Kiểm tra yêu cầu và thực hiện mô phỏng |
| Mô hình học máy | PyTorch | Cài riêng khi triển khai mô hình PyTorch | Nạp trọng số và chạy emulator khí tượng |
| Xuất dữ liệu và hình học | Apache POI; JTS | 5.2.5; 1.19.0 | Ghi Excel và xử lý hình học địa lý |

Backend sử dụng mức ngôn ngữ Java 17; các thư viện web, app và Python được quản lý theo các phiên bản hoặc khoảng tương thích ở Bảng 30. Việc quản lý phụ thuộc giúp các thành phần được cài đặt và xây dựng theo cấu hình thống nhất trong quá trình phát triển.

### 3.1.2. Công cụ phát triển và nền tảng chạy

Nhóm thực hiện sử dụng Git để quản lý thay đổi và phối hợp phát triển giữa backend, web và app. IntelliJ IDEA hỗ trợ phát triển các dịch vụ Java; Visual Studio Code hỗ trợ xây dựng giao diện. Maven, npm và công cụ Flutter lần lượt đảm nhiệm quản lý thư viện, xây dựng và khởi chạy từng thành phần. Ứng dụng di động được tổ chức với các môi trường phát triển, kiểm tra và vận hành.

Trong môi trường phát triển, web được truy cập bằng trình duyệt qua máy chủ Vite tại cổng 5174; các yêu cầu nghiệp vụ được chuyển đến cổng vào chung tại cổng 8080. Luồng đăng nhập liên kết sử dụng địa chỉ chuyển hướng tương ứng để đưa người dùng trở lại ứng dụng sau khi xác thực.

Ứng dụng di động hướng đến Android, sử dụng bộ công cụ biên dịch API 36 và hỗ trợ tối thiểu API 24. Với trình giả lập, app kết nối đến backend trên máy phát triển; với thiết bị thật, app cần truy cập được địa chỉ máy chủ qua mạng. Phạm vi trình bày tập trung vào ứng dụng Android; kết quả chạy trên iOS và các nền tảng khác chưa được đánh giá.

### 3.1.3. Dịch vụ tích hợp và điều kiện vận hành

Dữ liệu dự báo thông thường được lấy từ Open-Meteo. Hệ thống còn tích hợp dữ liệu chất lượng không khí, biển, lưu lượng sông và bão để mở rộng nội dung theo dõi. Tra cứu địa điểm kết hợp danh mục địa giới nội bộ với dịch vụ tìm kiếm địa lý; phần huấn luyện mô hình mô phỏng sử dụng dữ liệu ERA5.

Đăng nhập Google trên web sử dụng chuyển hướng OAuth2, còn app gửi Google ID token về authen-service để đổi lấy cặp token của hệ thống. Chatbot có thể sử dụng Ollama để hiểu câu hỏi và một dịch vụ mô hình ngôn ngữ tương thích OpenAI để diễn đạt câu trả lời. Tên nhà cung cấp, tên mô hình và khóa truy cập được đọc từ cấu hình; chức năng trả lời bằng câu mẫu vẫn tồn tại khi mô hình ngôn ngữ không khả dụng.

Các dịch vụ tích hợp được cấu hình theo môi trường sử dụng. Chức năng mô phỏng yêu cầu mô hình đã triển khai và được nạp thành công trước khi tiếp nhận phiên chạy. Đối với thông báo đẩy, backend đã hỗ trợ kênh Firebase Cloud Messaging (FCM), còn phạm vi tiếp nhận trên app được trình bày tại mục 3.14.

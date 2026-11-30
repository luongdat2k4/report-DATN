### 3.1. Môi trường phát triển và công cụ sử dụng

Hệ thống được tổ chức theo mô hình kiến trúc hướng dịch vụ, kết hợp kiến trúc phân lớp ở cả hai phía. Phía máy khách chạy ứng dụng web một trang, chia theo thành phần giao diện, lớp xử lý trạng thái và lớp gọi dịch vụ; phía máy chủ gồm các tiến trình độc lập, trong đó các dịch vụ nghiệp vụ đăng ký với nhau qua máy chủ định danh và mỗi dịch vụ nghiệp vụ chia thành bốn lớp là điều khiển, nghiệp vụ, truy cập dữ liệu và mô hình. Giao diện chỉ trao đổi với máy chủ qua cổng vào chung; mọi yêu cầu cần xác thực đều đi qua bộ lọc kiểm tra mã thông báo tại cổng, sau đó mới được chuyển tiếp tới dịch vụ chịu trách nhiệm. Cách tổ chức này cho phép phát triển độc lập từng nhóm chức năng, đồng thời giữ một địa chỉ duy nhất cho toàn bộ hệ thống.

Ngôn ngữ sử dụng gồm Java 17 cho toàn bộ dịch vụ phía máy chủ, JavaScript theo chuẩn ECMAScript module cho giao diện, và Python 3.11 cho máy chủ suy luận trí tuệ nhân tạo. Phiên bản Java được cố định ở 17 vì đây là mức thấp nhất được Spring Boot 3.2 hỗ trợ; mã nguồn cũng đã được chạy thử trên JDK 22 mà không phải sửa đổi. Mã nguồn được quản lý bằng Git và lưu trên GitHub, mỗi nhánh tương ứng với một nhóm chức năng; giao diện phát triển trong Visual Studio Code, dịch vụ máy chủ phát triển trong IntelliJ IDEA, còn phần huấn luyện mô hình chạy trên môi trường Jupyter Notebook có hỗ trợ bộ xử lý đồ họa. Các cấu hình chạy sẵn cho từng dịch vụ được lưu trong thư mục `.run` của kho mã nguồn.

**Bảng 17: Thư viện phía giao diện**

| Thư viện | Phiên bản | Mục đích sử dụng |
|---|---|---|
| react, react-dom | 18.3.1 | Xây dựng giao diện theo thành phần, quản lý trạng thái cục bộ |
| react-router-dom | 6.28.0 | Định tuyến phía trình duyệt, bảo vệ đường dẫn theo vai trò |
| axios | 1.7.9 | Gọi API, bộ chặn gắn mã thông báo và làm mới phiên |
| primereact | 10.8.5 | Bộ thành phần giao diện: bảng, biểu mẫu, hộp thoại, thẻ |
| primeflex, primeicons | 3.3.1, 7.0.0 | Tiện ích bố cục và bộ biểu tượng |
| leaflet, react-leaflet | 1.9.4, 4.2.1 | Bản đồ nền, lớp ranh giới, lớp điểm và cửa sổ thông tin |
| maplibre-gl, lớp liên kết Leaflet | 5.24.0, 0.1.4 | Hiển thị bản đồ nền dạng véc tơ theo phong cách riêng |
| i18next, react-i18next | 26.4.2, 17.0.15 | Đa ngôn ngữ tiếng Việt và tiếng Anh |
| vite, plugin React | 5.4.11, 4.3.4 | Máy chủ phát triển và đóng gói sản phẩm |

**Bảng 18: Thư viện phía máy chủ**

| Thư viện | Phiên bản | Mục đích sử dụng |
|---|---|---|
| Spring Boot | 3.2.4 | Khung ứng dụng, cấu hình, tiêm phụ thuộc, máy chủ nhúng |
| Spring Cloud | 2023.0.1 | Máy chủ định danh, cổng vào chung, cấu hình tập trung |
| Spring Security, JJWT | 6.x, 0.11.5 | Xác thực, phân quyền, ký và kiểm tra mã thông báo |
| Spring Data MongoDB | 4.x | Ánh xạ tài liệu, truy vấn, chỉ mục |
| Hazelcast | 5.3.x | Lưới bộ nhớ đệm phân tán dùng chung giữa các dịch vụ |
| Apache POI OOXML | 5.2.5 | Sinh tệp Excel theo chế độ ghi dòng |
| JTS Topology Suite | 1.19 | Xử lý hình học, kiểm tra và giao cắt đa giác |
| Resilience4j | 2.x | Giới hạn tần suất và ngắt mạch khi gọi dịch vụ ngoài |
| Lombok | 1.18.34 | Sinh mã truy cập, hàm dựng, ghi nhật ký |

**Bảng 19: Thành phần môi trường chạy thử**

| Thành phần | Cổng | Vai trò |
|---|---|---|
| api-gateway | 8080 | Cổng vào duy nhất, kiểm tra mã thông báo, chia tuyến yêu cầu |
| service-registry | 8761 | Máy chủ định danh, cho phép các dịch vụ tìm nhau theo tên |
| config-service | 8888 | Cung cấp cấu hình tập trung cho từng dịch vụ |
| service1 | 8081 | Bản đồ, ranh giới, lớp thời tiết, cảnh báo, địa điểm yêu thích |
| service2 | 8082 | Dự báo theo giờ, theo ngày, đối chiếu hôm qua, lưu trữ dự báo |
| hazelcast-service | 8083, 5701 | Thành viên lưới đệm và giao diện quản trị bộ đệm |
| authen-service | 8084 | Đăng ký, đăng nhập, hồ sơ, quản trị người dùng, nhật ký |
| simulation-service | 8085 | Mô phỏng, dữ liệu khí tượng, xuất Excel, mô hình AI |
| ai-engine | 8090 | Máy chủ suy luận, nạp mô hình đã triển khai và trả kết quả |
| MongoDB | 27017 | Lưu trữ hai cơ sở dữ liệu tài khoản và khí tượng |

Cấu hình thư viện phía giao diện được khai báo trong tệp `package.json`, thể hiện tại Hình 34; cấu hình phía máy chủ được khai báo trong tệp `pom.xml` gốc và các tệp `pom.xml` của từng mô-đun, thể hiện tại Hình 35. Các phiên bản trong hai bảng trên được đọc trực tiếp từ hai tệp này, không có thư viện nào được khai báo mà không dùng trong mã nguồn.

![Cấu hình thư viện phía giao diện](hinh-anh/hinh-16-cau-hinh-thu-vien-giao-dien.png)

**Hình 34: Cấu hình thư viện phía giao diện**

![Cấu hình thư viện phía máy chủ](hinh-anh/hinh-17-cau-hinh-thu-vien-may-chu.png)

**Hình 35: Cấu hình thư viện phía máy chủ**

Môi trường chạy thử gồm một máy tính cá nhân cài JDK 17, Node.js 20, Python 3.11 và MongoDB 8. Khi khởi động, máy chủ định danh và máy chủ cấu hình được chạy trước, sau đó là lưới đệm, các dịch vụ nghiệp vụ, cổng vào chung và cuối cùng là máy chủ suy luận. Thứ tự này bảo đảm mọi dịch vụ đều lấy được cấu hình và đăng ký được địa chỉ trước khi nhận yêu cầu. Giao diện chạy ở chế độ phát triển tại cổng 5173 và chuyển tiếp các yêu cầu bắt đầu bằng `/api` sang cổng vào chung, nhờ đó tránh được sai khác nguồn gốc trong quá trình phát triển.

## 5. Kiến trúc ứng dụng

Hệ thống được tổ chức theo mô hình máy khách – máy chủ, trong đó phía máy chủ gồm các dịch vụ phân chia theo nghiệp vụ. Ứng dụng web và di động gửi yêu cầu qua cổng API; dịch vụ phụ trách xử lý, truy cập dữ liệu và trả kết quả. Phần suy luận AI được tách thành dịch vụ riêng để kết nối mô hình Python với các dịch vụ Java.

### 5.1. Frontend

**Ứng dụng web** sử dụng React và Vite, kết hợp Leaflet, MapLibre để hiển thị dữ liệu không gian. React Router tổ chức điều hướng; Context và các hook quản lý trạng thái dùng chung. Giao diện phục vụ tra cứu bản đồ, dự báo và các nghiệp vụ mô phỏng, dữ liệu, quản trị theo quyền của người dùng.

**Ứng dụng di động** sử dụng Flutter, tổ chức giao diện bằng widget, kết hợp repository và Provider để tải dữ liệu, quản lý trạng thái. Ứng dụng tập trung vào tài khoản, dự báo và bản đồ, với bố cục phù hợp thao tác trên điện thoại.

Cả hai giao diện tiếp nhận lựa chọn của người dùng, gửi yêu cầu đến API và trình bày kết quả. Quy tắc nghiệp vụ và việc truy cập dữ liệu được xử lý tại phía máy chủ. Cách phân chia này giúp hai nền tảng sử dụng chung dịch vụ, trong khi phạm vi chức năng và cách tương tác có thể khác nhau.

### 5.2. Backend

Các thành phần phía máy chủ có trách nhiệm chính như sau:

**Bảng 1.3: Các thành phần phía máy chủ**

| Thành phần | Vai trò |
|---|---|
| API Gateway (`api-gateway`) | Tiếp nhận yêu cầu từ giao diện và định tuyến đến dịch vụ tương ứng. |
| Dịch vụ xác thực (`authen-service`) | Quản lý tài khoản, xử lý đăng nhập, kiểm tra quyền truy cập và lưu nhật ký thao tác. |
| Dịch vụ bản đồ và thời tiết (`service1`) | Cung cấp dữ liệu địa lý, thời tiết hiện tại, các lớp bản đồ và thông tin cảnh báo. |
| Dịch vụ dự báo (`service2`) | Xử lý dữ liệu dự báo theo vị trí, thời gian để phục vụ tra cứu và đối chiếu. |
| Dịch vụ mô phỏng (`simulation-service`) | Quản lý kịch bản, tham số, phiên chạy, dữ liệu và thông tin mô hình; gửi yêu cầu suy luận và lưu kết quả. |
| Trợ lý (`chatbot-service`) | Hội thoại, gọi Ollama và lưu lịch sử trong 7 ngày. |
| Bộ nhớ đệm (`hazelcast-service`) | Cung cấp bộ nhớ đệm dùng chung. |
| Đăng ký dịch vụ (`service-registry`) | Đăng ký và phát hiện dịch vụ với Eureka. |
| Cấu hình (`config-service`) | Cung cấp cấu hình tập trung. |
| Máy chủ AI (`ai-engine`) | Tiếp nhận yêu cầu qua FastAPI, thực hiện suy luận bằng PyTorch và trả kết quả tính toán. |

MongoDB lưu dữ liệu nghiệp vụ và lịch sử, còn Hazelcast lưu đệm một số kết quả truy cập thường xuyên. Service Registry (`service-registry`) hỗ trợ nhận diện dịch vụ; Config Service (`config-service`) cung cấp cấu hình dùng chung. Nguồn bên ngoài gồm Open-Meteo cho dữ liệu thời tiết, môi trường [14] và GDACS cho thông tin thiên tai [15].

Luồng tra cứu bắt đầu từ lựa chọn địa điểm, thời gian hoặc chỉ số trên giao diện. Cổng API chuyển yêu cầu đến dịch vụ phụ trách; dịch vụ lấy dữ liệu từ bộ nhớ đệm, cơ sở dữ liệu hoặc nguồn bên ngoài tùy tác vụ, sau đó trả kết quả để hiển thị. Với mô phỏng, dịch vụ mô phỏng tiếp nhận kịch bản, gửi đầu vào đến máy chủ AI và lưu kết quả gắn với phiên chạy để phục vụ xem lại, so sánh.

Thông báo đẩy sử dụng Firebase Cloud Messaging [25].

```mermaid
flowchart LR
    Client[Web và ứng dụng di động] --> Gateway[API Gateway]
    Gateway --> Services[Các dịch vụ nghiệp vụ]
    Services --> Mongo[(MongoDB)]
    Services --> Cache[(Hazelcast)]
    Services --> Engine[AI engine]
    Services --> Ollama[Ollama]
    Services --> External[Nguồn dữ liệu bên ngoài]
```

**Hình 1.5: Kiến trúc tổng thể của hệ thống**
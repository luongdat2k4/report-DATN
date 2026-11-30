## 3. Kiến trúc ứng dụng

Hệ thống được tổ chức theo mô hình máy khách – máy chủ. Ứng dụng web và ứng dụng di động gửi yêu cầu đến cổng API; các dịch vụ phía máy chủ xử lý nghiệp vụ, truy cập dữ liệu và trả kết quả. Đối với tác vụ mô phỏng, phần suy luận AI được triển khai thành một dịch vụ riêng.

### 3.1. Frontend

**Ứng dụng web**

- **Framework:** React; Vite hỗ trợ phát triển và đóng gói ứng dụng. Các trang được điều hướng bằng React Router; trạng thái dùng chung được quản lý qua Context và các hook.
- **Giao diện bản đồ:** Leaflet và MapLibre hiển thị bản đồ nền, ranh giới hành chính và các lớp thông tin thời tiết.
- **Phân quyền giao diện:** Khách có thể xem bản đồ và dự báo; người dùng đã đăng nhập truy cập thông báo và tài khoản; nhà nghiên cứu và quản trị viên truy cập mô phỏng, dữ liệu và AI; riêng quản trị viên truy cập trang quản trị.
- **Chức năng chính:**
  - **Xác thực người dùng:** Đăng ký tài khoản; đăng nhập bằng mật khẩu, mã OTP qua số điện thoại hoặc nhà cung cấp Google/Microsoft khi được cấu hình.
  - **Bản đồ thời tiết:** Tìm kiếm và định vị, chọn tỉnh hoặc xã/phường, xem thông tin tại địa điểm, chuyển lớp chỉ số và theo dõi dữ liệu theo mốc thời gian. Bản đồ còn có lớp radar mưa, bão, biển, lũ, cảnh báo, danh sách địa điểm yêu thích và các cách hiển thị lớp phủ.
  - **Dự báo thời tiết:** Xem điều kiện hiện tại, dự báo theo giờ và bảy ngày, mở chi tiết từng giờ hoặc ngày, so sánh dữ liệu, xem biểu đồ chỉ số, chất lượng không khí và lịch sử địa điểm đã tra cứu.
  - **Mô phỏng:** Tạo và chỉnh sửa kịch bản theo khu vực, tham số; chạy mô phỏng, theo dõi tiến độ, xem phiên đã lưu, kết quả trên bản đồ, bảng và biểu đồ; đối chiếu với dữ liệu thực tế và xuất kết quả.
  - **Dữ liệu và AI:** Theo dõi dữ liệu đầu vào, tra cứu số liệu thực đo theo khu vực và thời gian, tạo và tải tệp Excel; xem phiên bản mô hình và nguồn dữ liệu. Quản trị viên có thêm thao tác quản lý mô hình và nguồn.
  - **Thông báo:** Xem thông báo thời tiết và thông báo hệ thống; lọc, đánh dấu đã đọc, xóa và điều chỉnh cài đặt nhận thông báo.
  - **Tài khoản và tùy chọn:** Xem, sửa hồ sơ; đổi hoặc đặt mật khẩu; xem lịch sử hoạt động; chọn vị trí mặc định, đơn vị đo, ngôn ngữ, giao diện, giờ đi lại và phạm vi nhận thông báo.
  - **Quản trị:** Xem thống kê người dùng; tạo tài khoản, quản lý trạng thái và vai trò, xem ma trận quyền và nhật ký thao tác; soạn, gửi và theo dõi thông báo hệ thống.

**Ứng dụng di động**

- **Framework:** Flutter, sử dụng ngôn ngữ Dart.
- **Giao diện và trạng thái:** Xây dựng từ widget; các màn hình dùng repository và Provider để tải dữ liệu, theo dõi trạng thái và cập nhật giao diện.
- **Kết nối dữ liệu:** Sử dụng API phía máy chủ cho tài khoản, dự báo và bản đồ; màn khởi động xác minh hoặc làm mới phiên đăng nhập.
- **Chức năng chính:**
  - **Xác thực người dùng:** Đăng ký; đăng nhập bằng email hoặc số điện thoại và mật khẩu, hoặc bằng Google; ghi nhớ phiên và đăng xuất.
  - **Dự báo thời tiết:** Xác định vị trí hiện tại để tải thời tiết; xem điều kiện hiện tại, dự báo theo giờ, dự báo bảy ngày, các chỉ số UV, gió, độ ẩm và áp suất; mở màn hình chi tiết dự báo giờ và ngày.
  - **Bản đồ thời tiết:** Tìm kiếm địa điểm, định vị, chọn tỉnh hoặc xã/phường để xem chỉ số; chuyển các lớp nhiệt độ, mây, gió, lượng mưa và xem chú giải.
  - **Theo dõi dự báo trên bản đồ:** Chọn mốc giờ, phát, tạm dừng và tua chuỗi dự báo 12 giờ; thông tin tại địa điểm được chọn thay đổi theo thời điểm đang xem.
  - **Thử kịch bản trên bản đồ:** Chọn địa điểm và chỉnh các chỉ số thời tiết giả định, xem mức chênh lệch với giá trị gốc, khôi phục hoặc hủy bản nháp. Nút bắt đầu chạy mô phỏng hiện chưa được kích hoạt do chưa có API tương ứng.
  - **Quản lý tài khoản:** Xem hồ sơ và trạng thái, sửa họ tên, số điện thoại, đơn vị; đổi hoặc đặt mật khẩu; xem và lọc lịch sử hoạt động, mở chi tiết từng thao tác.

Tab Dữ liệu trên ứng dụng di động hiện chỉ hiển thị thông báo đang phát triển, chưa cung cấp chức năng tra cứu dữ liệu.

### 3.2. Backend

**API Gateway (`api-gateway`)**

- Tiếp nhận yêu cầu từ ứng dụng web và ứng dụng di động.
- Định tuyến yêu cầu đến dịch vụ phụ trách chức năng tương ứng.

**Dịch vụ xác thực (`authen-service`)**

- Quản lý thông tin tài khoản và xử lý đăng nhập.
- Kiểm tra quyền truy cập và lưu nhật ký thao tác theo chức năng của hệ thống.

**Dịch vụ bản đồ và thời tiết (`service1`)**

- Cung cấp dữ liệu bản đồ, địa lý và thời tiết hiện tại.
- Xử lý các lớp dữ liệu liên quan và thông tin cảnh báo để giao diện hiển thị theo khu vực.

**Dịch vụ dự báo (`service2`)**

- Cung cấp dữ liệu dự báo theo vị trí và thời gian.
- Xử lý dữ liệu phục vụ tra cứu, hiển thị và đối chiếu kết quả dự báo.

**Dịch vụ mô phỏng (`simulation-service`)**

- Quản lý kịch bản, tham số và các phiên chạy mô phỏng.
- Gửi yêu cầu đến máy chủ AI, tiếp nhận kết quả và lưu lại để người dùng xem hoặc so sánh.
- Quản lý dữ liệu liên quan và thông tin phiên bản mô hình.

**Máy chủ suy luận AI (`ai-engine`)**

- Sử dụng FastAPI để tiếp nhận yêu cầu từ dịch vụ mô phỏng.
- Sử dụng mô hình PyTorch để thực hiện suy luận và trả kết quả tính toán.

**Các thành phần hỗ trợ**

- **MongoDB:** Lưu thông tin tài khoản, dữ liệu khí tượng, địa giới hành chính, dự báo, kịch bản và lịch sử mô phỏng.
- **Hazelcast:** Lưu đệm một số dữ liệu thời tiết được truy cập thường xuyên.
- **Service Registry (`service-registry`):** Hỗ trợ các dịch vụ nhận diện và kết nối với nhau.
- **Config Service (`config-service`):** Cung cấp cấu hình dùng chung cho các dịch vụ.
- **Nguồn dữ liệu bên ngoài:** Open-Meteo cung cấp dữ liệu thời tiết, môi trường [14]; GDACS cung cấp thông tin liên quan đến thiên tai [15]. Dữ liệu được xử lý theo địa điểm và thời gian trước khi đưa tới giao diện.

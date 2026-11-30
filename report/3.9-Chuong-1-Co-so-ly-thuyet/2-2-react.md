### 2.2. React và thư viện bản đồ web

#### 2.2.1. Giới thiệu

React là thư viện JavaScript dùng để xây dựng giao diện người dùng từ các thành phần độc lập và có thể tái sử dụng [8]. Thay vì phát triển toàn bộ trang như một khối duy nhất, lập trình viên có thể chia giao diện thành những phần nhỏ như thanh tìm kiếm, bảng dữ liệu, biểu đồ và biểu mẫu. Cách tiếp cận này giúp việc tổ chức mã nguồn, điều chỉnh giao diện và bổ sung chức năng trở nên thuận tiện hơn.

Trong đồ án, React được sử dụng để phát triển ứng dụng web phục vụ xem bản đồ, tra cứu dự báo, thực hiện mô phỏng, quản lý dữ liệu và quản trị hệ thống. Vite hỗ trợ quá trình phát triển và đóng gói ứng dụng. Đối với dữ liệu không gian, Leaflet và MapLibre được dùng để hiển thị bản đồ nền, ranh giới hành chính và các lớp thông tin thời tiết. Leaflet cung cấp các chức năng tương tác với điểm, đường và lớp phủ trên bản đồ [13].

#### 2.2.2. Đặc điểm của React và thư viện bản đồ web

Sự kết hợp giữa React và các thư viện bản đồ mang lại những khả năng phù hợp với giao diện có nhiều dữ liệu tương tác:

- **Tổ chức giao diện theo thành phần:** các phần như chú giải bản đồ, bộ lọc thời gian, bảng kết quả và biểu đồ dự báo có thể được xây dựng, điều chỉnh và tái sử dụng riêng.
- **Cập nhật theo trạng thái:** khi người dùng thay đổi địa điểm, chỉ số thời tiết hoặc thời điểm xem, giao diện có thể cập nhật những thành phần liên quan theo dữ liệu mới.
- **Tương tác với bản đồ:** Leaflet và MapLibre hỗ trợ phóng to, thu nhỏ, di chuyển bản đồ, chọn khu vực và hiển thị nhiều lớp dữ liệu không gian.
- **Kết hợp nhiều cách trình bày dữ liệu:** thông tin thời tiết có thể được thể hiện đồng thời trên bản đồ, bảng và biểu đồ, giúp người dùng quan sát cả vị trí lẫn xu hướng thay đổi.
- **Kết nối với API:** ứng dụng web nhận dữ liệu từ các dịch vụ phía máy chủ và tập trung vào việc trình bày, lọc và tương tác với kết quả.

#### 2.2.3. Lý do lựa chọn React và thư viện bản đồ web

- Bản web của đồ án gồm nhiều màn hình với các thành phần dùng chung. React giúp tái sử dụng giao diện giữa các trang dự báo, bản đồ và quản trị, qua đó giữ cách trình bày và thao tác nhất quán.
- Dữ liệu thời tiết thay đổi theo vị trí, thời gian và loại chỉ số được chọn. Cơ chế quản lý trạng thái của React phù hợp với yêu cầu cập nhật nội dung khi người dùng thay đổi các điều kiện tra cứu.
- Bản đồ là thành phần quan trọng để thể hiện ranh giới hành chính, vị trí và các lớp thông tin thời tiết. Leaflet và MapLibre cung cấp khả năng tương tác không gian cần thiết để người dùng quan sát và đối chiếu dữ liệu trực quan.
- Các chức năng mô phỏng và quản trị cần biểu mẫu, bảng dữ liệu và nhiều bước thao tác. Việc tổ chức giao diện bằng các thành phần độc lập giúp phát triển những chức năng này một cách rõ ràng và thuận tiện cho bảo trì.
- React có thể kết nối với các API của hệ thống phía máy chủ, cho phép giao diện web sử dụng cùng nguồn dữ liệu và quy tắc nghiệp vụ với ứng dụng di động.

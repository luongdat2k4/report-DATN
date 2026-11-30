### 2.6. Flutter

#### 2.6.1. Giới thiệu

Flutter là bộ công cụ phát triển giao diện ứng dụng sử dụng ngôn ngữ Dart. Giao diện trong Flutter được xây dựng từ các widget, là những thành phần có thể kết hợp để tạo màn hình và tái sử dụng ở nhiều vị trí. Flutter hỗ trợ phát triển ứng dụng cho các nền tảng di động từ một cơ sở mã nguồn chung [17]. Điều này giúp quá trình xây dựng giao diện và duy trì chức năng giữa các nền tảng thuận tiện hơn.

Trong đồ án, Flutter được sử dụng để phát triển ứng dụng trong thư mục `DATN_Mobile`. Ứng dụng tập trung vào những nhu cầu thường gặp trên điện thoại như đăng nhập, xem thông tin tài khoản, tra cứu dự báo và quan sát bản đồ. Ứng dụng di động kết nối với các API phía máy chủ để lấy dữ liệu và sử dụng chung nghiệp vụ với bản web.

#### 2.6.2. Đặc điểm của Flutter

Flutter cung cấp những khả năng phù hợp với ứng dụng thời tiết trên thiết bị di động:

- **Giao diện xây dựng từ widget:** các phần như thẻ thời tiết, danh sách dự báo, biểu đồ và thanh điều hướng có thể được phát triển riêng rồi kết hợp thành màn hình hoàn chỉnh.
- **Tái sử dụng mã nguồn:** nhiều thành phần giao diện và logic ứng dụng có thể được dùng chung khi phát triển cho các nền tảng di động được hỗ trợ.
- **Cập nhật theo trạng thái:** màn hình có thể thay đổi theo vị trí, ngày xem, dữ liệu dự báo hoặc trạng thái đăng nhập của người dùng.
- **Thiết kế phù hợp với thiết bị di động:** giao diện có thể được bố trí theo kích thước màn hình, thao tác cảm ứng và các nhu cầu truy cập nhanh trên điện thoại.
- **Kết nối với API:** ứng dụng nhận dữ liệu từ các dịch vụ phía máy chủ, giúp thông tin tài khoản và thời tiết được xử lý thống nhất giữa bản web và bản di động.

#### 2.6.3. Lý do lựa chọn Flutter

- Người dùng thường cần xem dự báo thời tiết khi đang di chuyển. Flutter giúp xây dựng ứng dụng có giao diện phù hợp với màn hình điện thoại, hỗ trợ thao tác tra cứu nhanh và thuận tiện.
- Cách tổ chức giao diện bằng widget cho phép tái sử dụng các thành phần như thẻ chỉ số thời tiết và danh sách dự báo. Điều này giúp các màn hình có cách trình bày nhất quán và dễ điều chỉnh khi bổ sung chức năng.
- Ứng dụng có thể cập nhật nội dung khi người dùng thay đổi vị trí hoặc thời điểm xem. Cơ chế quản lý trạng thái của Flutter phù hợp với các màn hình dự báo và bản đồ có dữ liệu thay đổi theo lựa chọn.
- Khả năng dùng chung cơ sở mã nguồn giữa các nền tảng di động giúp giảm công sức phát triển và bảo trì nếu ứng dụng được mở rộng sang nhiều loại thiết bị.
- Flutter kết nối với API của hệ thống phía máy chủ, cho phép ứng dụng di động sử dụng cùng dữ liệu và quy tắc xử lý với bản web. Nhờ đó, các chức năng tài khoản, bản đồ và dự báo có thể được triển khai nhất quán.

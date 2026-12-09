## 4.2. Kết quả phát triển các nhóm chức năng

Các chức năng được tổ chức thành năm nhóm, từ tài khoản và tra cứu thời tiết đến mô phỏng, dữ liệu và trợ lý. Web cung cấp không gian rộng cho bản đồ, thiết lập kịch bản và quản trị; app ưu tiên tra cứu, thao tác chạm và hội thoại trên thiết bị di động. Bảng 41 tổng hợp phạm vi đã hiện thực, giúp phân biệt phần dùng chung và phần riêng trên từng nền tảng.

**Bảng 41: Phạm vi phát triển chức năng trên web và app**

| Chức năng/nhóm chức năng | Mục trình bày | Phạm vi trên web | Phạm vi trên app |
|---|---|---|---|
| Đăng ký và đăng nhập | 4.2.1 | Mật khẩu, đăng nhập liên kết, quản lý phiên | Mật khẩu, Google ID token, quản lý phiên |
| Hồ sơ và tùy chọn | 4.2.1 | Hồ sơ, mật khẩu, nhật ký cá nhân; tùy chọn đồng bộ backend | Hồ sơ, mật khẩu, nhật ký; đơn vị và ngôn ngữ lưu cục bộ theo tài khoản |
| Bản đồ | 4.2.2 | Lớp thời tiết và chuyên đề, địa giới, thời gian, tìm kiếm | Sáu lớp chính, địa giới, thời gian và chi tiết địa điểm |
| Dự báo | 4.2.2 | Chọn địa điểm, dự báo giờ/ngày và đối chiếu | Luồng chính theo GPS, dự báo giờ/ngày và đối chiếu |
| Cảnh báo và địa điểm | 4.2.2 | Cảnh báo, yêu thích và giờ đi lại | Cảnh báo, bộ lọc và giờ đi lại; chưa có quản lý yêu thích đầy đủ |
| Tạo và chạy mô phỏng | 4.2.3; 4.3 | Trình tạo kịch bản, danh sách và trạng thái phiên | Chưa có màn hình riêng; có xác nhận đề xuất qua trợ lý |
| Kết quả và đánh giá mô phỏng | 4.2.3; 4.3 | Bản đồ, biểu đồ, đánh giá và xuất kết quả | Chưa có màn hình phân tích riêng; có thể nhận nội dung kết quả qua trợ lý |
| Tra cứu và xuất dữ liệu | 4.2.4 | Dữ liệu đầu vào, lịch sử và tác vụ Excel | Các thẻ dữ liệu, tải và chia sẻ Excel |
| Nguồn và phiên bản mô hình | 4.2.4 | Tra cứu, quản lý theo quyền | Thẻ danh sách và biểu mẫu theo quyền |
| Quản trị người dùng | 4.2.4 | Tìm kiếm, đổi vai trò, khóa/mở khóa và nhật ký hệ thống | Chưa có quản trị tài khoản người khác |
| Trợ lý thời tiết | 4.2.5 | Khung chat, lịch sử, đề xuất và xác nhận mô phỏng | Màn hình hội thoại, lịch sử, đề xuất và xác nhận mô phỏng |
| Thông báo | 4.2.5 | Hộp thông báo, cài đặt và gửi thông báo quản trị | Hộp thông báo và cài đặt; chưa hoàn thiện tiếp nhận thông báo đẩy |

Phạm vi trong bảng phản ánh phần chức năng đã phát triển. Các luồng chưa có kết quả chạy được xác nhận được tổng hợp riêng trong phần kiểm thử và đánh giá.

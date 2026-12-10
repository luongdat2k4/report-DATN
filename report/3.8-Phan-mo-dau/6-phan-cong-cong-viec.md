## 6. Phân công công việc

Công việc được chia thành ba mảng: máy chủ nghiệp vụ, giao diện web và app di động, AI – dữ liệu. Mỗi thành viên phụ trách các đầu việc dưới đây; các mảng thống nhất cấu trúc yêu cầu, dữ liệu trả về và cách xử lý lỗi qua API để phối hợp tích hợp.

**Bảng 1: Phân công công việc của nhóm thực hiện**

| Thành viên phụ trách | Công việc chính |
|---|---|
| Máy chủ nghiệp vụ | Xây dựng dịch vụ bản đồ, địa lý và các lớp thời tiết, môi trường, thiên tai; cung cấp dự báo theo vị trí, cảnh báo, khung giờ đi làm và địa điểm yêu thích.<br>Phát triển xác thực, quản trị người dùng, phân quyền và nhật ký thao tác.<br>Tổ chức cổng API, cấu hình tập trung, đăng ký dịch vụ, cơ sở dữ liệu, chỉ mục, bộ nhớ đệm và tác vụ thu thập dữ liệu. |
| Giao diện web và app di động | Xây dựng khung giao diện, điều hướng, ngôn ngữ và tùy chọn hiển thị.<br>Phát triển các trang bản đồ, dự báo, cảnh báo, mô phỏng và trình bày kết quả bằng bản đồ, bảng, biểu đồ.<br>Xây dựng giao diện tra cứu, xuất dữ liệu, quản lý nguồn và mô hình, tài khoản, thông báo, quản trị người dùng; phát triển app Flutter cho tài khoản, dự báo và bản đồ; kiểm tra giao diện trên web và app di động. |
| AI và dữ liệu | Tải, tiền xử lý ERA5; huấn luyện, đánh giá mô hình và chuẩn bị dữ liệu đối chiếu.<br>Đóng gói, đăng ký phiên bản và xây dựng máy chủ suy luận FastAPI.<br>Phát triển dịch vụ quản lý kịch bản, hàng đợi chạy, lưu kết quả và đánh giá sai số; xây dựng chức năng phía máy chủ cho theo dõi thu thập, xuất dữ liệu, quản lý nguồn và vòng đời mô hình; chuẩn bị tài liệu kỹ thuật phân hệ AI. |

Giao diện kết nối với các dịch vụ nghiệp vụ qua API; máy chủ nghiệp vụ trao đổi với máy chủ suy luận trong mạng nội bộ. Kết quả từng mảng được trình bày ở Chương 3 và Chương 4, làm căn cứ đối chiếu khối lượng thực hiện của từng thành viên.

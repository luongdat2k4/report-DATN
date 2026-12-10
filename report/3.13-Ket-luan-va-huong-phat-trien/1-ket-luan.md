## 1. Kết luận

### 1.1. Kết quả đạt được

Đồ án đã xây dựng WeatherTwin AI theo hướng bản sao số thời tiết Việt Nam, gồm ứng dụng web bằng React, ứng dụng Android bằng Flutter, backend Spring Boot và phân hệ AI bằng Python. Hệ thống hỗ trợ tra cứu thời tiết, hiển thị bản đồ, dự báo theo vị trí, cảnh báo, quản lý tài khoản, khai thác dữ liệu và trợ lý hội thoại. Bản web có thêm các chức năng tạo kịch bản, phân tích kết quả mô phỏng và quản trị hệ thống.

Về mô hình, đồ án đã xây dựng quy trình xử lý dữ liệu ERA5, huấn luyện và chạy thử bốn kiến trúc U-Net, Attention U-Net, Swin-Unet và ConvLSTM. Quy trình tích hợp cho phép kiểm tra trạng thái mô hình, tiếp nhận kịch bản giả định, xử lý phiên mô phỏng và lưu kết quả để tra cứu, trực quan hóa, đánh giá khi có dữ liệu đối chiếu. Dự báo tra cứu sử dụng nguồn khí tượng được tích hợp; mô hình AI phục vụ mô phỏng kịch bản.

Các báo cáo kiểm thử backend đã lưu ghi nhận 186 ca không có lỗi trong phạm vi được kiểm tra. Kết quả này là cơ sở đánh giá một phần chức năng hệ thống; chưa đủ để kết luận chất lượng toàn bộ ứng dụng, độ chính xác khí tượng hoặc hiệu năng vận hành.

### 1.2. Hạn chế

- Dữ liệu phụ thuộc nguồn bên ngoài; hồ sơ đánh giá mô hình chưa đầy đủ để công bố sai số hoặc lựa chọn mô hình tốt nhất. Kết quả mô phỏng phục vụ khảo sát giả định, chưa thay thế dự báo và cảnh báo khí tượng chính thức.
- Ứng dụng di động chưa có giao diện tạo và phân tích mô phỏng tương đương web; đồng bộ tùy chọn và tiếp nhận thông báo đẩy còn cần hoàn thiện.
- Chưa có đủ kiểm thử đầu cuối, kiểm thử tải và số liệu thời gian suy luận. Các luồng trợ lý, bảo vệ tài khoản và phục hồi tác vụ sau gián đoạn cần tiếp tục kiểm chứng, hoàn thiện trước khi triển khai rộng.

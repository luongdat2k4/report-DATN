## 1. Kết luận

### 1.1. Kết quả đạt được

Đồ án đã xây dựng WeatherTwin AI theo hướng bản sao số thời tiết Việt Nam, gồm ứng dụng web bằng React, ứng dụng Android bằng Flutter, backend Spring Boot và phân hệ AI bằng Python. Hệ thống hỗ trợ tra cứu thời tiết, hiển thị bản đồ, dự báo theo vị trí, cảnh báo, quản lý tài khoản, khai thác dữ liệu và trợ lý hội thoại. Bản web có thêm các chức năng tạo kịch bản, phân tích kết quả mô phỏng và quản trị hệ thống.

Về mô hình, đồ án đã xây dựng quy trình xử lý dữ liệu ERA5, huấn luyện và chạy thử bốn kiến trúc U-Net, Attention U-Net, Swin-Unet và ConvLSTM. Quy trình tích hợp cho phép kiểm tra trạng thái mô hình, tiếp nhận kịch bản giả định, xử lý phiên mô phỏng và lưu kết quả để tra cứu, trực quan hóa, đánh giá khi có dữ liệu đối chiếu. Dự báo tra cứu sử dụng nguồn khí tượng được tích hợp; mô hình AI phục vụ mô phỏng kịch bản.

Trên tập validation năm 2022, U-Net được chọn với tỉ số RMSE so với persistence là 0,545. Đồ án khảo sát ba đợt không khí lạnh và trợ lý tinh chỉnh đạt 91% trên bộ đo tổng hợp 200 câu. Tài liệu ghi nhận 429 kiểm thử backend vào ngày 10/12/2026; kết quả cần được chạy lại trên phiên bản hiện tại.

### 1.2. Hạn chế

- Dữ liệu phụ thuộc nguồn bên ngoài; hai mô hình chỉ chạy một seed, thí nghiệm đợt thời tiết chỉ có ba đợt và chưa dùng số đo trạm. Bộ đo trợ lý do AI sinh, cần bổ sung câu hỏi thực có người gán nhãn độc lập. Kết quả mô phỏng phục vụ khảo sát giả định, chưa thay thế dự báo và cảnh báo khí tượng chính thức.
- Ứng dụng di động chưa có giao diện tạo và phân tích mô phỏng tương đương web; đồng bộ tùy chọn và tiếp nhận thông báo đẩy còn cần hoàn thiện.
- Chưa có đủ kiểm thử đầu cuối, kiểm thử tải và số liệu thời gian suy luận. Các luồng trợ lý, bảo vệ tài khoản và phục hồi tác vụ sau gián đoạn cần tiếp tục kiểm chứng, hoàn thiện trước khi triển khai rộng.

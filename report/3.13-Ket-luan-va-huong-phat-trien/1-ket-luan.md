## 1. Kết luận

### 1.1. Kết quả đạt được

Đồ án đã xây dựng WeatherTwin AI theo hướng bản sao số thời tiết Việt Nam, gồm web React, Android Flutter, backend Spring Boot và phân hệ AI Python. Hệ thống hỗ trợ tra cứu, dự báo thời tiết, bản đồ, cảnh báo, quản lý tài khoản, khai thác dữ liệu và trợ lý hội thoại; bản web bổ sung tạo kịch bản, phân tích mô phỏng và quản trị.

Đồ án xây dựng quy trình xử lý ERA5, huấn luyện và chạy thử U-Net, Attention U-Net, Swin-Unet và ConvLSTM; đồng thời tích hợp tiếp nhận kịch bản, xử lý phiên mô phỏng, lưu và trực quan hóa kết quả. Dự báo tra cứu dùng nguồn khí tượng tích hợp, còn AI phục vụ mô phỏng giả định. Trên tập validation năm 2022, U-Net được chọn với tỉ số RMSE so với persistence là 0,545. Đồ án khảo sát ba đợt không khí lạnh; trợ lý tinh chỉnh đạt 91% trên bộ đo tổng hợp 200 câu. Tài liệu ghi nhận 429 kiểm thử backend ngày 10/12/2026, cần chạy lại trên phiên bản hiện tại.

### 1.2. Hạn chế

Hệ thống còn phụ thuộc dữ liệu bên ngoài; hai mô hình chỉ chạy một seed, số đợt khảo sát còn ít và chưa dùng số đo trạm. Bộ đo trợ lý do AI sinh cần bổ sung câu hỏi thực được gán nhãn độc lập. Mô phỏng chưa thay thế dự báo, cảnh báo khí tượng chính thức. Ứng dụng di động chưa có giao diện mô phỏng tương đương web; đồng bộ tùy chọn, thông báo đẩy, kiểm thử đầu cuối, kiểm thử tải, đo thời gian suy luận và phục hồi tác vụ cần tiếp tục hoàn thiện.

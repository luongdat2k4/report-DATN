## 3.6. Xây dựng và áp dụng mô hình ConvLSTM

### 3.6.1. Cách xây dựng mô hình

ConvLSTM kết hợp bộ nhớ thời gian của LSTM với phép tích chập để giữ cấu trúc không gian [21]. Hai trạng thái đầu vào được xử lý lần lượt theo thứ tự thời gian, thay vì ghép chung theo kênh như ba kiến trúc trước.

Mỗi khung được ghép dữ liệu phụ trợ và hạ mẫu bằng tích chập, sau đó đi qua hai tầng ConvLSTM, mỗi tầng có 64 kênh ẩn. Đặc trưng cuối được nội suy về lưới gốc, ghép với khung hiện tại rồi giải mã thành phần thay đổi sáu giờ. Bộ nhớ được khởi tạo lại trong mỗi lần gọi mạng, chỉ truyền qua cửa sổ hai khung.

### 3.6.2. Huấn luyện và áp dụng

ConvLSTM sử dụng quy trình huấn luyện chung. Khi tinh chỉnh nhiều bước, kết quả mới được đưa vào cửa sổ tiếp theo, không giữ trạng thái nhớ xuyên suốt phiên. Theo hồ sơ bàn giao, mô hình đã được huấn luyện với hai seed và thử nạp, chạy mô phỏng trên máy chủ dự án.

### 3.6.3. Kết quả đầu ra và nhận xét

Đầu ra được quan sát theo chuỗi để đánh giá diễn biến vị trí, hình dạng và cường độ của các vùng khí tượng. Cửa sổ hai khung cung cấp thông tin biến đổi gần nhất; khả năng duy trì xu hướng ở hạn xa cần được kiểm tra bằng dữ liệu tham chiếu.

> **Ảnh cần chèn — Kết quả ConvLSTM theo thời gian:** Vẽ ba cột hạn 24, 48, 72 giờ và ba hàng ERA5, dự đoán ConvLSTM, sai số. Giữ chung thang màu giữa các hạn, ghi biến, đơn vị, thời điểm khởi tạo, seed và checkpoint. Lấy các mốc từ cùng một chuỗi mô phỏng thật.
>
> **Tên hình:** Kết quả mô phỏng của ConvLSTM và sai số so với ERA5 tại hạn 24, 48 và 72 giờ

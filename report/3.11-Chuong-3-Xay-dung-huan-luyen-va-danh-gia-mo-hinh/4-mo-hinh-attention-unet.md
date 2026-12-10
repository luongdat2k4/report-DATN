## 3.4. Xây dựng và áp dụng mô hình Attention U-Net

### 3.4.1. Cách xây dựng mô hình

Attention U-Net trong đồ án giữ cấu trúc mã hóa–giải mã của U-Net và bổ sung hai khối Transformer tại tầng đáy [18]. Cơ chế tự chú ý giúp các vị trí trên lưới đặc trưng trao đổi thông tin với nhau, bổ sung quan hệ không gian bên cạnh đặc trưng tích chập.

Sau ba mức hạ mẫu, lưới 18 × 21 với 256 kênh được chuyển thành chuỗi 378 vị trí, thêm mã hóa vị trí hai chiều và xử lý bằng bốn đầu chú ý trong mỗi khối. Đặc trưng sau xử lý được kết hợp trở lại nhánh giải mã. Đây là biến thể kết hợp CNN–Transformer; chú ý được đặt tại tầng đáy, không phải cổng trên các kết nối ngang.

### 3.4.2. Huấn luyện và áp dụng

Mạng sử dụng cùng cách tạo mẫu, chuẩn hóa và học phần thay đổi như U-Net. Theo hồ sơ bàn giao, Attention U-Net đã được huấn luyện với ba seed và thử nạp, chạy mô phỏng trên máy chủ dự án. Đầu ra được cập nhật và chạy lặp theo quy trình chung.

### 3.4.3. Kết quả đầu ra và nhận xét

Đầu ra được đối chiếu với ERA5 để xem mức giữ cấu trúc trường khí tượng và sai lệch khi chạy nhiều bước. Phần tự chú ý mở rộng cách kết hợp thông tin giữa các vùng; mức cải thiện cần được xác định từ kết quả thực nghiệm.

> **Ảnh cần chèn — Kết quả Attention U-Net:** Ghép ERA5, dự đoán và sai số ở hạn 24, 72 giờ, cùng biến và thời điểm khởi tạo với hình U-Net. Giữ thống nhất thang màu để dễ đối chiếu; ghi seed, checkpoint và đơn vị. Dùng đầu ra thật của một lần chạy cụ thể.
>
> **Tên hình:** Kết quả mô phỏng của Attention U-Net và sai số so với ERA5 tại hạn 24 và 72 giờ

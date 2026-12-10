## 3.5. Xây dựng và áp dụng mô hình Swin U-Net

### 3.5.1. Cách xây dựng mô hình

Swin U-Net sử dụng kiến trúc mã hóa–giải mã với cơ chế chú ý cửa sổ dịch chuyển [19], [20]. Đầu vào được chia thành các patch 2 × 2, xử lý qua ba mức đặc trưng 48, 96 và 192 kênh. Mỗi mức gồm hai khối, số đầu chú ý lần lượt là 3, 6 và 12.

Tự chú ý được tính trong cửa sổ 4 × 4; việc dịch chuyển cửa sổ giữa các khối giúp trao đổi thông tin giữa những vùng lân cận. Nhánh giải mã mở rộng patch, kết hợp kết nối ngang và nhánh tích chập nông để khôi phục chi tiết. Lưới được đệm lên 160 × 192, sau đó cắt đầu ra về 141 × 161.

### 3.5.2. Huấn luyện và áp dụng

Swin U-Net sử dụng cùng kho dữ liệu và mục tiêu học phần thay đổi sáu giờ như các mô hình còn lại. Theo hồ sơ bàn giao, mô hình đã được huấn luyện với seed 42 và thử chạy mô phỏng. Việc chia patch nằm bên trong mạng, còn định dạng dữ liệu và cơ chế chạy nhiều bước được giữ thống nhất.

### 3.5.3. Kết quả đầu ra và nhận xét

Kết quả được xem xét ở khả năng khôi phục trường liên tục sau xử lý patch, nhất là tại các vùng biến thiên rõ. Đối chiếu nhiều hạn giúp quan sát mức làm mượt và sự tích lũy sai số.

> **Ảnh cần chèn — Kết quả Swin U-Net:** Ghép ba cột ERA5, dự đoán và sai số ở hạn 24, 72 giờ. Dùng cùng trường hợp và thang màu với các hình trước; chỉ hiển thị lưới gốc sau cắt đệm. Ghi seed 42, checkpoint, biến và đơn vị theo lần chạy gốc.
>
> **Tên hình:** Kết quả mô phỏng của Swin U-Net và sai số so với ERA5 tại hạn 24 và 72 giờ

## 3.3. Xây dựng và áp dụng mô hình U-Net

### 3.3.1. Cách xây dựng mô hình

U-Net được xây dựng theo kiến trúc mã hóa–giải mã có kết nối ngang [5]. Nhánh mã hóa thu gọn lưới để học đặc trưng ở nhiều mức, còn nhánh giải mã khôi phục độ phân giải. Các kết nối ngang bổ sung chi tiết không gian từ nhánh mã hóa cho quá trình khôi phục.

Mạng sử dụng ba mức hạ mẫu, với số kênh đặc trưng 32, 64, 128 và 256. Mỗi khối kết hợp tích chập 3 × 3, chuẩn hóa nhóm và hàm kích hoạt SiLU. Lưới đầu vào được đệm từ 141 × 161 lên 144 × 168; đầu ra được cắt về kích thước gốc và biểu diễn phần thay đổi của từng biến sau sáu giờ.

> **Ảnh cần chèn — Kiến trúc U-Net:** Vẽ mạng hình chữ U gồm nhánh mã hóa, tầng đáy và nhánh giải mã; ghi các mức kênh 32–64–128–256 và các kết nối ngang. Đầu vào là hai trạng thái cùng dữ liệu phụ trợ, đầu ra là phần thay đổi trên lưới 141 × 161. Thể hiện bước đệm và cắt lưới.
>
> **Tên hình:** Kiến trúc U-Net cho mô phỏng trường khí tượng

### 3.3.2. Huấn luyện và áp dụng

U-Net được huấn luyện qua hai giai đoạn: học một bước và tinh chỉnh ba bước. Khi suy luận, phần thay đổi được hoàn nguyên rồi dùng để cập nhật trạng thái hiện tại. Cặp trạng thái mới tiếp tục được đưa vào mạng để tạo chuỗi mô phỏng.

Theo hồ sơ bàn giao, U-Net phiên bản 1.0.0 đã được triển khai cho chức năng mô phỏng từ ngày 08/12/2026. Cùng một mạng được sử dụng cho chuỗi đối chứng và chuỗi có điều chỉnh trong kịch bản what-if.

### 3.3.3. Kết quả đầu ra và nhận xét

Theo ghi nhận thử nghiệm của dự án, kịch bản SHOCK tăng nhiệt độ Hà Nội thêm 2 °C được thực hiện với dự báo nền bắt đầu lúc 18 giờ UTC ngày 07/12/2026. Chênh lệch so với nền được ghi nhận khoảng +1,04 °C sau sáu giờ và +0,14 °C sau 72 giờ; trường hợp không điều chỉnh có sai khác tối đa bằng không. Các số liệu này chưa được đối chiếu với kết quả chạy gốc và chỉ minh họa phản ứng của kịch bản, không dùng để kết luận độ chính xác trên tập test.

<!-- Nguồn: Back_End/ai-training/README.md, phần chạy thử SHOCK.
Đối chiếu log và kết quả gốc trước khi chốt số liệu trong bản nộp. -->

> **Ảnh cần chèn — Kết quả U-Net:** Ghép ba cột ERA5, dự đoán U-Net và sai số tại cùng thời điểm; dùng hai hàng cho hạn 24 và 72 giờ. Chọn một biến, chẳng hạn nhiệt độ 2 m; ghi đơn vị, thời điểm khởi tạo và checkpoint. Hai cột nhiệt độ dùng chung thang màu, cột sai số dùng thang màu có tâm 0. Lấy dữ liệu từ lần đánh giá gốc.
>
> **Tên hình:** Kết quả mô phỏng của U-Net và sai số so với ERA5 tại hạn 24 và 72 giờ

Ở hai mốc được ghi nhận, chênh lệch nhiệt độ giảm về hạn xa. Độ chính xác khí tượng cần được nhận xét riêng từ trường dự đoán và ERA5 tương ứng.

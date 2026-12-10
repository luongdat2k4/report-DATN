## 3.1. Bài toán và quy trình thực hiện

WeatherTwin AI sử dụng các mô hình học sâu để mô phỏng diễn biến thời tiết khi thay đổi điều kiện ban đầu. Thành phần này phục vụ chức năng mô phỏng giả định; dự báo thông thường trên bản đồ và tại địa điểm được lấy từ Open-Meteo.

Mỗi lần dự đoán nhận hai trạng thái khí tượng liên tiếp cách nhau sáu giờ, kèm dữ liệu địa hình, mặt nạ đất–biển và đặc trưng thời gian. Mạng học phần thay đổi của các biến so với trạng thái hiện tại, sau đó cập nhật thành trạng thái sau sáu giờ. Kết quả được đưa trở lại đầu vào để chạy tiếp; chuỗi 72 giờ gồm 12 bước dự đoán.

Quy trình thực hiện gồm thu thập ERA5, tiền xử lý và tạo mẫu, xây dựng bốn kiến trúc, huấn luyện và kiểm tra đầu ra. Các mô hình dùng chung dữ liệu và mục tiêu học, nhưng khác cách khai thác thông tin không gian, thời gian.

> **Ảnh cần chèn — Quy trình xây dựng mô hình:** Vẽ sơ đồ ERA5 → Tiền xử lý → Chia dữ liệu, tạo mẫu → Bốn mô hình → Huấn luyện → Đánh giá → Xuất gói mô hình. Thêm nhánh minh họa hai trạng thái 00 và 06 giờ tạo kết quả 12 giờ, rồi dùng cặp 06–12 giờ để dự đoán 18 giờ.
>
> **Tên hình:** Quy trình xây dựng, huấn luyện và đánh giá mô hình mô phỏng thời tiết

Khi chạy what-if, cùng một mô hình tạo chuỗi đối chứng và chuỗi có điều chỉnh. Chênh lệch hoặc tỉ số giữa hai chuỗi, tùy đại lượng, được kết hợp với dự báo nền để tạo kết quả tại địa điểm. Chế độ SHOCK áp thay đổi một lần ở đầu chuỗi, còn SUSTAINED duy trì các chỉ số được điều chỉnh sau mỗi bước sáu giờ.

## 3.2. Nguồn dữ liệu và tiền xử lý

### 3.2.1. Nguồn dữ liệu và phạm vi sử dụng

Đồ án sử dụng ERA5, bộ dữ liệu tái phân tích khí tượng của Trung tâm Dự báo thời tiết hạn vừa châu Âu (ECMWF) [3]. Quy trình thu thập hỗ trợ Copernicus Climate Data Store và bản sao ARCO-ERA5 trên Google Cloud, lưu dữ liệu thành các tệp NetCDF theo tháng. Theo hồ sơ triển khai, bốn mô hình sử dụng cùng kho dữ liệu giai đoạn 2018–2024.

Miền tính toán nằm trong khoảng 0–35° vĩ Bắc, 90–130° kinh Đông, độ phân giải 0,25°, tương ứng lưới 141 × 161. Miền này bao phủ Việt Nam và vùng xung quanh để cung cấp ngữ cảnh không gian; kết quả đánh giá được tổng hợp riêng trong lãnh thổ Việt Nam. Các biến bề mặt được trình bày tại Bảng 30.

**Bảng 30: Các biến bề mặt trong trạng thái mô phỏng**

| **Ký hiệu** | **Đại lượng** | **Đơn vị sau chuyển đổi** |
|---|---|---|
| t2m | Nhiệt độ không khí ở độ cao 2 m | °C |
| d2m | Nhiệt độ điểm sương ở độ cao 2 m | °C |
| u10 | Thành phần gió hướng đông ở độ cao 10 m | m/s |
| v10 | Thành phần gió hướng bắc ở độ cao 10 m | m/s |
| msl | Khí áp quy về mực nước biển | hPa |
| tp | Cường độ mưa trung bình sáu giờ | mm/h |
| tcc | Tổng lượng mây | % |

Quy trình cũng hỗ trợ các biến tại mực 850 và 500 hPa. Độ ẩm tương đối và tốc độ gió được tính từ các biến liên quan để phục vụ hiển thị, đánh giá.

> **Ảnh cần chèn — Phạm vi dữ liệu ERA5:** Vẽ bản đồ miền 0–35°B, 90–130°Đ, khoanh khung miền đầu vào và tô rõ lãnh thổ Việt Nam. Ghi độ phân giải 0,25°, kích thước 141 × 161 và chú giải phân biệt miền tính toán với vùng đánh giá.
>
> **Tên hình:** Miền dữ liệu ERA5 và phạm vi đánh giá tại Việt Nam

### 3.2.2. Tiền xử lý dữ liệu

Các tệp NetCDF được đọc bằng xarray, thống nhất chiều thời gian và tọa độ, sau đó lấy các mốc 00, 06, 12 và 18 giờ UTC. Nhiệt độ được đổi từ kelvin sang °C, khí áp từ Pa sang hPa, lượng mây từ tỉ phần sang phần trăm. Mưa theo giờ được đổi sang mm và tổng hợp thành cường độ trung bình sáu giờ.

Giá trị thiếu hoặc không hữu hạn được thay bằng trung bình tháng tại cùng biến, cùng ô lưới; nếu vẫn không xác định thì dùng giá trị không. Mưa được giới hạn không âm và biến đổi log1p để giảm chênh lệch giữa các mức mưa. Các biến và phần thay đổi sáu giờ được chuẩn hóa bằng thống kê tính trên tập huấn luyện, dùng lại khi đánh giá và suy luận.

Mặt nạ đất–biển và độ cao địa hình được ghép cùng trường khí tượng khi có dữ liệu tương ứng. Cách điền thiếu có thể làm mượt biến động và sử dụng mốc sau thời điểm đang xét; các cửa sổ mưa ở đầu kho cũng cần được kiểm tra do có thể chưa đủ sáu giờ.

### 3.2.3. Phân chia dữ liệu và tạo mẫu

Dữ liệu được chia theo thời gian như Bảng 31. Tập validation dùng để theo dõi quá trình học và chọn trọng số, còn tập test dùng để đánh giá sau huấn luyện.

**Bảng 31: Phân chia dữ liệu theo thời gian của kho thực nghiệm được ghi nhận**

| **Tập dữ liệu** | **Khoảng thời gian** | **Mục đích** |
|---|---|---|
| Huấn luyện | 2018–2021 | Học trọng số và tính thống kê chuẩn hóa |
| Validation | 2022 | Theo dõi huấn luyện, chọn checkpoint |
| Test | 2023–2024 | Đánh giá mô hình sau huấn luyện |

Một mẫu gồm hai trạng thái cách nhau sáu giờ và trạng thái kế tiếp làm mục tiêu, chẳng hạn 00–06 giờ → 12 giờ. Mẫu chỉ được tạo khi đủ các mốc liên tiếp và toàn bộ cửa sổ thuộc cùng một tập. Với bảy biến bề mặt, hai trường tĩnh và bốn đặc trưng thời gian, đầu vào có 20 kênh, đầu ra có bảy kênh phần thay đổi; số kênh tăng tương ứng khi bổ sung biến tầng cao.

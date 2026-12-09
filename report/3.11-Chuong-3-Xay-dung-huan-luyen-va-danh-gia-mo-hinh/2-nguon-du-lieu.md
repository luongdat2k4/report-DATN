## 3.2. Nguồn dữ liệu và đặc điểm dữ liệu

### 3.2.1. Lựa chọn dữ liệu ERA5

Dữ liệu nghiên cứu được tổ chức từ ERA5, bộ dữ liệu tái phân tích của ECMWF [3]. Dữ liệu tái phân tích kết hợp mô hình khí tượng với thông tin quan trắc để xây dựng chuỗi trạng thái khí quyển nhất quán. Đặc điểm dữ liệu theo lưới và theo thời gian phù hợp với cách biểu diễn đầu vào của các mạng học sâu trong đồ án.

Quy trình thu thập hỗ trợ nguồn Copernicus Climate Data Store và bản phân phối ARCO-ERA5 trên Google Cloud. Dữ liệu được đưa về cùng bố cục trước khi tiền xử lý. Khi thay đổi nguồn tải, vẫn phải kiểm tra đơn vị, tọa độ, mốc thời gian và ý nghĩa tích lũy của biến mưa để tránh tạo khác biệt không chủ ý giữa các thực nghiệm.

ERA5 được dùng làm dữ liệu tham chiếu cho việc học và đánh giá tiến triển trạng thái. Dữ liệu lịch sử Open-Meteo Archive có thể bổ sung đối chiếu tại các địa điểm, nhưng không được mô tả là phép kiểm chứng độc lập bằng trạm đo nếu chưa có bằng chứng về nguồn và tính độc lập. Việc sử dụng hai nguồn có liên hệ với tái phân tích phải được nêu khi diễn giải kết quả.

### 3.2.2. Miền không gian và độ phân giải

Miền tính toán mặc định trải từ 0 đến 35 độ vĩ Bắc và từ 90 đến 130 độ kinh Đông. Với khoảng cách lưới 0,25 độ và có cả hai biên, miền gồm 141 hàng và 161 cột. Miền bao phủ Việt Nam cùng phần không gian xung quanh để cung cấp ngữ cảnh cho quá trình học tương tác khí tượng.

Vùng đánh giá chính được xác định bằng mặt nạ các ô có tâm nằm trong ranh giới Việt Nam theo dữ liệu địa lý của hệ thống. Số ô hợp lệ phải được ghi từ mặt nạ thực tế của lần chạy. Điểm số trên toàn miền là thông tin bổ sung, không thay thế điểm số trong vùng quan tâm.

Độ phân giải góc 0,25 độ không đồng nghĩa mọi ô có cùng diện tích hoặc mọi vị trí đều có cùng độ phân giải theo kilômét. Khi hiển thị kết quả cho xã, phường hoặc địa điểm cụ thể, phép lấy giá trị từ lưới không tạo thêm chi tiết khí tượng ở quy mô nhỏ hơn lưới gốc.

### 3.2.3. Các biến khí tượng sử dụng

Bảy biến bề mặt và vai trò của chúng được tổng hợp tại Bảng 30. Đơn vị trong bảng là đơn vị sau chuyển đổi, dùng trong kho dữ liệu phục vụ mô hình.

**Bảng 30: Các biến bề mặt trong trạng thái mô phỏng**

| Ký hiệu | Đại lượng | Đơn vị | Vai trò |
|---|---|---|---|
| t2m | Nhiệt độ không khí ở độ cao 2 m | °C | Trạng thái nhiệt và chỉ số nhiệt độ |
| d2m | Nhiệt độ điểm sương ở độ cao 2 m | °C | Kết hợp với nhiệt độ để suy ra độ ẩm tương đối |
| u10 | Thành phần gió theo hướng đông ở độ cao 10 m | m/s | Mô tả gió và suy ra tốc độ gió |
| v10 | Thành phần gió theo hướng bắc ở độ cao 10 m | m/s | Mô tả gió và suy ra tốc độ gió |
| msl | Khí áp quy về mực nước biển | hPa | Trạng thái khí áp |
| tp | Cường độ mưa trung bình trong cửa sổ sáu giờ | mm/h | Trạng thái mưa, biến đổi logarit trước chuẩn hóa |
| tcc | Tổng lượng mây | % | Trạng thái mây |

Khi bổ sung tầng cao, các đại lượng gồm độ cao địa thế vị, nhiệt độ, gió theo hai thành phần và độ ẩm riêng tại từng mực áp suất. Dữ liệu tĩnh gồm mặt nạ đất–biển và độ cao địa hình, dùng để cung cấp bối cảnh không gian không thay đổi theo thời gian. Danh sách biến thực tế được lưu cùng kho dữ liệu và gói mô hình để bảo đảm thứ tự kênh nhất quán.

### 3.2.4. Phạm vi thời gian theo cấu hình hiện có

Cấu hình dữ liệu gốc sử dụng giai đoạn 2010–2024 và chia theo thời gian. Tuy nhiên, cấu hình riêng của Swin U-Net đang thu hẹp tập train về 2018–2021. Bảng 31 thể hiện phạm vi khai báo hiện tại, chưa phải xác nhận dữ liệu đã tải đủ hoặc các lần huấn luyện đã hoàn thành.

**Bảng 31: Phân chia thời gian trong các cấu hình mô hình**

| Mô hình | Tập train | Tập validation | Tập test |
|---|---|---|---|
| U-Net | 2010–2021 | 2022 | 2023–2024 |
| Attention U-Net | 2010–2021 | 2022 | 2023–2024 |
| Swin U-Net | 2018–2021 | 2022 | 2023–2024 |
| ConvLSTM | 2010–2021 | 2022 | 2023–2024 |

Các khoảng thời gian bắt đầu lúc 00 giờ ngày đầu năm và kết thúc lúc 18 giờ ngày cuối năm theo UTC. Số mẫu học hợp lệ còn phụ thuộc dữ liệu có sẵn, tính liên tục của chuỗi và số bước rollout. Vì chưa có bản thống kê kho dữ liệu của đợt thực nghiệm được xác nhận, chương này không suy ra số mẫu thực tế từ số năm cấu hình.

Khác biệt thời gian train là yếu tố ảnh hưởng trực tiếp đến khả năng so sánh. Khi đánh giá ảnh hưởng riêng của kiến trúc, cần có một đợt chạy dùng cùng khoảng dữ liệu. Nếu giữ nguyên cấu hình hiện tại, kết quả phải được diễn giải là so sánh các phương án với điều kiện huấn luyện khác nhau.

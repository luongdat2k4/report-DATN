## 3.6. Mô hình ConvLSTM

### 3.6.1. Thiết kế mô hình

ConvLSTM kết hợp bộ nhớ theo thời gian của Long Short-Term Memory (LSTM) với phép tích chập trên bản đồ đặc trưng [21]. Mô hình được lựa chọn để đối chiếu cách xử lý tuần tự hai khung thời tiết với các mạng ghép hai mốc rồi xử lý chung theo kênh. Các cổng nhớ sử dụng tích chập, giúp duy trì cấu trúc không gian trong quá trình cập nhật trạng thái ẩn.

Đầu vào bên ngoài vẫn tuân theo hợp đồng chung. Bên trong mạng, hai trạng thái được tách và sắp lại theo thứ tự từ thời điểm trước đó sáu giờ đến thời điểm hiện tại. Dữ liệu tĩnh và bốn đặc trưng thời gian của mẫu được ghép vào từng khung; bản cài đặt sử dụng cùng nhóm kênh bổ sung này cho cả hai khung. Mỗi khung đi qua lớp tích chập hạ mẫu hệ số hai trước khi được xử lý bởi hai tầng ConvLSTM, mỗi tầng có 64 kênh ẩn.

Trạng thái ẩn và trạng thái ô nhớ được cập nhật lần lượt qua hai khung. Đặc trưng cuối được nội suy về lưới gốc, ghép với khung hiện tại rồi giải mã thành phần dư sáu giờ. Lớp đầu ra được khởi tạo bằng không. Với cấu hình bề mặt, đầu ra có bảy kênh; danh sách 17 biến tạo đầu ra 17 kênh tương ứng.

Bộ nhớ được khởi tạo lại trong mỗi lần xử lý cửa sổ hai khung. Khi rollout, mô hình nhận cặp trạng thái gần nhất nhưng không duy trì trực tiếp trạng thái ẩn qua toàn phiên. Vì vậy, phiên bản này là mô hình dùng bộ nhớ trong cửa sổ ngắn, chưa phải mạng duy trì bộ nhớ xuyên suốt nhiều ngày mô phỏng.

> **Cần bổ sung hình — Kiến trúc ConvLSTM thực hiện:** tách hai khung → ghép dữ liệu bổ sung → hạ mẫu hệ số hai → hai tầng ConvLSTM 64 kênh → nâng mẫu, ghép khung hiện tại → phần dư. Thể hiện đường truyền bộ nhớ qua hai khung và vị trí khởi tạo lại bộ nhớ theo cửa sổ.

### 3.6.2. Huấn luyện

ConvLSTM kế thừa phạm vi train 2010–2021, validation 2022 và test 2023–2024. Cấu hình dành tối đa hai seed cho đợt so sánh, thấp hơn giới hạn ba seed của các mô hình khác. Tài liệu quy trình định hướng giảm ngân sách dò cho phương án này, nhưng số lượt dò và số lần chạy thực tế chưa được xác nhận.

Bảng 36 tổng hợp cấu hình hai giai đoạn. Số bước rollout trong bảng là số lần cập nhật trạng thái khí tượng để tính loss; mỗi bước đó vẫn xử lý một cửa sổ gồm hai khung, không phải chuỗi đầu vào dài một hoặc ba khung.

**Bảng 36: Cấu hình huấn luyện ConvLSTM hiện có**

| Thông số | Học một bước | Tinh chỉnh nhiều bước |
|---|---|---|
| Số khung trong mỗi lần gọi mạng | 2 | 2 |
| Số epoch tối đa | 40 | 10 |
| Batch size | 16 | 8 |
| Learning rate ban đầu | 0,001 | 0,0003 |
| Optimizer | AdamW | AdamW |
| Số bước rollout tính loss | 1 | 3 |
| Số epoch chờ dừng sớm | 6 | 4 |
| Khởi tạo | Trọng số ban đầu | Checkpoint tốt nhất giai đoạn một |
| Ngân sách seed | Tối đa hai seed cho đợt so sánh | Tiếp tục theo seed tương ứng |

Chưa có log để xác định số epoch hoàn tất, checkpoint được chọn hoặc mức cải thiện sau tinh chỉnh. Xử lý tuần tự tạo khác biệt về cách tính toán, nhưng không đủ để khẳng định mô hình chậm hơn trong điều kiện triển khai cụ thể. Nhận xét về thời gian và bộ nhớ cần dựa trên phép đo cùng thiết bị, batch size và số biến.

> **Cần bổ sung hình — Diễn biến huấn luyện ConvLSTM:** loss và điểm chọn checkpoint của từng seed hoàn tất, phân biệt hai giai đoạn; ghi rõ số seed thực có khi tổng hợp độ biến thiên.

### 3.6.3. Đánh giá và nhận xét

ConvLSTM đã được cài đặt và có cấu hình huấn luyện, còn kết quả test theo biến và hạn chưa được xác nhận trong hồ sơ hiện tại. Vì vậy chưa có căn cứ xếp hạng so với ba mô hình còn lại hoặc khẳng định lợi ích của bộ nhớ thời gian. Kết quả cuối cùng cần đối chiếu persistence và khí hậu trên cùng mốc khởi tạo, vùng và tập biến.

Ưu điểm về mặt tổ chức là hai khung được xử lý đúng thứ tự thời gian và đặc trưng không gian được duy trì trong trạng thái nhớ. Giới hạn của phiên bản thực hiện là cửa sổ chỉ có hai khung và bộ nhớ khởi tạo lại sau mỗi lần gọi mạng. Thực nghiệm cần kiểm tra liệu cách biểu diễn này có giúp duy trì xu hướng khi rollout hay vẫn làm tăng sai số ở hạn xa.

Đối với what-if, cần đánh giá phản ứng sau thay đổi ban đầu và mức ổn định khi áp duy trì. Số seed thấp hơn cũng giới hạn mức độ chắc chắn khi so sánh độ biến thiên giữa các lần chạy. Khi chưa có kết quả của chính ConvLSTM, không sử dụng kết quả U-Net để đại diện cho hành vi của mô hình này.

> **Cần bổ sung hình — Kết quả ConvLSTM:** đồ thị RMSE, ACC theo biến và hạn; bản đồ dự đoán, tham chiếu, sai số cho cùng trường hợp đánh giá của bốn mô hình. Chỉ trình bày độ lệch chuẩn khi có đủ nhiều lần chạy và công bố số seed thực tế.

## 3.4. Mô hình Attention U-Net

### 3.4.1. Thiết kế mô hình

Attention U-Net được xây dựng để bổ sung khả năng kết hợp thông tin giữa các vị trí xa nhau trên nền mạng tích chập. Phiên bản của đồ án giữ cấu trúc mã hóa–giải mã, các mức kênh và kết nối ngang của U-Net, đồng thời đặt hai khối Transformer tại tầng đáy. Cơ chế tự chú ý tham khảo Transformer [18]; tên Attention U-Net trong chương chỉ biến thể lai cụ thể này, không chỉ mô hình có attention gate tại từng kết nối ngang.

Sau ba mức hạ mẫu, đặc trưng đáy có kích thước 18 × 21 với 256 kênh. Các vị trí trên lưới được chuyển thành chuỗi, bổ sung thông tin vị trí rồi xử lý qua hai khối Transformer, mỗi khối có bốn đầu chú ý. Đặc trưng sau chú ý được chuyển lại thành lưới để tiếp tục giải mã. Nhờ đặt attention trên lưới thu nhỏ, mô hình bổ sung trao đổi thông tin toàn tầng đáy mà không áp tự chú ý toàn cục trực tiếp trên 141 × 161 ô.

Đầu vào vẫn ghép hai trạng thái theo kênh cùng dữ liệu tĩnh, thời gian; đầu ra là phần dư của cùng danh sách biến. Mô hình dùng quy tắc đệm lưới lên 144 × 168 và cắt về kích thước ban đầu như U-Net. Điểm thay đổi chính nằm ở khối xử lý tầng đáy, còn thông tin chi tiết tiếp tục truyền qua các kết nối ngang. Việc attention có cải thiện dự đoán hay không phải được xác định từ thực nghiệm, không suy ra trực tiếp từ khả năng trao đổi thông tin.

> **Cần bổ sung hình — Kiến trúc Attention U-Net thực hiện:** nền U-Net, lưới đáy 18 × 21 → chuỗi 378 vị trí → thông tin vị trí → hai khối Transformer bốn đầu → khôi phục lưới → giải mã. Làm rõ attention nằm tại tầng đáy.

### 3.4.2. Huấn luyện

Attention U-Net sử dụng khoảng train 2010–2021, validation 2022 và test 2023–2024 trong cấu hình. Bảng 34 tổng hợp các thông số kế thừa cho hai giai đoạn; khác biệt kiến trúc là hai khối Transformer tại tầng đáy. Chưa có log xác nhận cấu hình sau dò, số epoch hoàn tất, mức bộ nhớ hay checkpoint thực sự được chọn.

**Bảng 34: Cấu hình huấn luyện Attention U-Net hiện có**

| Thông số | Học một bước | Tinh chỉnh nhiều bước |
|---|---|---|
| Số epoch tối đa | 40 | 10 |
| Batch size | 16 | 8 |
| Learning rate ban đầu | 0,001 | 0,0003 |
| Optimizer | AdamW | AdamW |
| Số bước rollout tính loss | 1 | 3 |
| Số epoch chờ dừng sớm | 6 | 4 |
| Khởi tạo | Trọng số ban đầu | Checkpoint tốt nhất giai đoạn một |
| Ngân sách seed | Tối đa ba seed cho đợt so sánh | Tiếp tục theo seed tương ứng |

Việc theo dõi huấn luyện cần làm rõ bổ sung Transformer có thay đổi khoảng cách giữa train loss và validation loss, cũng như điểm rollout nhiều bước hay không. Thời gian mỗi epoch và bộ nhớ cần được lấy từ hồ sơ chạy trên cùng thiết bị nếu dùng để so sánh với U-Net. Hiện các nội dung này chưa có phép đo được xác minh.

> **Cần bổ sung hình — Diễn biến huấn luyện Attention U-Net:** loss và điểm chọn checkpoint từ log của hai giai đoạn; ghi seed, epoch được chọn và điều kiện phần cứng.

### 3.4.3. Đánh giá và nhận xét

Cài đặt và cấu hình Attention U-Net đã có, còn kết quả test theo biến và hạn chưa được xác nhận từ tệp thực nghiệm. Do đó chưa có cơ sở khẳng định khối attention làm giảm RMSE, tăng ACC hoặc cải thiện độ ổn định so với U-Net. Các kết quả so sánh chỉ có ý nghĩa khi hai phương án được chấm trên cùng mốc khởi tạo, cùng tập biến và vùng đánh giá.

Nội dung cần kiểm chứng là khả năng giữ cấu trúc trường trên phạm vi rộng và tốc độ tăng sai số khi rollout. Đồng thời cần quan sát xem cải thiện ở cấu trúc lớn, nếu có, có đi kèm suy giảm chi tiết cục bộ hay chi phí thực thi cao hơn hay không. Đối với what-if, attention tại tầng đáy không tự bảo đảm sự lan truyền phù hợp vật lý; phải kiểm tra chênh lệch của hai chuỗi theo từng kịch bản cụ thể.

> **Cần bổ sung hình — Kết quả Attention U-Net:** RMSE và ACC theo biến, hạn so với đối chứng; trường dự đoán, tham chiếu và sai số ở một trường hợp chung với U-Net. Chỉ bổ sung bản đồ what-if khi đã có kết quả của chính mô hình này.

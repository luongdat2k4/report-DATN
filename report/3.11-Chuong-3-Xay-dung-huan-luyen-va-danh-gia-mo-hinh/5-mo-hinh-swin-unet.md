## 3.5. Mô hình Swin U-Net

### 3.5.1. Thiết kế mô hình

Swin U-Net sử dụng cơ chế tự chú ý theo cửa sổ dịch chuyển của Swin Transformer [19] trong cấu trúc mã hóa–giải mã tham khảo Swin-Unet [20]. Mục đích lựa chọn là khảo sát một cách biểu diễn không gian dựa trên patch và attention phân cấp. Hai trạng thái thời tiết vẫn được ghép theo kênh; khác biệt chính nằm ở cách xử lý quan hệ không gian bên trong mạng.

Đầu vào được chia thành patch 2 × 2 và đưa về không gian nhúng 48 chiều. Ba mức đặc trưng có chiều 48, 96 và 192, mỗi mức gồm hai khối xử lý với số đầu chú ý lần lượt 3, 6 và 12. Attention được tính trong cửa sổ 4 × 4; việc dịch chuyển cửa sổ giữa các khối cho phép các vùng trước đó thuộc cửa sổ khác nhau trao đổi thông tin. Hợp nhất patch giảm độ phân giải khi mã hóa, còn mở rộng patch khôi phục độ phân giải khi giải mã.

Các kết nối ngang kết hợp đặc trưng giữa hai nhánh. Phiên bản thực hiện còn bổ sung nhánh tích chập nông và khối tinh chỉnh ở gần đầu ra nhằm cung cấp thông tin chi tiết ở độ phân giải cao. Đây là biến thể phục vụ hồi quy khí tượng, có thành phần tích chập bổ sung so với hướng kiến trúc Transformer thuần trong tài liệu tham khảo.

Lưới đầu vào được đệm từ 141 × 161 lên 160 × 192 để phù hợp tổ chức patch và cửa sổ qua các mức, sau đó cắt đầu ra về lưới gốc. Đầu ra là bảy hoặc 17 kênh phần dư, tùy dữ liệu thực dùng. Phần đệm phục vụ tính toán nội bộ, không mở rộng miền khí tượng được đánh giá.

> **Cần bổ sung hình — Kiến trúc Swin U-Net thực hiện:** patch 2 × 2 → ba mức 48–96–192 → giải mã, kết nối ngang → ghép nhánh tích chập nông → đầu ra. Minh họa cửa sổ 4 × 4 và cửa sổ dịch chuyển, ghi kích thước đệm 160 × 192.

### 3.5.2. Huấn luyện

Khác với ba cấu hình còn lại, `swin_unet.yaml` đặt khoảng train từ 2018 đến 2021; validation vẫn là năm 2022 và test là 2023–2024. Đây là khác biệt về độ dài lịch sử huấn luyện, không phải thay đổi tập test. Nếu sử dụng cấu hình này để báo cáo, kết quả phản ánh đồng thời ảnh hưởng của kiến trúc và phạm vi dữ liệu train.

Các thông số còn lại kế thừa thiết lập hai giai đoạn như Bảng 35. Chưa có hồ sơ thực chạy để xác nhận việc áp dụng đủ cấu hình, số lần dò, số seed hoàn tất hoặc checkpoint cuối cùng.

**Bảng 35: Cấu hình huấn luyện Swin U-Net hiện có**

| Thông số | Học một bước | Tinh chỉnh nhiều bước |
|---|---|---|
| Khoảng train | 2018–2021 | Cùng khoảng train |
| Số epoch tối đa | 40 | 10 |
| Batch size | 16 | 8 |
| Learning rate ban đầu | 0,001 | 0,0003 |
| Optimizer | AdamW | AdamW |
| Số bước rollout tính loss | 1 | 3 |
| Số epoch chờ dừng sớm | 6 | 4 |
| Khởi tạo | Trọng số ban đầu | Checkpoint tốt nhất giai đoạn một |
| Ngân sách seed | Tối đa ba seed cho đợt so sánh | Tiếp tục theo seed tương ứng |

Khi bổ sung kết quả, cần ghi rõ thống kê chuẩn hóa được tính từ khoảng train riêng của mô hình và công bố số mẫu hợp lệ thực dùng. Đồ thị huấn luyện cần thể hiện riêng loss và điểm rollout chọn checkpoint để tránh đồng nhất cải thiện một bước với cải thiện chuỗi dài. Chưa có căn cứ mô tả tốc độ hội tụ hay lợi ích của tinh chỉnh trong bản sao hiện tại.

> **Cần bổ sung hình — Diễn biến huấn luyện Swin U-Net:** loss, điểm chọn checkpoint và ranh giới hai giai đoạn từ log; ghi train 2018–2021, seed, epoch được chọn.

### 3.5.3. Đánh giá và nhận xét

Swin U-Net đã có cài đặt và cấu hình, nhưng chưa có tệp test được xác minh để công bố sai số theo biến, hạn hoặc so sánh định lượng với đối chứng. Cơ chế cửa sổ dịch chuyển cung cấp một cách kết hợp thông tin giữa vùng lân cận; mức cải thiện thực tế đối với các trường khí tượng vẫn cần được kiểm tra.

Kết quả cần làm rõ khả năng giữ cấu trúc trên nhiều quy mô, mức làm mượt tại biên patch và chất lượng khôi phục trường liên tục. Với chuỗi dài, cần kiểm tra sai số tích lũy và hiện tượng bất thường ở gần biên miền. Với what-if, phải theo dõi chênh lệch trong và ngoài vùng điều chỉnh để xác định hành vi của chính phiên bản đã huấn luyện.

Ngay cả khi có sai số test thấp hơn hoặc cao hơn các mô hình khác, chưa thể quy toàn bộ khác biệt cho kiến trúc vì Swin U-Net có khoảng train ngắn hơn. Kết luận riêng về kiến trúc cần thực nghiệm được kiểm soát trên cùng dữ liệu và ngân sách. Thời gian suy luận, bộ nhớ và độ ổn định cũng chỉ được đưa vào nhận xét sau khi có phép đo tương ứng.

> **Cần bổ sung hình — Kết quả Swin U-Net:** chỉ số theo biến, hạn và bản đồ dự đoán–tham chiếu–sai số. Ghi rõ khoảng train riêng trong chú giải điều kiện thực nghiệm; kiểm tra chi tiết không gian gần ranh giới patch và biên miền khi có dấu hiệu bất thường.

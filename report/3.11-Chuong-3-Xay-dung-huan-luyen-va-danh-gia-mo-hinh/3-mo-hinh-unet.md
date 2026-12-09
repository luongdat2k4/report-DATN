## 3.3. Mô hình U-Net

### 3.3.1. Thiết kế mô hình

U-Net được lựa chọn làm phương án cơ sở nhờ cấu trúc mã hóa–giải mã và các kết nối ngang, cho phép kết hợp đặc trưng không gian ở nhiều độ phân giải [5]. Trong bài toán khí tượng, nhánh mã hóa học cấu trúc trên phạm vi ngày càng rộng, còn nhánh giải mã khôi phục trường dự đoán về lưới gốc. Hai trạng thái thời tiết được ghép theo kênh, vì vậy quan hệ thời gian được học thông qua tích chập trên các kênh đầu vào.

Phiên bản cài đặt sử dụng 32 kênh cơ sở và ba mức hạ mẫu, tạo các mức đặc trưng 32, 64, 128 và 256 kênh. Các khối xử lý gồm tích chập 3 × 3, chuẩn hóa nhóm (Group Normalization), kích hoạt SiLU và đường truyền dư. Kết nối ngang đưa đặc trưng từ nhánh mã hóa sang mức tương ứng của nhánh giải mã để bổ sung chi tiết không gian bị suy giảm khi hạ mẫu.

Lưới 141 × 161 được đệm lên 144 × 168 để phù hợp ba mức hạ mẫu, sau đó cắt đầu ra về kích thước gốc. Lớp tích chập cuối tạo bảy hoặc 17 kênh phần dư tùy danh sách biến và được khởi tạo trọng số bằng không. So với nhiệm vụ phân đoạn của kiến trúc tham khảo, đầu ra trong đồ án là trường hồi quy liên tục, không phải xác suất lớp. Học phần dư và cách khôi phục trạng thái được áp dụng thống nhất với các mô hình còn lại.

> **Cần bổ sung hình — Kiến trúc U-Net thực hiện:** hai trạng thái cùng dữ liệu bổ sung → mã hóa 32–64–128–256 → giải mã với kết nối ngang → phần dư khí tượng. Ghi kích thước đệm 144 × 168 và thao tác cắt về 141 × 161; dùng cấu hình bề mặt 20 kênh vào, bảy kênh ra.

### 3.3.2. Huấn luyện

U-Net kế thừa phạm vi train 2010–2021, validation 2022 và test 2023–2024. Các thông số trong `unet.yaml` và cấu hình chung được tổng hợp tại Bảng 33. Bảng thể hiện cấu hình hiện có; số epoch hoàn tất, thông số sau dò, seed thực chạy và checkpoint được chọn chưa được xác nhận bằng hồ sơ thực nghiệm.

**Bảng 33: Cấu hình huấn luyện U-Net hiện có**

| Thông số | Học một bước | Tinh chỉnh nhiều bước |
|---|---|---|
| Số epoch tối đa | 40 | 10 |
| Batch size | 16 | 8 |
| Learning rate ban đầu | 0,001 | 0,0003 |
| Optimizer | AdamW | AdamW |
| Số bước rollout tính loss | 1, tương ứng 6 giờ | 3, tương ứng 18 giờ |
| Số epoch chờ dừng sớm | 6 | 4 |
| Khởi tạo | Trọng số ban đầu | Checkpoint tốt nhất giai đoạn một |
| Ngân sách seed | Tối đa ba seed cho đợt so sánh | Tiếp tục theo seed tương ứng |

Diễn biến học cần được đối chiếu từ loss train, validation loss và điểm rollout dùng chọn checkpoint. Khi có log, cần xác định mức cải thiện sau tinh chỉnh, dấu hiệu quá khớp và epoch thực sự được giữ lại. Hiện chưa có cơ sở mô tả đường cong hội tụ hoặc khẳng định U-Net đã hoàn tất hai giai đoạn trong điều kiện của Bảng 33.

> **Cần bổ sung hình — Diễn biến huấn luyện U-Net:** vẽ train loss, validation loss và điểm chọn checkpoint từ log, phân biệt hai giai đoạn; đánh dấu epoch được chọn, kèm seed và mã lần chạy.

### 3.3.3. Đánh giá và nhận xét

U-Net đã có cài đặt kiến trúc và cấu hình huấn luyện, nhưng bản sao phục vụ biên soạn chưa có tệp test để xác nhận RMSE, ACC theo biến tại các hạn 24, 48 và 72 giờ. Vì vậy chưa thể kết luận mô hình tốt hơn persistence hoặc khí hậu trung bình. Các ưu điểm kỳ vọng của cấu trúc tích chập đa mức cần được kiểm chứng bằng chất lượng trường dự đoán và mức tăng sai số khi rollout.

README huấn luyện ghi nhận một lần kiểm tra what-if U-Net ngày 09/12/2026, với dự báo nền bắt đầu lúc 18 giờ UTC ngày 07/12/2026, phạm vi 34 tỉnh và kịch bản tăng nhiệt độ tại Hà Nội. Tuy nhiên, các báo cáo gốc của lần kiểm tra chưa có trong bản sao hiện tại. Ghi nhận này được phân biệt với kết quả đánh giá lịch sử trên test; chưa dùng để công bố bảng sai số, kết luận độ chính xác hoặc suy rộng sang các biến và kịch bản khác.

Về thiết kế, U-Net tận dụng kết nối ngang để giữ chi tiết và tích chập để khai thác tính liên tục cục bộ. Hạn chế cần kiểm tra là mức làm mượt các trường nhỏ, mô tả mưa và khả năng duy trì diễn biến khi dự đoán được lặp lại nhiều bước. Đối với SHOCK, cần theo dõi sự phát triển của chênh lệch sau thời điểm điều chỉnh; đối với SUSTAINED, cần phân biệt ảnh hưởng do quy tắc duy trì với phản ứng do mạng học được.

> **Cần bổ sung hình — Kết quả U-Net:** đồ thị RMSE theo biến, hạn so với hai đối chứng; bản đồ dự đoán, ERA5 tham chiếu và sai số cùng thời điểm. Khi có tệp kiểm tra what-if gốc, bổ sung bản đồ chênh lệch SHOCK/SUSTAINED với mức điều chỉnh, thời điểm và vùng áp dụng rõ ràng.

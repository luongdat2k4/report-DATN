## 3.7. So sánh và lựa chọn mô hình

### 3.7.1. Tổng hợp kết quả so sánh

Bốn mô hình đã có mã nguồn kiến trúc, cấu hình và quy trình huấn luyện, đánh giá dùng chung. Tuy nhiên, hồ sơ tại bản sao phục vụ biên soạn chưa có log, trọng số và kết quả test để xác nhận đầy đủ các lần thực nghiệm. Bảng 37 tổng hợp mức bằng chứng hiện có, phân biệt cài đặt với huấn luyện và đánh giá; trạng thái chưa xác nhận không đồng nghĩa mô hình chưa từng được chạy ở môi trường khác.

**Bảng 37: Mức xác nhận triển khai và thực nghiệm của bốn mô hình**

| Mô hình | Cài đặt kiến trúc, cấu hình | Hoàn tất huấn luyện, checkpoint | Kết quả test | Kiểm tra what-if |
|---|---|---|---|---|
| U-Net | Đã có | Chưa xác nhận từ hồ sơ lần chạy | Chưa có tệp để xác minh | README có ghi nhận; chưa có báo cáo gốc trong bản sao |
| Attention U-Net | Đã có | Chưa xác nhận từ hồ sơ lần chạy | Chưa có tệp để xác minh | Chưa có kết quả để xác minh |
| Swin U-Net | Đã có | Chưa xác nhận từ hồ sơ lần chạy | Chưa có tệp để xác minh | Chưa có kết quả để xác minh |
| ConvLSTM | Đã có | Chưa xác nhận từ hồ sơ lần chạy | Chưa có tệp để xác minh | Chưa có kết quả để xác minh |

Vì chưa có kết quả định lượng được xác minh, chưa thể lập bảng xếp hạng sai số, độ ổn định hoặc tài nguyên của bốn mô hình. Bảng 38 nêu các điều kiện cấu hình cần công bố khi tổng hợp kết quả. Số mẫu hợp lệ và số lần chạy hoàn tất phải được lấy từ hồ sơ thực nghiệm, không thay bằng số mẫu lý thuyết hay ngân sách seed tối đa.

**Bảng 38: Điều kiện cấu hình và giới hạn so sánh giữa bốn mô hình**

| Điều kiện | U-Net | Attention U-Net | Swin U-Net | ConvLSTM |
|---|---|---|---|---|
| Khoảng train | 2010–2021 | 2010–2021 | 2018–2021 | 2010–2021 |
| Validation | 2022 | 2022 | 2022 | 2022 |
| Test | 2023–2024 | 2023–2024 | 2023–2024 | 2023–2024 |
| Giới hạn seed cấu hình | 3 | 3 | 3 | 2 |
| Cách xử lý hai khung | Ghép theo kênh | Ghép theo kênh | Ghép theo kênh | Xử lý tuần tự |
| Vùng đánh giá chính | Mặt nạ Việt Nam | Mặt nạ Việt Nam | Mặt nạ Việt Nam | Mặt nạ Việt Nam |
| Hạn tổng hợp ưu tiên | 24/48/72 giờ | 24/48/72 giờ | 24/48/72 giờ | 24/48/72 giờ |

Khi có đủ hồ sơ, bảng kết quả cần đặt bốn mô hình cạnh persistence và khí hậu trung bình theo từng biến, từng hạn, kèm số mốc khởi tạo và số seed. Nếu có nhiều seed, báo cáo trung bình cùng độ lệch chuẩn; nếu chỉ có một lần chạy, chỉ báo cáo kết quả của lần đó. Không cộng trực tiếp RMSE nhiệt độ, gió, khí áp và mưa thành một điểm vì các biến khác đơn vị. Điểm tổng hợp dùng lựa chọn, nếu có, phải nêu cách chuẩn hóa và trọng số.

Hai khác biệt về khoảng train của Swin U-Net và ngân sách ConvLSTM giới hạn phạm vi kết luận. Một kết quả tốt hơn chỉ cho thấy phương án đó phù hợp hơn trong điều kiện đã công bố; chưa tách riêng ảnh hưởng của kiến trúc, dữ liệu và ngân sách tối ưu. Muốn kết luận về kiến trúc cần kiểm soát các điều kiện này, bao gồm danh sách biến thực dùng và phạm vi tính thống kê chuẩn hóa.

Chất lượng được xem xét đồng thời ở độ lớn sai số, tốc độ tăng sai số theo hạn, khả năng giữ cấu trúc không gian và mức biến thiên giữa các lần chạy. Độ ổn định phải dựa trên giá trị không hữu hạn, tần suất chạm giới hạn và diễn biến chuỗi, không chỉ việc đầu ra nằm trong khoảng cho phép. Thời gian và bộ nhớ được so sánh riêng trên cùng thiết bị, với cùng đầu vào và số bước.

> **Cần bổ sung hình — Tổng hợp so sánh:** đồ thị RMSE theo hạn, tách theo biến, gồm bốn mô hình và hai đối chứng; ghi đơn vị, vùng, số mốc và số seed. Chỉ bổ sung biểu đồ chất lượng–chi phí khi có phép đo thời gian, bộ nhớ thực tế.

Các giới hạn chung gồm độ phân giải dữ liệu, sai số tái phân tích, ảnh hưởng của điền thiếu và sai số tích lũy khi mô phỏng dài. Nội suy tại địa điểm không tạo thêm thông tin khí tượng ở quy mô nhỏ. Các điều chỉnh lớn có thể đưa đầu vào ra xa phân bố train; kết quả what-if chỉ được diễn giải trong phạm vi kịch bản đã kiểm tra và chưa xác nhận tác động nhân quả trong thực tế.

### 3.7.2. Lựa chọn và đóng gói mô hình

Phiên bản sử dụng được lựa chọn dựa trên chất lượng validation, khả năng duy trì chuỗi nhiều bước và chi phí suy luận phù hợp môi trường triển khai. Tập test phục vụ báo cáo cuối cùng cho phương án đã chốt; không dùng để tiếp tục dò cấu hình. Với bằng chứng hiện có, chưa đủ căn cứ tuyên bố mô hình tốt nhất hoặc xem cấu hình mặc định là phiên bản đã được lựa chọn qua thực nghiệm.

Quy trình xuất gói đã được cài đặt để bàn giao nhất quán mạng, trọng số và phép biến đổi dữ liệu. Các thành phần cần có được tổng hợp tại Bảng 39. Bảng mô tả cấu trúc bàn giao của quy trình, chưa xác nhận bản sao hiện tại đã có gói mô hình hoàn chỉnh.

**Bảng 39: Các thành phần của gói mô hình phục vụ suy luận**

| Thành phần | Nội dung và mục đích |
|---|---|
| Trọng số và cấu hình kiến trúc | Khôi phục đúng loại mạng, kích thước và tham số đã học |
| Thông tin phiên bản | Mã phiên bản, bước sáu giờ, danh sách và thứ tự biến, số kênh vào–ra |
| Thống kê chuẩn hóa | Đơn vị, phép biến đổi, trung bình, độ lệch chuẩn và thang phần dư theo biến |
| Dữ liệu không gian | Tọa độ lưới, mặt nạ đất–biển và địa hình khi có |
| Trường khí hậu, tham số kịch bản | Phục vụ dựng điều kiện đầu và phân bố điều chỉnh theo vùng |
| Hồ sơ truy nguyên thực nghiệm | Cấu hình đã gộp, seed, checkpoint, phạm vi dữ liệu và kết quả đánh giá tương ứng |

Trước bàn giao, gói cần được nạp lại bằng mã suy luận và chạy kiểm tra để phát hiện sai kiến trúc, thiếu thành phần hoặc sai thứ tự biến. Phép biến đổi mưa, đơn vị nhiệt độ, khí áp, gió, đặc trưng thời gian và cách hoàn nguyên phần dư phải trùng với huấn luyện. Tên phiên bản phải gắn với checkpoint và hồ sơ cụ thể để có thể truy nguyên kết quả.

Quy trình xuất có hỗ trợ nạp lại và kiểm tra yêu cầu mô phỏng; chỉ xác nhận gói sẵn sàng khi đã lưu được kết quả kiểm tra thực tế. Các kiểm tra tối thiểu gồm đúng kích thước đầu ra, giá trị hữu hạn, chạy nhiều bước và trường hợp không điều chỉnh. Hoàn tất đóng gói không thay thế đánh giá chất lượng mô hình: một gói nạp thành công vẫn cần kết quả test và kiểm tra what-if để xác định phạm vi sử dụng.

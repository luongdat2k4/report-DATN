## 3.7. Kết quả thực nghiệm và thảo luận

### 3.7.1. Phạm vi kết quả có thể xác nhận

Trong phạm vi tài liệu và cấu hình được đối chiếu, đồ án đã tổ chức bốn kiến trúc cùng quy trình chuẩn bị ERA5, huấn luyện hai giai đoạn, đánh giá rollout và xuất gói mô hình. Đây là kết quả xây dựng phương pháp và công cụ thực nghiệm. Để xác nhận chất lượng định lượng, cần có hồ sơ lần chạy với cấu hình, log, checkpoint và kết quả chấm tương ứng.

Tại thời điểm biên soạn, chưa có bộ hồ sơ thực nghiệm đầy đủ được xác nhận để đưa vào chương các giá trị sai số, thời gian huấn luyện, số epoch hội tụ hoặc thứ hạng mô hình. Bảng 35 ghi đúng mức bằng chứng hiện có; trạng thái thiếu kết quả không có nghĩa mô hình đã thất bại.

**Bảng 35: Mức xác nhận thực nghiệm của bốn mô hình**

| Mô hình | Thiết kế và cấu hình | Log huấn luyện được xác nhận | Kết quả test được xác nhận | Kết luận chất lượng |
|---|---|---|---|---|
| U-Net | Đã có | Chưa có đủ hồ sơ để báo cáo | Chưa có đủ hồ sơ để báo cáo | Chưa xếp hạng |
| Attention U-Net | Đã có | Chưa có đủ hồ sơ để báo cáo | Chưa có đủ hồ sơ để báo cáo | Chưa xếp hạng |
| Swin U-Net | Đã có, train 2018–2021 trong cấu hình hiện tại | Chưa có đủ hồ sơ để báo cáo | Chưa có đủ hồ sơ để báo cáo | Chưa xếp hạng |
| ConvLSTM | Đã có, giới hạn tối đa hai seed trong benchmark | Chưa có đủ hồ sơ để báo cáo | Chưa có đủ hồ sơ để báo cáo | Chưa xếp hạng |

Vì chưa có dữ liệu định lượng được xác nhận, chương không đưa đồ thị loss hoặc bản đồ sai số giả định vào vai trò minh chứng. Các tài liệu mô tả kiến trúc, cấu hình và thời gian ước lượng chỉ cung cấp bối cảnh kỹ thuật; chúng không thay thế phép đo.

### 3.7.2. Điều kiện để so sánh các phương án

Đợt so sánh hiện có hai khác biệt cần kiểm soát: thời gian train riêng của Swin U-Net và số seed tối đa của ConvLSTM. Nếu giữ nguyên, sai khác kết quả có thể đến từ cả kiến trúc, dữ liệu và ngân sách thực nghiệm. Khi đó, nhận định phù hợp là so sánh các phương án triển khai dưới điều kiện đã công bố.

Để đánh giá tác động riêng của kiến trúc, cần thống nhất khoảng dữ liệu, danh sách biến, vùng tính toán, cách chia tập, số mốc test và ngân sách dò. Sau khi chốt phương án bằng validation, tập test được dùng để báo cáo cuối cùng. Các seed được tổng hợp bằng trung bình và độ lệch chuẩn khi đủ lần chạy; không so sánh độ ổn định chỉ bằng một checkpoint đơn lẻ.

Một phương án mở rộng là đối chiếu U-Net trên miền hẹp với miền có vùng đệm. Quy trình đã có cấu hình hỗ trợ, nhưng chưa có kết quả xác nhận trong chương này. Vì vậy, lợi ích của miền mở rộng được trình bày như lý do thiết kế cần kiểm chứng, chưa phải mức cải thiện đã đo.

### 3.7.3. Căn cứ lựa chọn mô hình sử dụng

Lựa chọn cần bắt đầu từ khả năng vượt đối chứng trên các biến và hạn quan tâm, sau đó xem xét tính ổn định và tài nguyên phục vụ. Mô hình tốt ở nhiệt độ nhưng yếu ở mưa hoặc trôi mạnh sau nhiều bước cần được phân tích theo từng trường hợp, thay vì gom thành một nhận định tốt cho mọi đại lượng.

Khi có kết quả, phần thảo luận cần chỉ ra sự đánh đổi giữa sai số, thời gian huấn luyện, độ trễ suy luận và bộ nhớ. Chỉ số tổng hợp, nếu dùng, phải có quy tắc chuẩn hóa và trọng số công bố trước; không cộng trực tiếp RMSE nhiệt độ, khí áp và mưa vì các đại lượng khác đơn vị.

Hiện chưa đủ căn cứ để tuyên bố một kiến trúc là mô hình chính hoặc mô hình tốt nhất. Phiên bản được đưa vào phục vụ cần gắn với hồ sơ đánh giá cụ thể. Trạng thái đã triển khai trong phần quản trị chỉ xác nhận lựa chọn vận hành, không tự chứng minh chất lượng so với các phương án khác.

### 3.7.4. Giới hạn của cách tiếp cận

Học từ ERA5 cho phép kiểm tra mô hình trong miền dữ liệu tái phân tích, nhưng chưa xác nhận khả năng tái tạo chính xác thời tiết tại mọi địa điểm. Độ phân giải lưới, phép lấy giá trị tại tâm tỉnh và nội suy theo thời gian đều giới hạn mức chi tiết của kết quả hiển thị.

Xử lý thiếu bằng trung bình tháng có thể làm mượt trường và sử dụng thông tin sau thời điểm khởi tạo. Giới hạn đầu ra có thể ngăn giá trị bất hợp lệ nhưng cũng che biểu hiện mất ổn định nếu chỉ xem chỉ số cuối. Vì vậy, việc chấm trên mẫu hợp lệ và theo dõi hành vi trước, sau giới hạn là các nội dung cần lưu ý trong hồ sơ thực nghiệm.

Khả năng dự đoán lịch sử và khả năng trả lời một kịch bản giả định không hoàn toàn tương đương. Khi điều chỉnh đẩy trạng thái ra xa miền huấn luyện, phản ứng mô hình có thể thiếu tin cậy dù các chỉ số trên test thông thường tương đối tốt. Kết quả what-if phù hợp cho khảo sát và đối chiếu trong phạm vi đồ án, không thay thế dự báo hoặc cảnh báo khí tượng chính thức.

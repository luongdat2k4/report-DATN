## 3.6. Phương pháp đánh giá

### 3.6.1. Phạm vi và dữ liệu tham chiếu

Đánh giá mô hình gồm hai phần: khả năng tiến triển trạng thái trên dữ liệu lịch sử và hành vi của kịch bản what-if. Phần thứ nhất có trạng thái tương lai trong dữ liệu để đối chiếu; phần thứ hai chủ yếu kiểm tra tính nhất quán và độ nhạy vì thay đổi giả định không có sẵn đáp án thực tế tương ứng.

Khi đánh giá rollout, mỗi mốc khởi tạo cần có hai trạng thái lịch sử và đủ chuỗi tham chiếu cho toàn bộ hạn được chấm. Kết quả chính được tổng hợp trong mặt nạ Việt Nam; toàn miền tính toán được báo cáo riêng để phân tích bổ sung. Các hạn 24, 48 và 72 giờ hỗ trợ so sánh ngắn hạn; chuỗi đến 168 giờ chỉ được báo cáo khi đã chạy và có dữ liệu đối chiếu đủ dài.

Sai số khí tượng được tính sau hoàn nguyên dữ liệu và suy ra các chỉ số sử dụng trong ứng dụng. Độ ẩm tương đối được tính từ nhiệt độ và điểm sương; tốc độ gió được tính từ hai thành phần gió. Không lấy sai số trong không gian logarit của mưa để trình bày như sai số mm/h.

### 3.6.2. Đối chứng duy trì trạng thái và khí hậu

Đối chứng duy trì trạng thái giữ nguyên trường tại thời điểm khởi tạo cho mọi bước tương lai. Đây là mốc so sánh cần thiết để xác định mô hình có học được biến thiên hữu ích hay chỉ lặp lại điều kiện ban đầu.

Đối chứng khí hậu dùng trung bình theo tháng và khung giờ, chỉ tính từ tập train. So sánh với khí hậu giúp kiểm tra mô hình có tạo chuỗi mang thông tin về trạng thái đang xét hay chỉ tiến dần về một trường trung bình. Cả hai đối chứng phải được chấm trên cùng mốc khởi tạo, vùng và hạn với mô hình.

### 3.6.3. Sai số và tương quan dị thường

Với \(y_n\) là giá trị tham chiếu và \(\widehat{y}_n\) là dự đoán trên \(N\) cặp hợp lệ, sai số tuyệt đối trung bình và căn sai số bình phương trung bình được định nghĩa:

\[
\mathrm{MAE}=\frac{1}{N}\sum_{n=1}^{N}|\widehat{y}_n-y_n|,
\qquad
\mathrm{RMSE}=\sqrt{\frac{1}{N}\sum_{n=1}^{N}(\widehat{y}_n-y_n)^2}.
\]

Hai chỉ số có cùng đơn vị với đại lượng được chấm. MAE và độ chệch có thể dùng để phân tích kết quả một bước; bảng rollout hiện tập trung vào RMSE theo từng chỉ số và hạn. Khi công bố một chỉ số, cần nêu rõ nó được tính từ phần đánh giá nào và bao nhiêu cặp dữ liệu.

Tương quan dị thường ACC được dùng để kiểm tra mức phù hợp giữa các trường lệch khỏi khí hậu. Với \(a=\widehat{y}-y^{\mathrm{clim}}\) và \(b=y-y^{\mathrm{clim}}\), cách tính hiện tại trên một trường là:

\[
\mathrm{ACC}=\frac{\sum_i a_i b_i}{\sqrt{\sum_i a_i^2\sum_i b_i^2}}.
\]

Chỉ số được tính theo vùng rồi tổng hợp qua các mốc khởi tạo. Trường có mẫu số bằng không không cung cấp giá trị tương quan xác định. Đây là tương quan dị thường theo chuẩn tích vô hướng đang được sử dụng; không tự thay bằng một cách tính đã trừ thêm trung bình mà vẫn giữ cùng nhãn kết quả.

Phép tổng hợp lưới hiện lấy các ô trong mặt nạ với trọng số bằng nhau. Vì diện tích ô lưới kinh–vĩ độ thay đổi theo vĩ độ, kết quả cần ghi rõ là trung bình theo ô, không mô tả như trung bình có trọng số diện tích nếu chưa áp dụng.

### 3.6.4. Đánh giá mưa theo sự kiện

Ngoài sai số liên tục, quy trình hỗ trợ CSI, POD và FAR cho sự kiện mưa vượt ngưỡng. Gọi \(H\) là số dự đoán có mưa và tham chiếu có mưa, \(M\) là số bỏ sót, \(F\) là số báo có nhưng tham chiếu không có:

\[
\mathrm{CSI}=\frac{H}{H+M+F},\qquad
\mathrm{POD}=\frac{H}{H+M},\qquad
\mathrm{FAR}=\frac{F}{H+F}.
\]

Các ngưỡng kỹ thuật đang dùng để chấm là 0,1; 0,5 và 2 mm/h trên cường độ mưa trung bình sáu giờ. Chúng là ngưỡng thực nghiệm của bộ đánh giá, không được diễn giải thành các cấp cảnh báo khí tượng chính thức. Khi không có sự kiện để tính mẫu số, cần ghi không xác định và báo số mẫu thay vì thay bằng một điểm số thuận lợi.

### 3.6.5. Kiểm tra mô phỏng what-if và chi phí

Các nhóm kiểm tra được tổng hợp tại Bảng 34. Mỗi kiểm tra phải có yêu cầu, dữ liệu đầu vào và kết quả thực thi trước khi kết luận đạt.

**Bảng 34: Các nhóm kiểm tra chất lượng và hành vi mô phỏng**

| Nhóm | Cách đối chiếu | Ý nghĩa |
|---|---|---|
| Dự đoán lịch sử | Mô hình, persistence và khí hậu trên cùng chuỗi | Đánh giá khả năng tiến triển trạng thái |
| Không điều chỉnh | Kết quả kịch bản so với chuỗi nền | Kiểm tra tính nhất quán của cơ chế đối chứng |
| Thay đổi tham số | So sánh nhiều mức điều chỉnh nhỏ và dấu điều chỉnh | Khảo sát độ nhạy, không mặc định phản ứng luôn tuyến tính |
| Chạy nhiều bước | Theo dõi sai số, giá trị không hữu hạn và tần suất chạm giới hạn | Kiểm tra ổn định và sai số tích lũy |
| Phạm vi vật lý | Mưa không âm, phần trăm hợp lệ, điểm sương không vượt nhiệt độ | Kiểm tra ràng buộc đầu ra |
| Chi phí thực thi | Đo cùng thiết bị, số biến, lưới và batch | So sánh thời gian, bộ nhớ và quy mô mạng |

Tác động không gian của điều chỉnh cần được xem trên trường sai khác giữa hai chuỗi. Có thể khảo sát vùng ảnh hưởng và quan hệ với trường gió, nhưng không coi sự lan truyền đúng hướng hoặc suy giảm đều là kết quả đã chứng minh trước khi có minh chứng.

Thời gian một bước emulator cần phân biệt với thời gian phục vụ toàn phiên. Một phiên what-if còn bao gồm dựng điều kiện đầu, chạy hai chuỗi, lấy kết quả tại địa điểm, nội suy và truyền dữ liệu. Mốc giờ hiển thị được nội suy từ bước sáu giờ không có nghĩa mô hình đã học tiến triển ở độ phân giải một giờ.

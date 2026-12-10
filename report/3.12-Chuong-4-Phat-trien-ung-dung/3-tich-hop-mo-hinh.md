## 4.3. Tích hợp mô hình vào ứng dụng

### 4.3.1. Gói mô hình và điều kiện phục vụ

Mô hình được triển khai trong AI engine bằng Python, tách khỏi backend nghiệp vụ. Gói triển khai gồm cấu trúc mạng, trọng số, thống kê chuẩn hóa và dữ liệu phụ trợ. Các biến, đơn vị, miền lưới và bước thời gian cần thống nhất với bộ xử lý đầu vào.

simulation-service quản lý phiên bản được chọn và yêu cầu AI engine nạp mô hình. Trước khi tạo phiên, hệ thống kiểm tra trạng thái triển khai, khả năng nạp và kết nối engine. Nếu thiếu điều kiện, yêu cầu được từ chối kèm lý do; việc chọn triển khai một phiên bản chưa đồng nghĩa mô hình đã sẵn sàng suy luận.

### 4.3.2. Tiếp nhận kịch bản và thực thi suy luận

Backend tiếp nhận kịch bản, kiểm tra quyền và chuẩn hóa phạm vi theo tỉnh. Chuỗi nền được xây dựng từ dự báo đã lưu, bổ sung bằng kho dự báo và dữ liệu lịch sử khi cần. Phiên lưu cấu hình tại thời điểm khởi chạy và được xử lý ở nền. Hình 56 tóm tắt luồng từ yêu cầu đến kết quả.

> **Mô tả sơ đồ cần bổ sung — Hình 56:** Vẽ luồng gồm web hoặc trợ lý → simulation-service kiểm tra quyền/kịch bản → kiểm tra mô hình và engine → tạo phiên chờ → tác vụ nền chuẩn bị dữ liệu → AI engine suy luận → kiểm tra và lưu kết quả → cập nhật phiên. Bổ sung nhánh từ chối khi thiếu điều kiện và nhánh thất bại khi tác vụ lỗi. Thể hiện giao diện truy vấn trạng thái và đọc kết quả từ backend, không giữ kết nối trực tiếp tới engine.

*Hình 56: Luồng tích hợp mô hình và xử lý phiên mô phỏng*

AI engine chuẩn bị đầu vào và chạy bản đối chứng cùng bản có điều chỉnh. Đầu ra được chuyển về vùng, mốc thời gian và đơn vị ứng dụng sử dụng. Chênh lệch hoặc tỷ lệ giữa hai bản được kết hợp với chuỗi nền để thể hiện tác động của kịch bản, đồng thời giới hạn giá trị trong miền phù hợp. Khi không có điều chỉnh, kết quả được giữ trùng chuỗi nền.

Cách xử lý này phục vụ khảo sát các điều kiện giả định. Mức chi tiết phụ thuộc dữ liệu và mô hình; kết quả chưa đủ để xác nhận quan hệ nhân quả khí tượng của các tham số điều chỉnh.

### 4.3.3. Quản lý trạng thái và bảo vệ kết quả

Phiên chuyển từ chờ sang đang chạy, sau đó hoàn thành hoặc thất bại. Giao diện truy vấn định kỳ để cập nhật trạng thái. Trước khi lưu, backend kiểm tra vùng, thời gian và dữ liệu trùng; quyền xem hoặc xuất kết quả được giới hạn theo chủ sở hữu và quyền quản trị.

Nếu phiên đã bị xóa hoặc không còn hợp lệ trong lúc chạy, hệ thống dọn kết quả vừa ghi để tránh dữ liệu không gắn với phiên. Tác vụ hiện thực thi trong tiến trình ứng dụng; khả năng tự phục hồi sau gián đoạn cần tiếp tục hoàn thiện.

### 4.3.4. Trả kết quả và đánh giá theo phiên

Kết quả được trả về để dựng bản đồ, biểu đồ và xuất tệp, kèm chuỗi nền cùng thông tin nguồn. Chức năng đánh giá ghép dữ liệu theo vùng và giờ, loại các cặp thiếu giá trị hoặc mốc còn ở tương lai, sau đó tính MAE, RMSE, bias và số mẫu hợp lệ. Hình 57 minh họa giao diện đánh giá.

> **Mô tả ảnh cần bổ sung — Hình 57:** Chụp riêng bảng đánh giá của một phiên hoàn thành trên web, giữ tên chỉ số, đơn vị, MAE, RMSE, bias và số mẫu hoặc số giờ đã đánh giá. Nếu chưa có cặp hợp lệ, chụp trạng thái chưa thể đánh giá và đổi chú thích; không tự điền số liệu. Nếu chưa có phiên thực tế, giữ vị trí chờ.

*Hình 57: Giao diện đánh giá kết quả mô phỏng và phạm vi mẫu đối chiếu trên web*

Các thống kê phản ánh độ lệch so với dữ liệu lịch sử được tích hợp. Với kịch bản có điều chỉnh, độ lệch còn bao gồm tác động giả định, nên cần xem cùng tham số và số mẫu của phiên; chưa thể dùng một phiên để kết luận chất lượng chung của mô hình.

## 4.3. Tích hợp mô hình vào ứng dụng

### 4.3.1. Gói mô hình và điều kiện phục vụ

Mô hình chạy trong AI engine Python, tách khỏi backend. Gói triển khai gồm cấu trúc mạng, trọng số, thống kê chuẩn hóa và dữ liệu phụ trợ, thống nhất với biến, đơn vị, lưới và bước thời gian đầu vào.

simulation-service quản lý phiên bản và yêu cầu nạp mô hình. Hệ thống kiểm tra trạng thái triển khai, khả năng nạp và kết nối engine trước khi tạo phiên; thiếu điều kiện sẽ từ chối kèm lý do.

### 4.3.2. Tiếp nhận kịch bản và thực thi suy luận

Backend kiểm tra quyền, kịch bản và chuẩn hóa vùng theo tỉnh. Chuỗi nền lấy từ dự báo đã lưu, bổ sung bằng kho dự báo và lịch sử. Phiên lưu cấu hình khởi chạy, xử lý ở nền.

> **Mô tả sơ đồ cần bổ sung — Hình 4.23:** Vẽ luồng gồm web hoặc trợ lý → simulation-service kiểm tra quyền/kịch bản → kiểm tra mô hình và engine → tạo phiên chờ → tác vụ nền chuẩn bị dữ liệu → AI engine suy luận → kiểm tra và lưu kết quả → cập nhật phiên. Bổ sung nhánh từ chối khi thiếu điều kiện và nhánh thất bại khi tác vụ lỗi. Thể hiện giao diện truy vấn trạng thái và đọc kết quả từ backend, không giữ kết nối trực tiếp tới engine.

*Hình 4.23: Luồng tích hợp mô hình và xử lý phiên mô phỏng*

AI engine chạy bản đối chứng và bản có điều chỉnh, quy đổi đầu ra theo vùng, thời gian, đơn vị. Chênh lệch hoặc tỷ lệ được kết hợp với chuỗi nền và giới hạn miền giá trị. Không điều chỉnh thì kết quả trùng chuỗi nền.

Kết quả phục vụ khảo sát giả định, phụ thuộc dữ liệu và mô hình; chưa xác nhận quan hệ nhân quả khí tượng của tham số điều chỉnh.

### 4.3.3. Quản lý trạng thái và bảo vệ kết quả

Phiên có trạng thái chờ, đang chạy, hoàn thành hoặc thất bại; giao diện truy vấn định kỳ. Backend kiểm tra vùng, thời gian, dữ liệu trùng và giới hạn quyền xem, xuất theo chủ sở hữu, quản trị.

Kết quả vừa ghi được dọn nếu phiên bị xóa hoặc mất hiệu lực. Tác vụ chạy trong tiến trình ứng dụng, cần hoàn thiện khả năng phục hồi sau gián đoạn.

### 4.3.4. Trả kết quả và đánh giá theo phiên

Kết quả phục vụ bản đồ, biểu đồ và xuất tệp, kèm chuỗi nền, nguồn dữ liệu. Đánh giá ghép theo vùng, giờ, loại cặp thiếu hoặc còn ở tương lai, rồi tính MAE, RMSE, bias và số mẫu hợp lệ.

> **Mô tả ảnh cần bổ sung — Hình 4.24:** Chụp riêng bảng đánh giá của một phiên hoàn thành trên web, giữ tên chỉ số, đơn vị, MAE, RMSE, bias và số mẫu hoặc số giờ đã đánh giá. Nếu chưa có cặp hợp lệ, chụp trạng thái chưa thể đánh giá và đổi chú thích; không tự điền số liệu. Nếu chưa có phiên thực tế, giữ vị trí chờ.

*Hình 4.24: Giao diện đánh giá kết quả mô phỏng và phạm vi mẫu đối chiếu trên web*

Độ lệch so với lịch sử cần xem cùng tham số và số mẫu, nhất là kịch bản có điều chỉnh. Một phiên chưa đủ kết luận chất lượng chung của mô hình.

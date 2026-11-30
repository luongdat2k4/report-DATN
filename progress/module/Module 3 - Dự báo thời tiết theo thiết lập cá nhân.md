# Module 3: Giao diện dự báo thời tiết theo thiết lập cá nhân

## 1. Thiết lập kịch bản thời tiết giả định

**Tên chức năng:** Thiết lập kịch bản thời tiết giả định.

**Chức năng:** Cho phép nhà nghiên cứu tạo kịch bản "what-if" bằng cách điều chỉnh các chỉ số khí tượng của một khu vực để dự đoán khả năng thay đổi thời tiết trong 24 giờ tiếp theo.

**Cơ chế hoạt động:** Người dùng chọn khu vực trên bản đồ và nhập các thay đổi như nhiệt độ, độ ẩm, áp suất, lượng mưa, tốc độ gió hoặc hướng gió. Hệ thống kiểm tra phạm vi thay đổi, ví dụ giới hạn khoảng 10% so với dữ liệu thực tế từ trạm khí tượng, sau đó đóng gói thành bộ tham số gửi sang AI/Digital Twin.

**Vai trò trong module:** Đây là chức năng cốt lõi của module, biến hệ thống từ công cụ xem dự báo thành công cụ thử nghiệm giả thuyết khí tượng.

## 2. Phân vùng khí tượng phục vụ mô phỏng

**Tên chức năng:** Phân vùng khí tượng trên bản đồ mô phỏng.

**Chức năng:** Cho phép người dùng làm việc với các vùng có đặc điểm khí tượng tương đồng như Bắc Bộ, Trung Bộ, Nam Trung Bộ, miền núi phía Bắc, trung du hoặc ven biển.

**Cơ chế hoạt động:** Hệ thống tổ chức bản đồ theo vùng khí tượng và gắn mỗi vùng với bộ chỉ số đại diện. Khi người dùng chọn một vùng, giao diện tải dữ liệu hiện tại của vùng đó và cho phép điều chỉnh các thông số trong phạm vi hợp lệ.

**Vai trò trong module:** Chức năng này giúp mô phỏng bám sát thực tế khí tượng, không chỉ phụ thuộc vào ranh giới hành chính.

## 3. Chạy mô phỏng dự báo 24 giờ

**Tên chức năng:** Chạy mô phỏng dự báo 24 giờ theo kịch bản.

**Chức năng:** Cho phép hệ thống tạo kết quả dự báo mới dựa trên bộ thông số người dùng đã điều chỉnh.

**Cơ chế hoạt động:** Backend nhận kịch bản từ giao diện, kết hợp với dữ liệu thời tiết hiện tại, dữ liệu vùng và ảnh vệ tinh liên quan rồi gửi sang AI Server. AI tính toán tác động của thay đổi đầu vào và trả về kết quả mô phỏng theo 24 giờ tiếp theo, gồm bản đồ, chuỗi thời gian và mức tin cậy.

**Vai trò trong module:** Chức năng này tạo ra giá trị chính của module mô phỏng, giúp nhà nghiên cứu đánh giá các trường hợp thời tiết có thể xảy ra.

## 4. Hiển thị kết quả mô phỏng trên bản đồ

**Tên chức năng:** Hiển thị bản đồ kết quả mô phỏng.

**Chức năng:** Cho phép người dùng quan sát kết quả mô phỏng dưới dạng bản đồ trực quan thay vì chỉ xem bảng số liệu.

**Cơ chế hoạt động:** Sau khi AI trả kết quả, hệ thống render các lớp dữ liệu như heatmap nhiệt độ, vùng mưa, hướng gió, áp suất và vùng nguy cơ lên bản đồ. Người dùng có thể chuyển đổi giữa dữ liệu thực tế hiện tại và dữ liệu mô phỏng để nhận ra phần thay đổi.

**Vai trò trong module:** Chức năng này giúp kết quả AI dễ phân tích và phù hợp với mục tiêu Digital Twin của dự án.

## 5. Tính toán tỷ lệ có thể xảy ra

**Tên chức năng:** Tính toán và hiển thị tỷ lệ có thể xảy ra của kịch bản.

**Chức năng:** Cho phép người dùng biết mức độ tin cậy hoặc khả năng xảy ra của kết quả mô phỏng.

**Cơ chế hoạt động:** Hệ thống đánh giá kịch bản dựa trên dữ liệu lịch sử, dữ liệu hiện tại, độ lệch của tham số đầu vào và độ ổn định của mô hình. Kết quả được hiển thị dưới dạng tỷ lệ, mức tin cậy hoặc cảnh báo nếu kịch bản có độ chắc chắn thấp.

**Vai trò trong module:** Chức năng này giúp người dùng không hiểu nhầm mô phỏng là kết luận tuyệt đối, đồng thời hỗ trợ đánh giá chất lượng từng kịch bản.

## 6. Lưu lịch sử mô phỏng

**Tên chức năng:** Lưu và đánh số phiên mô phỏng.

**Chức năng:** Cho phép hệ thống lưu lại từng lần chạy mô phỏng để người dùng có thể mở lại, kiểm tra hoặc so sánh sau này.

**Cơ chế hoạt động:** Mỗi phiên mô phỏng được gán mã riêng và lưu các thông tin gồm thời điểm chạy, khu vực, tham số đầu vào, phiên bản model AI, kết quả đầu ra và trạng thái xử lý. Người dùng có thể truy xuất lại phiên mô phỏng từ lịch sử.

**Vai trò trong module:** Chức năng này giúp quá trình nghiên cứu có khả năng truy vết và quản lý theo từng giả thuyết.

## 7. So sánh mô phỏng với dữ liệu thực tế

**Tên chức năng:** So sánh kết quả mô phỏng với quan trắc thực tế.

**Chức năng:** Cho phép người dùng đánh giá mức độ chính xác của mô phỏng sau khi có dữ liệu thực tế tương ứng.

**Cơ chế hoạt động:** Hệ thống đối chiếu kết quả mô phỏng đã lưu với dữ liệu quan trắc từ trạm khí tượng và nguồn vệ tinh. Sai lệch được tính theo chỉ số, khu vực và khung thời gian, sau đó hiển thị bằng bảng, biểu đồ hoặc lớp chênh lệch trên bản đồ.

**Vai trò trong module:** Chức năng này hoàn thiện vòng phản hồi của AI, phục vụ đánh giá và cải thiện chất lượng mô hình.

## 8. Tương tác trực tiếp trên bản đồ

**Tên chức năng:** Vẽ vùng và điều chỉnh chỉ số trực tiếp trên bản đồ.

**Chức năng:** Cho phép người dùng khoanh vùng, chọn nhiều tỉnh hoặc đánh dấu khu vực cụ thể trên bản đồ để áp dụng điều chỉnh thời tiết.

**Cơ chế hoạt động:** Hệ thống nhận diện vùng được vẽ hoặc được chọn, chuyển vùng đó thành dữ liệu địa lý có cấu trúc, sau đó gắn các lệnh điều chỉnh như tăng nhiệt độ, giảm áp suất hoặc đổi hướng gió vào phạm vi đã chọn.

**Vai trò trong module:** Chức năng này giúp việc thiết lập kịch bản trực quan và nhanh hơn so với nhập toàn bộ tham số bằng biểu mẫu.

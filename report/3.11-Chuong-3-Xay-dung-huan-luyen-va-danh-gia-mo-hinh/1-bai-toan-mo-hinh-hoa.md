## 3.1. Phát biểu bài toán và mục tiêu mô hình hóa

### 3.1.1. Vai trò của mô hình trong hệ thống

Thành phần AI được xây dựng để thử nghiệm các kịch bản thay đổi điều kiện thời tiết trên một miền tính toán khu vực. Người dùng lựa chọn vùng, thời điểm bắt đầu và khoảng thời gian mô phỏng, sau đó điều chỉnh các đại lượng như nhiệt độ, độ ẩm, gió, khí áp, mưa hoặc mây. Mô hình tiến triển trạng thái khí tượng theo thời gian để tạo cơ sở so sánh giữa trường hợp có điều chỉnh và trường hợp đối chứng.

Trong WeatherTwin AI, dữ liệu dự báo thông thường phục vụ bản đồ và tra cứu theo vị trí được lấy từ Open-Meteo. Bốn mô hình của chương này thuộc thành phần mô phỏng what-if. Việc đánh giá khả năng dự đoán trạng thái tiếp theo nhằm kiểm tra chất lượng của bộ mô phỏng, không đồng nghĩa hệ thống thay thế nguồn dự báo đang cung cấp cho người dùng.

Cách tiếp cận được lựa chọn là xây dựng bộ mô phỏng học từ dữ liệu, gọi là emulator. Mô hình học ánh xạ giữa các trạng thái khí tượng liên tiếp trên lưới, thay vì giải trực tiếp toàn bộ hệ phương trình động lực khí quyển. Kết quả cần được diễn giải trong phạm vi dữ liệu và điều kiện huấn luyện; việc có đầu ra hợp lệ chưa đủ xác nhận phản ứng khí quyển ngoài thực tế.

### 3.1.2. Trạng thái, đầu vào và đầu ra

Ký hiệu trạng thái tại thời điểm \(t\) là \(x_t\in\mathbb{R}^{C\times H\times W}\), trong đó \(C\) là số biến khí tượng, \(H,W\) là kích thước lưới. Với nhóm biến bề mặt, trạng thái gồm nhiệt độ 2 m, điểm sương 2 m, hai thành phần gió 10 m, khí áp mực biển, mưa và mây tổng. Độ ẩm tương đối và tốc độ gió được suy ra từ các biến trạng thái tương ứng khi đánh giá và hiển thị.

Mỗi lần dự đoán sử dụng hai trạng thái cách nhau sáu giờ, dữ liệu tĩnh và đặc trưng thời gian. Đầu vào có dạng:

\[
I_t=[\widetilde{x}_t,\widetilde{x}_{t-6h},s,\tau_t].
\]

Trong đó, \(\widetilde{x}\) là trạng thái đã biến đổi và chuẩn hóa; \(s\) biểu diễn mặt nạ đất–biển, địa hình khi có trong kho dữ liệu; \(\tau_t\) gồm bốn đặc trưng sin và cos của thời điểm trong ngày và trong năm. Với bảy biến bề mặt và hai biến tĩnh, đầu vào gồm 20 kênh; đầu ra gồm bảy kênh phần thay đổi trạng thái.

Quy trình cũng hỗ trợ bổ sung các biến ở mực 850 và 500 hPa. Nếu sử dụng đủ năm biến tại mỗi mực, số biến trạng thái tăng từ 7 lên 17 và số kênh đầu vào tăng lên 40 khi có hai biến tĩnh. Vì thành phần này phụ thuộc kho dữ liệu thực tế, mỗi lần thực nghiệm phải ghi rõ danh sách biến, không mặc định cấu hình tầng cao đã được sử dụng.

### 3.1.3. Học phần dư và mô phỏng nhiều bước

Gọi \(z_t=g(x_t)\) là trạng thái trong không gian biến đổi, với phép logarit áp dụng cho mưa và phép đồng nhất áp dụng cho các biến còn lại. Mạng dự đoán phần dư chuẩn hóa, sau đó trạng thái mới được dựng theo:

\[
\widehat{z}_{t+6h}=z_t+d\odot F_\theta(I_t).
\]

Trong đó, \(F_\theta\) là mạng học sâu, \(d\) là thang chuẩn hóa biến thiên sáu giờ theo từng biến và \(\odot\) là phép nhân theo kênh. Trạng thái được hoàn nguyên về đơn vị vật lý để tính các chỉ số khí tượng. Lớp dự đoán cuối được khởi tạo bằng không, nên mô hình ban đầu duy trì trạng thái hiện tại và học dần phần hiệu chỉnh.

Để mô phỏng dài hơn sáu giờ, mô hình chạy tự hồi quy: đầu ra bước trước trở thành trạng thái hiện tại của bước sau. Mười hai bước tương ứng 72 giờ và 28 bước tương ứng 168 giờ. Do đầu vào các bước sau chứa dự đoán của chính mô hình, sai số có thể tích lũy; chất lượng một bước chưa đại diện cho chất lượng toàn chuỗi.

### 3.1.4. Từ tiến triển trạng thái đến kịch bản what-if

Quá trình mô phỏng hình thành hai chuỗi từ cùng điều kiện nền: chuỗi đối chứng và chuỗi kịch bản có điều chỉnh. Cả hai sử dụng cùng mô hình và cùng bước thời gian. Chênh lệch giữa hai chuỗi được kết hợp với dự báo nền tại các địa điểm để biểu diễn tác động tương đối của kịch bản.

Với nhiệt độ, độ ẩm, khí áp và mây, hệ thống sử dụng chênh lệch cộng; với mưa và tốc độ gió, hệ thống sử dụng quan hệ tỉ lệ có bảo vệ mẫu số và giới hạn. Khi không có điều chỉnh, kết quả được giữ trùng chuỗi nền. Phép so sánh này giúp khảo sát độ nhạy của mô hình, nhưng không bảo đảm mọi sai số chung đều bị triệt tiêu.

Hai kiểu kịch bản được hỗ trợ là thay đổi ở thời điểm đầu và duy trì điều chỉnh trong suốt thời gian mô phỏng. Kiểu thứ nhất để trạng thái đã thay đổi tự tiến triển; kiểu thứ hai áp lại điều chỉnh theo vùng sau mỗi bước. Vì các kịch bản giả định thường không có dữ liệu đối chứng trực tiếp, việc đánh giá gồm cả dự đoán trên dữ liệu lịch sử và kiểm tra hành vi mô phỏng.

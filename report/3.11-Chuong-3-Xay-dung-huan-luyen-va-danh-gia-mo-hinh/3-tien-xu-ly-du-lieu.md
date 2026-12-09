## 3.3. Tiền xử lý và xây dựng tập dữ liệu

### 3.3.1. Chuẩn hóa cấu trúc và đơn vị

Dữ liệu tải về được chuẩn hóa tên chiều thời gian, vĩ độ, kinh độ và mực áp suất để các khối xử lý sau sử dụng chung một cách biểu diễn. Các tệp được sắp theo thời gian và kiểm tra tính tương thích của lưới. Dữ liệu tĩnh phải có cùng kích thước với dữ liệu khí tượng trước khi ghép thành đầu vào.

Nhiệt độ và điểm sương được đổi từ kelvin sang độ C; khí áp từ pascal sang hectopascal; mây tổng từ tỉ phần sang phần trăm. Với dữ liệu tầng cao, địa thế vị được đổi thành độ cao địa thế vị, nhiệt độ về độ C và độ ẩm riêng về g/kg. Các phép chuyển đổi này giúp kho dữ liệu, phép đánh giá và giao diện sử dụng cùng ý nghĩa đại lượng.

Các trạng thái được lấy tại 00, 06, 12 và 18 giờ UTC. Riêng mưa sử dụng chuỗi theo giờ để tính trung bình trong cửa sổ sáu giờ kết thúc tại mốc trạng thái. Sau khi đổi lượng mưa theo giờ về milimét, trung bình cửa sổ được diễn giải bằng mm/h. Dữ liệu các giờ cuối tháng trước được giữ lại để cửa sổ đầu tháng sau không bị đứt đoạn.

Tại đầu chuỗi, cửa sổ chưa đủ sáu giờ có thể được tính từ số giờ hiện có theo cách xử lý hiện tại. Khi lập tập đánh giá, cần nhận diện trường hợp biên này và nêu quy tắc đưa vào hoặc loại khỏi mẫu. Không được đồng nhất cường độ mưa trung bình với tổng lượng mưa sáu giờ hoặc lượng mưa tức thời.

### 3.3.2. Xử lý giá trị thiếu và giới hạn của dữ liệu

Trong khối dữ liệu theo tháng, giá trị không hữu hạn được thay bằng trung bình theo thời gian của tháng tại cùng biến và ô lưới. Nếu vị trí đó không có giá trị hữu hạn để tính trung bình, xử lý hiện tại sử dụng giá trị thay thế bằng không. Đây là cơ chế bảo đảm có thể tạo tensor đầu vào; nó không xác nhận dữ liệu đã được phục hồi đúng về mặt khí tượng.

Việc điền theo trung bình tháng làm giảm biến động và có thể sử dụng thông tin ở các thời điểm sau mốc cần dự đoán. Do đó, kết quả thực nghiệm cần ghi nhận mức độ thiếu và tỉ lệ điền dữ liệu; các mẫu có vùng mục tiêu bị điền cần được nhận diện khi chấm điểm. Khi kiểm chứng trong điều kiện dự đoán tại thời điểm thực, phải xem xét cách điền chỉ dùng thông tin có sẵn đến thời điểm khởi tạo. Chương này mô tả đúng cách xử lý hiện tại và xem đây là giới hạn phương pháp cần được kiểm soát.

Tính liên tục của thời gian được kiểm tra riêng khi tạo mẫu. Chuỗi bị thiếu mốc sáu giờ không được coi là chuỗi liên tiếp chỉ vì các bản ghi nằm cạnh nhau trong tệp. Cách kiểm tra này tránh tạo cặp học có khoảng cách thời gian khác với bước tiến mà mô hình được yêu cầu học.

### 3.3.3. Biến đổi và chuẩn hóa theo từng biến

Mưa có nhiều giá trị nhỏ hoặc bằng không, đồng thời có thể xuất hiện các giá trị lớn. Quy trình áp dụng phép biến đổi:

\[
z_{tp}=\log(1+\max(x_{tp},0)).
\]

Các biến còn lại giữ giá trị sau đổi đơn vị. Mỗi biến tiếp tục được chuẩn hóa theo trung bình và độ lệch chuẩn tính trên các mốc train:

\[
\widetilde{z}_c=\frac{z_c-\mu_c}{\sigma_c}.
\]

Trong đó, \(\mu_c\) và \(\sigma_c\) là thống kê của biến \(c\). Giá trị độ lệch chuẩn quá nhỏ được bảo vệ để tránh chia cho không. Validation và test sử dụng lại các thống kê này, không tính lại từ dữ liệu tương lai.

Phần dư sáu giờ được chuẩn hóa bằng một thang riêng. Trong xử lý hiện tại, thang này là căn trung bình bình phương của chênh lệch trong tập train:

\[
d_c=\sqrt{\frac{1}{N}\sum_{i=1}^{N}(z_{i+1,c}-z_{i,c})^2}.
\]

Đây là thang RMS của biến thiên, không phải độ lệch chuẩn đã trừ trung bình chênh lệch. Việc mô tả đúng đại lượng giúp giải thích chính xác cách cân bằng mục tiêu học giữa các biến. Giá trị \(d_c\) cũng được bảo vệ khỏi bằng không và lưu cùng thống kê chuẩn hóa.

### 3.3.4. Đặc trưng bổ sung và tạo mẫu học

Bốn kênh thời gian biểu diễn tính chu kỳ của vị trí trong năm và trong ngày bằng sin, cos. Cách biểu diễn này tránh tạo bước nhảy lớn giữa cuối và đầu một chu kỳ. Dữ liệu tĩnh, nếu có, được chuẩn hóa và ghép cùng hai trạng thái khí tượng; nếu thiếu dữ liệu tĩnh, số kênh đầu vào phải được xác định lại từ kho dữ liệu.

Với một bước dự đoán, một mẫu gồm trạng thái ở \(t-6h\), trạng thái ở \(t\) và mục tiêu ở \(t+6h\). Với huấn luyện cuộn \(R\) bước, mục tiêu là chuỗi đến \(t+6Rh\). Mẫu chỉ được chấp nhận khi có đủ mốc liên tục và toàn bộ cửa sổ từ quá khứ đến mục tiêu cuối nằm trong cùng khoảng chia dữ liệu.

Các mốc thuộc tập train có thể được xáo thứ tự khi tạo batch, nhưng không thay đổi ranh giới train/validation/test. Việc này khác với trộn ngẫu nhiên toàn bộ chuỗi trước khi chia tập, vốn có thể làm dữ liệu các giai đoạn gần nhau xuất hiện ở cả phần học và phần đánh giá.

### 3.3.5. Lưu trữ và khả năng tái lập

Kho dữ liệu lưu riêng mảng trạng thái, mốc thời gian, tọa độ, dữ liệu tĩnh và thông tin mô tả biến. Dữ liệu được đọc theo nhu cầu thay vì bắt buộc nạp toàn bộ vào bộ nhớ, phù hợp với các đợt thực nghiệm trên GPU có giới hạn tài nguyên.

Mỗi lần huấn luyện lưu cấu hình đã hợp nhất, thống kê chuẩn hóa, trường khí hậu theo tháng và khung giờ, cùng thông tin nguồn. Trường khí hậu chỉ được tính trên train và được dùng cho đối chứng hoặc dựng nền mô phỏng. Khi thay đổi danh sách biến, miền tính toán hoặc giai đoạn train, cần tạo lại bộ thống kê tương ứng để tránh dùng nhầm thông tin của lần chạy trước.

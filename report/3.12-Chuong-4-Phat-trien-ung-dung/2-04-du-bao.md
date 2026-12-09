## 4.6. Phát triển module dự báo thời tiết theo vị trí

### 4.6.1. Chức năng đã phát triển

Module bao phủ mục 2.4, cho phép xem dự báo theo giờ, theo ngày, chi tiết chỉ số và đối chiếu hôm qua với hôm nay. Web hỗ trợ tìm và chọn địa điểm; app sử dụng GPS trong luồng chính để xác định khu vực hiện tại. Cả hai nhận dữ liệu từ dịch vụ dự báo dùng chung.

Dự báo trong module này sử dụng nguồn Open-Meteo. Các biểu đồ, chỉ số cảm nhận và nội dung diễn giải không làm thay đổi bản chất nguồn dự báo; mô hình AI của hệ thống được sử dụng ở module mô phỏng tại mục 4.8.

### 4.6.2. Cách áp dụng công nghệ và luồng dữ liệu

Trên web, khi người dùng chọn địa điểm, hệ thống tải dữ liệu giờ, ngày và đối chiếu để trình bày thành một trang dự báo. Nếu đổi địa điểm trong lúc đang tải, yêu cầu cũ được hủy hoặc bỏ qua để kết quả không xuất hiện nhầm ở địa điểm mới. Các thẻ giờ, ngày và chỉ số cho phép mở thêm thông tin mà vẫn giữ ngữ cảnh dự báo.

Trên app, ứng dụng lấy vị trí GPS, xác định địa điểm tương ứng rồi tải song song dự báo giờ và ngày. Phần đối chiếu được tải sau để không làm chậm việc hiển thị thông tin chính. Nếu dữ liệu đối chiếu gặp lỗi, app vẫn giữ phần dự báo đã tải và chỉ ẩn thẻ đối chiếu.

Máy chủ thực hiện việc lấy mới, lưu và tổng hợp dữ liệu để phục vụ cả hai nền tảng. Dự báo giờ thể hiện diễn biến tại từng mốc, dự báo ngày cung cấp thông tin tổng quan, còn đối chiếu thể hiện thay đổi giữa hôm qua và hôm nay. Cách xử lý dùng chung giúp các giao diện sử dụng cùng nguồn và quy tắc tính toán.

### 4.6.3. Giao diện và thao tác

Trang web trình bày tổng quan, chuỗi giờ, danh sách ngày và các thẻ chỉ số. Người dùng chọn thẻ giờ hoặc ngày để mở chi tiết, đọc giá trị và đơn vị tương ứng. Thời điểm cập nhật, địa điểm và trạng thái thiếu dữ liệu là ngữ cảnh cần đi cùng con số.

Hình 41 minh họa cấu trúc trang dự báo web.

> [CẦN CHỤP HÌNH 41: Web, trang dự báo của một địa điểm; giữ tên địa điểm, phần tổng quan, chuỗi giờ và một phần danh sách ngày. Nếu quá dài, cắt thành hai hình con cùng trang.]

*Hình 41: Giao diện dự báo theo giờ và theo ngày trên web*

App bố trí dữ liệu thành các khối cuộn dọc, có màn hình chi tiết giờ và ngày. Hình 42 dành cho cách thể hiện trên thiết bị di động.

> [CẦN CHỤP HÌNH 42: App; ghép (a) màn hình dự báo chính sau khi cấp quyền vị trí và (b) chi tiết một giờ hoặc một ngày. Chọn cùng địa điểm, thời điểm với ảnh web nếu có thể.]

*Hình 42: Giao diện dự báo và thông tin chi tiết trên app*

### 4.6.4. Làm mới dữ liệu, dự phòng dữ liệu cũ và đối chiếu thời gian

Để hạn chế gọi nguồn ngoài lặp lại khi nhiều người cùng xem một địa điểm, hệ thống áp dụng khoảng làm mới riêng cho dữ liệu tỉnh và dữ liệu xã. Dữ liệu tỉnh được dùng trong nhiều chức năng chung, còn dữ liệu xã có thể được bổ sung khi người dùng tra cứu. Cách này giúp cân đối độ mới dữ liệu với hạn mức của dịch vụ cung cấp.

Khi nguồn ngoài tạm lỗi, hệ thống có thể tiếp tục trả dữ liệu đã lưu và đánh dấu dữ liệu cũ. Nếu địa điểm thiếu tọa độ tâm, hệ thống bỏ qua việc lấy mới thay vì sử dụng tọa độ giả; nếu hoàn toàn không có dữ liệu thì trả trạng thái rỗng. Người dùng vì vậy có thể phân biệt dữ liệu còn dùng để tham khảo với trường hợp chưa có thông tin.

Phần đối chiếu sử dụng dữ liệu lịch sử hôm qua và dự báo hôm nay theo ngày địa phương. Hệ thống tính chênh lệch từng chỉ số và phân loại tăng, giảm hoặc ít thay đổi theo ngưỡng tương ứng. Khi thiếu dữ liệu ở xã, phần đối chiếu có thể sử dụng dữ liệu tỉnh cha; riêng áp suất chỉ được so sánh khi hai bên cùng biểu diễn áp suất mực biển.

Đối chiếu này không phải phép chấm điểm sai số dự báo của cùng một ngày, vì hai vế thuộc hai ngày khác nhau. Bộ đệm so sánh dùng khóa địa điểm/ngày; giá trị chỉ được ghi khi dựng mới, tránh kéo dài thời gian sống của một ảnh chụp cũ qua mỗi lần đọc.

### 4.6.5. Kết quả triển khai và giới hạn

Chức năng dự báo đã cung cấp tổng quan thời tiết, chuỗi giờ, danh sách ngày và các màn hình chi tiết trên web và app. Web hỗ trợ chủ động chọn địa điểm; app ưu tiên dự báo tại vị trí hiện tại. Phần đối chiếu giúp người dùng nhận biết thay đổi giữa hai ngày, còn cơ chế sử dụng dữ liệu đã lưu hỗ trợ duy trì thông tin khi nguồn cập nhật gián đoạn.

Luồng dự báo chính trên app hiện phụ thuộc quyền GPS và kết quả định vị, chưa có bộ chọn địa điểm đầy đủ tương đương web. Số ngày có thể hiển thị còn phụ thuộc dữ liệu nguồn trả về. Việc thể hiện nhãn dữ liệu cũ cũng cần được kiểm tra xuyên suốt từ phản hồi máy chủ đến giao diện để người dùng nhận biết đúng độ mới.

## 4.5. Phát triển module bản đồ thời tiết

### 4.5.1. Chức năng đã phát triển

Module hiện thực mục 2.3, cung cấp không gian quan sát thời tiết gắn với địa giới và địa điểm. Web có bản đồ nền, ranh giới tỉnh/xã, các lớp chỉ số, chú giải, thanh thời gian, tìm kiếm và chọn điểm. Người dùng còn có thể theo dõi các lớp chuyên đề về không khí, biển, bão và lũ.

Trên app, bản đồ nền vector hỗ trợ kéo, phóng/thu và chọn địa điểm bằng thao tác chạm. Người dùng có sáu lớp chính để theo dõi gồm nhiệt độ, mưa, gió, mây, dông và tia cực tím; các chỉ số bổ sung được trình bày trong phần thông tin chi tiết. Cách bố trí này giúp việc đổi lớp nhanh và dễ đọc trên màn hình nhỏ.

### 4.5.2. Công nghệ và tổ chức dữ liệu

Máy chủ cung cấp dữ liệu địa lý, giá trị thời tiết, đơn vị và thang màu cho các lớp bản đồ. Web và app sử dụng các thông tin này để thể hiện màu cùng chú giải phù hợp với chỉ số đang chọn. Ranh giới được truyền bằng GeoJSON để liên kết dữ liệu với tỉnh, xã và các đối tượng địa lý.

Dữ liệu thời tiết được tổ chức trên lưới điểm nằm trong ranh giới tỉnh, có bổ sung các điểm biển cho khu vực đặc thù. Mỗi xã được liên kết với điểm lưới gần tâm xã để phục vụ tra cứu. Cách tổ chức này giảm nhu cầu lấy dữ liệu riêng cho toàn bộ xã, đồng thời tạo nền cho lớp bản đồ nhiệt; độ chi tiết hiển thị vẫn phụ thuộc khoảng cách giữa các điểm lưới.

Web sử dụng Leaflet/React Leaflet để điều khiển bản đồ và các lớp phủ, kết hợp MapLibre cho bản đồ nền vector. App sử dụng MapLibre native và cùng tài nguyên bản đồ nền do máy chủ cung cấp. Hai giao diện duy trì trạng thái lớp, thời điểm và địa điểm đang chọn để nội dung chi tiết phù hợp với vùng người dùng đang quan sát.

### 4.5.3. Giao diện và thao tác trên web/app

Trên web, người dùng chọn lớp, đọc chú giải, di chuyển bản đồ và chọn tỉnh hoặc địa điểm để xem dữ liệu. Khi phóng tới mức chi tiết, hệ thống nạp ranh giới và dữ liệu xã phù hợp. Thanh thời gian cho phép xem sự thay đổi theo giờ; các lớp bão, lũ hoặc biển có cửa sổ thông tin theo đối tượng.

Hình 39 minh họa bản đồ web với đủ ngữ cảnh lớp và thời gian.

> [CẦN CHỤP HÌNH 39: Web, lớp nhiệt độ hoặc mưa; hiển thị chú giải, thanh thời gian, thời điểm dữ liệu và cửa sổ một địa điểm. Chọn mức thu phóng còn đọc rõ địa giới.]

*Hình 39: Giao diện bản đồ thời tiết và thông tin địa điểm trên web*

Trên app, tìm kiếm đặt gần vùng bản đồ, lớp được chọn qua bảng nổi và thông tin địa điểm mở trong bảng trượt. Hình 40 thể hiện thao tác phù hợp với màn hình nhỏ.

> [CẦN CHỤP HÌNH 40: App; ghép (a) bản đồ với menu sáu lớp và (b) bảng chi tiết của một tỉnh/xã. Giữ chú giải hoặc tên lớp trong ảnh để đọc được ý nghĩa màu.]

*Hình 40: Giao diện chọn lớp và xem chi tiết bản đồ thời tiết trên app*

### 4.5.4. Nội suy bản đồ nhiệt và quản lý tải dữ liệu

Để chuyển giá trị tại các điểm lưới thành lớp màu liên tục, web áp dụng nội suy khoảng cách có trọng số. Hàm cốt lõi makeInterpolator sử dụng dạng Shepard cải tiến, với trọng số ((R − d)/(R × d))² cho điểm trong bán kính R; khoảng cách kinh độ được hiệu chỉnh theo vĩ độ. Nếu vị trí cần vẽ trùng điểm mẫu thì lấy trực tiếp giá trị đó; nếu không có mẫu trong bán kính thì lấy điểm gần nhất.

Lớp màu được cắt theo ranh giới địa lý và dựng theo từng phần để giảm ảnh hưởng đến thao tác bản đồ. Trong lúc dữ liệu mới đang được xử lý, ứng dụng giữ lớp hiển thị cũ; khi dữ liệu không đổi thì tránh dựng lại ảnh. Nhờ cách xử lý này, bản đồ hạn chế nhấp nháy khi cập nhật. Nội suy phục vụ trực quan hóa và không làm tăng độ chính xác vật lý của dữ liệu nguồn.

Trên app, dữ liệu được giữ theo lớp và mốc thời gian; những yêu cầu trùng đang chờ được gom lại để hạn chế tải lặp. Khi xem chi tiết, ứng dụng ưu tiên nạp địa giới xã của các tỉnh trong khung nhìn. Giá trị giữa hai mốc thời gian được chuyển tiếp để màu thay đổi đều hơn khi phát chuỗi, nhưng vẫn dựa trên các mốc dự báo đã có.

Khi người dùng tìm kiếm hoặc chọn địa điểm liên tục, ứng dụng chỉ nhận kết quả còn phù hợp với lựa chọn mới nhất. Phản hồi của yêu cầu cũ không được dùng để ghi đè thông tin đang xem. Cơ chế này giúp tên địa điểm, bảng chi tiết và trạng thái bản đồ được giữ nhất quán khi mạng trả kết quả không theo thứ tự gửi.

### 4.5.5. Kết quả triển khai và giới hạn

Chức năng bản đồ đã hỗ trợ quan sát thời tiết theo vùng, đổi lớp, xem diễn biến theo thời gian và mở thông tin địa điểm trên cả web và app. Web có phạm vi lớp chuyên đề rộng hơn, còn app tập trung sáu lớp chính và thao tác chạm. Người dùng có thể tiếp cận cùng dữ liệu địa lý và thời tiết qua cách trình bày phù hợp với từng nền tảng.

Độ chi tiết của bản đồ còn phụ thuộc mật độ lưới, độ mới dữ liệu và khả năng tải tài nguyên nền. Khi mạng chậm hoặc thiết bị có cấu hình thấp, thời gian tải và độ mượt thao tác cần được đánh giá thêm. Hiệu ứng chuyển tiếp màu chỉ hỗ trợ hiển thị giữa các mốc dữ liệu đã có.

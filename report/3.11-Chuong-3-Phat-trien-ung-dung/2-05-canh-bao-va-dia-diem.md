## 3.7. Phát triển module cảnh báo thời tiết và địa điểm cá nhân

### 3.7.1. Chức năng và phạm vi đã triển khai

Module hiện thực mục 2.5, gồm xem cảnh báo theo vùng, phân biệt mức độ, lọc thời gian và quản lý địa điểm phục vụ theo dõi cá nhân. Web có danh sách cảnh báo, lớp hiển thị trên bản đồ, địa điểm yêu thích và cấu hình khung giờ đi lại. App có danh sách/bảng cảnh báo trên bản đồ, bộ lọc, biểu tượng theo vùng và màn hình chỉnh khung giờ đi lại trong tài khoản.

App đã hỗ trợ xem cảnh báo và thiết lập khung giờ đi lại theo tài khoản, nhưng chưa có màn hình thêm/xóa địa điểm yêu thích đầy đủ như web. Vì vậy người dùng web có thể quản lý danh sách địa điểm theo dõi trực tiếp, còn app mới đáp ứng một phần nhu cầu cá nhân hóa này.

### 3.7.2. Tổ chức xử lý cảnh báo

Hệ thống kết hợp chuỗi dự báo và dữ liệu chuyên đề để đánh giá cảnh báo theo vùng. Các ngưỡng được cấu hình theo loại hiện tượng, thời điểm và thời lượng ảnh hưởng. Hàm cốt lõi evaluate trong bộ luật cảnh báo nhận chuỗi dữ liệu cùng thời điểm đánh giá, sau đó trả những cảnh báo còn hiệu lực hoặc sắp xảy ra để hai giao diện sử dụng.

Luật được tổ chức theo đặc điểm chỉ số: nắng nóng/rét dựa vào thống kê ngày; mưa lớn xét tổng trên cửa sổ trượt; gió, sương mù hoặc băng giá xét đoạn thời gian phù hợp; biển, bão và lũ có luồng dữ liệu chuyên biệt. Dịch vụ trả loại cảnh báo, mức độ, địa điểm, khoảng hiệu lực và dữ liệu giải thích để web/app dùng chung.

Địa điểm yêu thích và khung giờ đi lại được lưu theo tài khoản. Các thông tin này giúp người dùng truy cập nhanh vùng thường theo dõi và làm căn cứ lựa chọn cảnh báo, thông báo phù hợp. Khi thay đổi địa điểm hoặc giờ đi lại, ngữ cảnh theo dõi cá nhân cũng được cập nhật.

### 3.7.3. Giao diện web và app

Web cho phép mở danh sách, chọn vùng có cảnh báo và đọc nội dung chi tiết; khu vực yêu thích giúp truy cập nhanh các địa điểm đã lưu. Hình 43 minh họa hai thao tác trong cùng ngữ cảnh theo dõi.

> [CẦN CHỤP HÌNH 43: Web, bảng cảnh báo theo vùng và danh sách địa điểm yêu thích. Nếu hai nội dung không thể nằm rõ trên một ảnh, dùng hình con (a), (b); không ghép các trang không liên quan.]

*Hình 43: Giao diện cảnh báo thời tiết và địa điểm yêu thích trên web*

App dùng bộ lọc hôm nay/48 giờ và mức nguy hiểm, danh sách nhóm theo vùng cùng bảng chi tiết. Hình 44 thể hiện cách người dùng thu hẹp cảnh báo cần xem.

> [CẦN CHỤP HÌNH 44: App; ghép (a) bộ lọc và danh sách cảnh báo theo vùng với (b) một vùng đã mở chi tiết. Chỉ chụp trạng thái rỗng nếu thực tế không có cảnh báo; không tạo dữ liệu cảnh báo giả để chụp.]

*Hình 44: Giao diện lọc và xem cảnh báo thời tiết trên app*

### 3.7.4. Xử lý khoảng thời gian và đồng nhất danh sách với bản đồ

Việc xác định khoảng cảnh báo phải phù hợp với ý nghĩa của từng chỉ số. Chỉ số tức thời đại diện giờ bắt đầu tại mốc T, còn lượng mưa tại T là tổng của giờ trước đó, nên hai nhóm được xử lý bằng cửa sổ thời gian khác nhau. Các cảnh báo dựa vào thống kê ngày cũng cần đủ dữ liệu của ngày để tránh đánh giá chỉ từ phần thời gian còn lại.

Trên app, cảnh báo được nhóm theo vùng, lọc theo thời gian và sắp xếp theo mức độ. Danh sách và biểu tượng bản đồ cùng sử dụng kết quả đã lọc, giúp người dùng nhìn thấy thông tin nhất quán ở hai cách xem. Biểu tượng được đặt theo tọa độ địa lý của vùng nên giữ đúng vị trí khi kéo hoặc phóng bản đồ.

Mỗi vùng được chọn biểu tượng đại diện theo mức ưu tiên; những vùng không đủ điều kiện hiển thị biểu tượng hoặc thiếu tọa độ không được tự gán tọa độ giả. Dùng chung tập nhóm giữa danh sách và bản đồ giúp giảm trường hợp người dùng tắt một loại cảnh báo trong danh sách nhưng vẫn thấy biểu tượng tương ứng trên bản đồ.

### 3.7.5. Kết quả triển khai và giới hạn

Module đã cung cấp cảnh báo theo vùng với mức độ và thời gian ảnh hưởng, hỗ trợ người dùng thu hẹp những hiện tượng cần quan tâm. Web kết hợp cảnh báo với địa điểm yêu thích, còn app hỗ trợ xem nhanh qua danh sách và biểu tượng trên bản đồ. Kết quả kiểm thử các luật và truy vấn cảnh báo được tổng hợp tại mục 3.16.

Độ bao phủ cảnh báo phụ thuộc chuỗi dự báo, số giờ hợp lệ và dữ liệu chuyên đề. Những trạm còn thiếu ngưỡng lũ hoặc nguồn cập nhật gián đoạn có thể chưa cung cấp đủ thông tin để đánh giá. Phần quản lý địa điểm yêu thích trên app cũng còn thiếu so với web.

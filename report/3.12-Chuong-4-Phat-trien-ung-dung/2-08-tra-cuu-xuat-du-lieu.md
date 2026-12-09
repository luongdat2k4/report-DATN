## 4.10. Phát triển module tra cứu và xuất dữ liệu khí tượng

### 4.10.1. Chức năng và phạm vi trên hai nền tảng

Module bao phủ mục 2.8, gồm tra cứu lượt thu thập đầu vào, tìm dữ liệu lịch sử, xem chuỗi chỉ số và xuất Excel. Web và app đều có các khu vực dữ liệu đầu vào, dữ liệu lịch sử và tác vụ xuất. Trên app, người dùng còn có thể tải tệp và mở bảng chia sẻ của hệ điều hành.

Nhà nghiên cứu và quản trị được truy cập nhóm dữ liệu; các quyền sửa nguồn hoặc mô hình được tách sang mục 4.11. Tác vụ xuất lưu người yêu cầu và tiêu chí lọc để việc tải tệp có thể được kiểm soát ở backend. Xuất kết quả mô phỏng còn yêu cầu quyền truy cập phiên tương ứng.

### 4.10.2. Triển khai tra cứu và tổng hợp chuỗi

Phần dữ liệu đầu vào cho phép xem nguồn, loại dữ liệu, thời điểm tiếp nhận, trạng thái xử lý và lỗi phát sinh. Người dùng có thể theo dõi quá trình cập nhật dữ liệu và xác định những lượt cần kiểm tra. Nội dung này phản ánh lịch sử thu thập, tách với bảng giá trị thời tiết đã được chuẩn hóa để tra cứu.

Khi tra cứu lịch sử, hệ thống kiểm tra loại tổng hợp và khoảng thời gian, sau đó trả kết quả theo từng trang. Khoảng truy vấn được giới hạn tại máy chủ để tránh tải quá nhiều dữ liệu cùng lúc. Tên vùng, thời gian và các chỉ số được trình bày cùng nhau để người dùng đọc kết quả theo điều kiện đã chọn.

Trên app, chuỗi biểu đồ được tải theo từng trang và giới hạn mặc định 800 điểm để cân đối lượng dữ liệu với khả năng hiển thị trên thiết bị. Vì vậy biểu đồ có thể chưa thể hiện toàn bộ các mẫu trong khoảng lọc. Tác vụ xuất được thực hiện riêng tại máy chủ theo tiêu chí yêu cầu, không chỉ lấy các điểm đang có trên biểu đồ.

Hình 49 minh họa việc lọc và đọc lịch sử trên web.

> [CẦN CHỤP HÌNH 49: Web, thẻ dữ liệu lịch sử/thực đo; giữ bộ lọc vùng, khoảng ngày, đơn vị và bảng hoặc biểu đồ. Chụp dữ liệu có nguồn và thời gian thực.]

*Hình 49: Giao diện tra cứu dữ liệu khí tượng lịch sử trên web*

Hình 50 thể hiện chức năng tương ứng trên app.

> [CẦN CHỤP HÌNH 50: App, thẻ Thực đo trong Dữ liệu & AI; hiển thị bộ lọc và bảng/biểu đồ. Có thể dùng hai hình con nếu cần cuộn để thấy kết quả.]

*Hình 50: Giao diện tra cứu dữ liệu khí tượng lịch sử trên app*

### 4.10.3. Xuất Excel bất đồng bộ

Để tránh chờ một yêu cầu tải kéo dài, xuất Excel được thực hiện theo tác vụ nền. Sau khi kiểm tra tập dữ liệu, bộ lọc và quyền, hệ thống tiếp nhận công việc và trả trạng thái để người dùng theo dõi. Tác vụ lần lượt ở trạng thái chờ, đang xử lý, hoàn thành hoặc lỗi; nút tải được sử dụng khi kết quả đã sẵn sàng.

Hệ thống hỗ trợ xuất dữ liệu lịch sử, lượt thu thập và kết quả mô phỏng. Dữ liệu được đọc và ghi theo dòng để hạn chế mức sử dụng bộ nhớ khi tệp lớn. Khi hoàn thành, tác vụ ghi nhận số dòng, kích thước và thời hạn tải; nếu vượt giới hạn số dòng, kết quả kèm trạng thái cho biết dữ liệu đã bị cắt.

Điểm tải xuống kiểm tra trạng thái hoàn thành, quyền và khả năng tồn tại của tệp. Sau khi hết thời hạn, một tác vụ từng hoàn thành không có nghĩa đường tải vẫn luôn dùng được. Tệp kết quả được lưu trên hệ thống tệp của máy chủ theo cấu hình; mô hình này cần lưu trữ chia sẻ hoặc định tuyến phù hợp nếu triển khai nhiều máy.

### 4.10.4. Tải tệp trên web và chia sẻ trên app

Web cho phép theo dõi tác vụ và tải tệp sau khi hoàn thành. App cập nhật các tác vụ đang xử lý theo chu kỳ ba giây; người dùng chọn tải rồi chia sẻ tệp qua bảng thao tác của hệ điều hành. Hai nền tảng cùng nhận kết quả được tạo tại máy chủ.

Sau khi tải trên app, tệp được lưu tạm trên thiết bị với tên do máy chủ cung cấp. Tên được xử lý trước khi ghi để tránh ký tự phân cách đường dẫn. Bản tải xuống này phục vụ mở/chia sẻ trên thiết bị, còn tệp gốc trên máy chủ tiếp tục chịu thời hạn lưu của tác vụ.

Hình 51 minh họa trạng thái tác vụ xuất trên web.

> [CẦN CHỤP HÌNH 51: Web, danh sách tác vụ xuất có một mục hoàn thành, số dòng và nút tải; giữ cờ cắt dữ liệu nếu tác vụ thực tế có. Không hiển thị đường dẫn máy chủ chứa thông tin riêng.]

*Hình 51: Giao diện theo dõi và tải tác vụ xuất Excel trên web*

Hình 52 dành cho thao tác native sau khi tải tệp trên app.

> [CẦN CHỤP HÌNH 52: App; ghép danh sách xuất và bảng chia sẻ tệp .xlsx sau một lần tải thành công. Che tên tài khoản/đích chia sẻ cá nhân.]

*Hình 52: Giao diện tải và chia sẻ tệp Excel trên app*

### 4.10.5. Kết quả triển khai và giới hạn

Chức năng đã hỗ trợ lọc dữ liệu, xem bảng/biểu đồ và tạo tác vụ xuất trên cả web và app. Người dùng theo dõi được tiến trình tạo Excel và tải khi sẵn sàng; app bổ sung thao tác chia sẻ tệp. Việc xác nhận nội dung Excel cần đối chiếu số dòng, đơn vị và khoảng lọc như phần kiểm thử tại mục 4.16.

Các giới hạn hiện tại gồm số điểm biểu đồ app, khoảng thời gian truy vấn, số dòng xuất và thời hạn tải. Tệp được lưu trên máy chủ theo cấu hình cục bộ; việc triển khai nhiều máy cần tổ chức lưu trữ phù hợp. Tác vụ đang chạy có thể bị gián đoạn khi tiến trình máy chủ dừng, nên khả năng phục hồi công việc còn cần hoàn thiện.

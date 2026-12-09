## 4.14. Phát triển module thông báo

### 4.14.1. Chức năng đã phát triển

Module hiện thực mục 2.12, gồm xem danh sách, theo dõi số chưa đọc, lọc, đánh dấu đã đọc, ẩn thông báo và cấu hình nhận. Web có trang thông báo và khu vực gửi thông báo hệ thống dành cho quản trị viên. App có danh sách thông báo trong nhóm tài khoản cùng màn hình thiết lập điều kiện nhận.

Backend đã hỗ trợ đăng ký thiết bị và gửi thông báo qua FCM. Tuy nhiên, app hiện mới cung cấp hộp thông báo khi truy cập ứng dụng, chưa hoàn thiện luồng đăng ký thiết bị và nhận thông báo đẩy khi chạy nền. Vì vậy hai kênh này được phân biệt trong phạm vi kết quả triển khai.

### 4.14.2. Tổ chức dữ liệu và cơ chế sinh thông báo

Hệ thống sử dụng cảnh báo thời tiết, dự báo theo giờ đi lại và bản tin ngày để tạo thông báo phù hợp với từng tài khoản. Người nhận được lựa chọn dựa trên địa điểm theo dõi và cài đặt nhận. Ngoài nội dung tự động, quản trị viên có thể gửi thông báo hệ thống qua khu vực quản trị.

Nội dung sự kiện được tách khỏi trạng thái của từng người nhận. Nhờ đó một sự kiện có thể gửi tới nhiều tài khoản, trong khi mỗi người vẫn có trạng thái đọc và ẩn độc lập. Hệ thống kiểm soát sự kiện cùng cặp người nhận để hạn chế tạo thông báo trùng khi tác vụ đánh giá lặp lại.

Người dùng chỉ đọc và thay đổi trạng thái những thông báo thuộc tài khoản của mình. Việc đánh dấu đã đọc hoặc ẩn một mục không làm thay đổi hộp thông báo của người khác. Danh sách được chia trang để tải thêm khi cần thay vì lấy toàn bộ lịch sử cùng lúc.

### 4.14.3. Giao diện và cách sử dụng trên hai nền tảng

Trên web, người dùng mở danh sách từ thanh điều hướng hoặc biểu tượng thông báo, chọn bộ lọc, đọc chi tiết rồi đánh dấu đã đọc/ẩn. Quản trị viên nhập tiêu đề, nội dung và thông tin phát hành tại thẻ thông báo hệ thống; đây là quyền riêng với việc đọc hộp thông báo cá nhân.

Hình 59 minh họa danh sách thông báo web.

> [CẦN CHỤP HÌNH 59: Web, trang thông báo có bộ lọc và trạng thái chưa đọc; mở một nội dung thật từ tài khoản thử nghiệm. Có thể bổ sung hình con gửi thông báo quản trị nếu cần chứng minh luồng đó.]

*Hình 59: Giao diện quản lý thông báo theo tài khoản trên web*

Trên app, thông báo được tải theo trang gồm 20 mục, có số chưa đọc và thao tác đọc/ẩn. Khi người dùng đổi bộ lọc trong lúc đang tải, phản hồi cũ được bỏ qua để danh sách phù hợp với lựa chọn mới. Hình 60 thể hiện danh sách và khu vực cấu hình nhận.

> [CẦN CHỤP HÌNH 60: App; ghép (a) danh sách thông báo và (b) cài đặt mức nhận/giờ yên lặng. Không dùng một thông báo của hệ điều hành để minh chứng FCM nếu chưa chạy được luồng push.]

*Hình 60: Giao diện danh sách và cài đặt thông báo trên app*

### 4.14.4. Khử trùng, cài đặt nhận và kênh đẩy

Các lượt đánh giá có thể lặp lại khi dữ liệu được cập nhật. Hệ thống gắn dấu nhận diện cho sự kiện và kiểm soát liên kết với người nhận để hạn chế thông báo trùng; các lượt tạo thông báo trong cùng tiến trình cũng được thực hiện tuần tự. Nhờ đó, việc cập nhật cảnh báo không mặc nhiên tạo thêm một mục giống nhau sau mỗi lần chạy.

Người dùng có thể thiết lập loại thông báo, phạm vi địa điểm, mức độ và giờ yên lặng. Các cài đặt này được lưu theo tài khoản tại máy chủ, nên có thể đọc lại từ web và app. Cơ chế này khác với đơn vị và ngôn ngữ của app đang lưu cục bộ.

Kênh FCM hỗ trợ chuyển phát tới thiết bị đã đăng ký, nhưng cần cấu hình gửi, token thiết bị hợp lệ, quyền hệ điều hành và chức năng tiếp nhận trên app. Việc một thông báo xuất hiện trong danh sách tài khoản chưa có nghĩa thông báo đó đã được đẩy tới thiết bị.

### 4.14.5. Kết quả triển khai và giới hạn

Module đã cung cấp hộp thông báo và cài đặt nhận trên cả web và app. Người dùng có thể theo dõi mục chưa đọc, xem nội dung và quản lý trạng thái cá nhân; quản trị viên có thể phát hành thông báo trên web. Kết quả kiểm thử phần xử lý thông báo được tổng hợp tại mục 4.16.

Phần tiếp nhận thông báo đẩy trên app còn cần hoàn thiện. Việc kiểm tra tiếp theo bao gồm trạng thái đã đọc giữa web/app, thay đổi bộ lọc khi mạng chậm và khả năng gửi tới thiết bị khi token không còn hợp lệ. Những nội dung này quyết định mức hoàn chỉnh của trải nghiệm thông báo trên thiết bị.

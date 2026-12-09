## 4.2. Tổ chức triển khai hệ thống trên web và app

### 4.2.1. Tổ chức các thành phần và nơi lưu dữ liệu

Backend được chia thành các dịch vụ chịu trách nhiệm cho từng nhóm nghiệp vụ. Các dịch vụ sử dụng chung cơ chế phản hồi, xử lý lỗi và xác thực, đồng thời đăng ký địa chỉ và nhận cấu hình từ thành phần hạ tầng tập trung. Cách triển khai này cho phép web và app sử dụng thống nhất các quy tắc nghiệp vụ. Bảng 38 trình bày trách nhiệm của các thành phần trong môi trường phát triển.

**Bảng 38: Các thành phần trong cấu hình triển khai phát triển**

| Thành phần | Cổng theo tài liệu/cấu hình | Trách nhiệm chính |
|---|---|---|
| service-registry | 8761 | Đăng ký và khám phá dịch vụ |
| config-service | 8888 | Cung cấp cấu hình tập trung |
| api-gateway | 8080 | Điểm vào /api/v1, định tuyến và kiểm tra token |
| service1 | 8081 | Địa lý, bản đồ, cảnh báo, địa điểm, tùy chọn và thông báo |
| service2 | 8082 | Dự báo theo vị trí, đối chiếu, lịch sử và lưu trữ lượt phát hành |
| hazelcast-service | 8083; 5701 | Dịch vụ bộ nhớ đệm và giao tiếp cụm Hazelcast |
| authen-service | 8084 | Xác thực, hồ sơ, quản trị tài khoản và nhật ký |
| simulation-service | 8085 | Kịch bản, phiên mô phỏng, đánh giá, xuất tệp, nguồn và phiên bản mô hình |
| chatbot-service | 8086 | Hội thoại và điều phối truy vấn sang các dịch vụ nghiệp vụ |
| ai-engine | 8090 | Nạp mô hình và suy luận mô phỏng bằng Python |
| MongoDB | 27017 | Lưu dữ liệu tài khoản và dữ liệu nghiệp vụ |

Dữ liệu được chia thành hai nhóm lưu trữ chính: thông tin tài khoản, mật khẩu, liên kết đăng nhập, phiên và nhật ký; dữ liệu khí tượng, địa giới, cảnh báo, mô phỏng, mô hình và hội thoại. Sự phân chia này giúp tổ chức các nghiệp vụ xác thực tách biệt với dữ liệu thời tiết, đồng thời cho phép những chức năng trên web và app truy cập cùng thông tin theo tài khoản.

Mỗi yêu cầu được xử lý qua các bước tiếp nhận, kiểm tra dữ liệu và quyền, thực hiện nghiệp vụ, truy xuất lưu trữ rồi trả kết quả. Những quy tắc như kiểm tra chủ sở hữu phiên mô phỏng hoặc từ chối tài khoản không đủ quyền được thực hiện tại máy chủ. Vì vậy người dùng nhận cùng quyết định nghiệp vụ dù thao tác từ web hay app.

Mối liên hệ giữa giao diện, các dịch vụ xử lý và nơi lưu dữ liệu được thể hiện tại Hình 34.

> [CẦN BỔ SUNG SƠ ĐỒ HÌNH 34: Thể hiện web và app đi qua api-gateway; gateway nối authen-service, service1, service2, simulation-service và chatbot-service; simulation-service nối ai-engine; các dịch vụ sử dụng MongoDB và Hazelcast theo cấu hình. Đặt Eureka/Config ở nhóm hạ tầng; phân biệt mũi tên truy vấn nghiệp vụ với đăng ký/cấu hình. Không vẽ web/app gọi trực tiếp MongoDB hoặc ai-engine.]

*Hình 34: Sơ đồ liên kết các thành phần triển khai của WeatherTwin AI*

### 4.2.2. Tổ chức phía web và phía app

Giao diện web được tổ chức theo các nhóm bản đồ, dự báo, mô phỏng, dữ liệu, tài khoản, thông báo và quản trị. Các trang chính được tải theo nhu cầu để giảm lượng giao diện cần nạp ban đầu. Khách có thể xem bản đồ và dự báo; các chức năng cá nhân yêu cầu đăng nhập; mô phỏng và dữ liệu & AI dành cho nhà nghiên cứu hoặc quản trị viên; quản lý người dùng dành cho quản trị viên.

Ứng dụng di động được tổ chức thành phần khởi tạo, các màn hình nghiệp vụ và nhóm tiện ích dùng chung. Provider hỗ trợ cập nhật trạng thái để màn hình thể hiện đang tải, có dữ liệu, không có dữ liệu hoặc lỗi; Dio đảm nhiệm kết nối đến backend. Các màn hình được chia thành những vùng nội dung và thao tác phù hợp với kích thước thiết bị.

App có thanh điều hướng chính gồm bản đồ, dự báo, dữ liệu và tài khoản; trợ lý thời tiết được mở thành màn hình hội thoại riêng. Khi người dùng chọn Dữ liệu & AI, ứng dụng kiểm tra vai trò trước khi hiển thị nội dung. Máy chủ tiếp tục kiểm tra quyền đối với từng yêu cầu để bảo vệ dữ liệu và thao tác quản trị.

### 4.2.3. Kết nối, quản lý phiên và quy ước dữ liệu

Web và app tự gắn thông tin xác thực cùng ngôn ngữ vào yêu cầu khi cần. Nếu phiên cần làm mới, các yêu cầu được phối hợp để giảm việc cấp lại token nhiều lần cùng lúc. Người dùng có thể tiếp tục thao tác khi làm mới thành công; khi không thể khôi phục phiên, ứng dụng xử lý theo trạng thái đăng nhập và quyền truy cập của chức năng.

Kết quả xử lý gồm trạng thái, thông báo và dữ liệu để giao diện hiển thị; lỗi nhập liệu được liên kết với trường cần sửa. Bản đồ nhận dữ liệu địa lý theo định dạng GeoJSON, còn tải Excel nhận nội dung tệp. Theo quy ước của hệ thống, mã HTTP 403 biểu thị token hết hạn; các lỗi xác thực hoặc quyền khác sử dụng HTTP 401 kèm mã nghiệp vụ để phân biệt.

Các yêu cầu xác thực được kiểm tra tại gateway và tiếp tục được kiểm tra trong dịch vụ nghiệp vụ. Dịch vụ không dựa vào header do phía khách tự gửi để xác định người dùng. Luồng chatbot chuyển tiếp token của chính người gọi khi truy vấn hoặc chạy mô phỏng, do đó không tạo một tài khoản dịch vụ có quyền nghiên cứu thay cho mọi người dùng.

Thời gian được trao đổi theo ISO-8601 và chuyển sang múi giờ nghiệp vụ khi tổng hợp theo ngày hoặc hiển thị. Tốc độ gió trong dự báo và mô phỏng sử dụng m/s; giao diện chuyển đổi sang km/h theo tùy chọn. Giá trị thiếu được thể hiện bằng trạng thái không có dữ liệu thay vì gán thành 0.

### 4.2.4. Phạm vi hiện thực trên từng nền tảng

Bảng 39 tổng hợp những chức năng đã phát triển trên từng nền tảng và phần xử lý dùng chung. Các giới hạn về kiểm chứng khi vận hành được tổng hợp riêng tại mục 4.16.

**Bảng 39: Phạm vi chức năng trên web, app và backend dùng chung**

| Module/nhóm chức năng | Triển khai trên web | Triển khai trên app | Thành phần dùng chung |
|---|---|---|---|
| Đăng ký, mục 2.1 | Biểu mẫu đăng ký | Biểu mẫu đăng ký; không có ô điện thoại/đơn vị trong luồng chính | Xác thực, hồ sơ và mật khẩu |
| Đăng nhập, mục 2.2 | Mật khẩu, chọn nhà cung cấp liên kết, callback | Mật khẩu và Google ID token | Xác thực và quản lý phiên |
| Bản đồ, mục 2.3 | Nhiều lớp, lưới nhiệt, địa giới, thời gian và các lớp chuyên đề | MapLibre native; sáu lớp chọn chính, địa giới và thời gian | Dữ liệu bản đồ, địa lý và cấu hình lớp |
| Dự báo, mục 2.4 | Chọn địa điểm, giờ/ngày, chi tiết và đối chiếu | Luồng chính theo GPS, giờ/ngày, chi tiết và đối chiếu | Dữ liệu dự báo theo vị trí |
| Cảnh báo và địa điểm, mục 2.5 | Cảnh báo, yêu thích và cấu hình đi lại | Cảnh báo trên bản đồ; có cấu hình giờ đi lại, chưa có màn hình quản lý yêu thích đầy đủ tương đương web | Đánh giá cảnh báo và địa điểm theo tài khoản |
| Tạo và chạy mô phỏng, mục 2.6 | Trình tạo kịch bản và quản lý phiên | Chưa có trình tạo kịch bản riêng; có xác nhận đề xuất trong chatbot | Xử lý kịch bản và suy luận mô hình |
| Kết quả và đánh giá, mục 2.7 | Bản đồ, chuỗi kết quả, đánh giá và xuất tệp | Chưa có màn hình phân tích tương đương; chatbot có thể trả nội dung kết quả | Lưu kết quả và tính sai số |
| Tra cứu và xuất dữ liệu, mục 2.8 | Dữ liệu đầu vào, lịch sử, biểu đồ và tác vụ xuất | Các thẻ tương ứng; tải và chia sẻ Excel | Tra cứu và xuất dữ liệu |
| Nguồn và mô hình, mục 2.9 | Tra cứu, quản lý theo quyền | Có thẻ nguồn/mô hình và biểu mẫu theo quyền | Quản lý nguồn và vòng đời mô hình |
| Quản trị tài khoản và nhật ký, mục 2.10 | Trang quản trị người dùng, vai trò, nhật ký | Chưa có quản trị người dùng; có nhật ký cá nhân trong tài khoản | Quản lý tài khoản và nhật ký |
| Hồ sơ và tùy chọn, mục 2.11 | Hồ sơ, mật khẩu, tùy chọn đồng bộ backend | Hồ sơ, mật khẩu, nhật ký; đơn vị/ngôn ngữ lưu cục bộ theo tài khoản | Hồ sơ/mật khẩu dùng chung; cơ chế lưu tùy chọn khác nhau |
| Thông báo, mục 2.12 | Danh sách, cài đặt, gửi thông báo quản trị | Danh sách và cài đặt; chưa hoàn thiện nhận thông báo đẩy | Hộp thông báo và quản lý thiết bị |
| Trợ lý thời tiết, mục 2.13 | Khung chat, lịch sử và xác nhận hành động | Màn hình chat, lịch sử và xác nhận hành động | Hội thoại và truy vấn dữ liệu nghiệp vụ |

### 4.2.5. Trình tự khởi động và phạm vi triển khai

Trong môi trường phát triển, cơ sở dữ liệu, dịch vụ đăng ký và cấu hình tập trung được khởi động trước, tiếp đến là bộ nhớ đệm, các dịch vụ nghiệp vụ và cổng vào. Máy chủ suy luận và mô hình ngôn ngữ được khởi động khi sử dụng mô phỏng hoặc trợ lý. Web và app cùng kết nối đến cổng vào chung theo địa chỉ phù hợp với môi trường chạy.

Việc tách dịch vụ giúp các chức năng có cách xử lý phù hợp khi một thành phần gặp lỗi. Chẳng hạn, dự báo có thể sử dụng dữ liệu đã lưu khi nguồn cập nhật gián đoạn, trong khi mô phỏng sẽ thông báo chưa sẵn sàng nếu thiếu mô hình. Hiện hệ thống tập trung vào môi trường phát triển; khả năng chịu tải nhiều máy và chuyển đổi dự phòng chưa được đánh giá.

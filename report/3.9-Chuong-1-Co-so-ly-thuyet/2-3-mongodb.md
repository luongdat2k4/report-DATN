### 2.3. MongoDB

#### 2.3.1. Giới thiệu

MongoDB là hệ quản trị cơ sở dữ liệu hướng tài liệu. Thông tin được lưu dưới dạng các tài liệu gồm những trường dữ liệu và cấu trúc lồng nhau, thay vì bắt buộc biểu diễn toàn bộ dữ liệu bằng các bảng có cấu trúc cố định [9]. Cách lưu trữ này phù hợp với những hệ thống có nhiều loại dữ liệu và thuộc tính của từng loại có thể khác nhau.

Trong đồ án, MongoDB được sử dụng để lưu trữ thông tin tài khoản, dữ liệu khí tượng, địa giới hành chính, dự báo, kịch bản và lịch sử mô phỏng. Các dịch vụ phía máy chủ đảm nhiệm việc truy cập, xử lý và cung cấp dữ liệu cho ứng dụng web và di động. Nhờ đó, dữ liệu có thể được quản lý tập trung và sử dụng nhất quán giữa các chức năng.

#### 2.3.2. Đặc điểm của MongoDB

MongoDB có những đặc điểm phù hợp với dữ liệu thời tiết và dữ liệu không gian của hệ thống:

- **Cấu trúc tài liệu linh hoạt:** một tài liệu có thể chứa nhiều chỉ số thời tiết gắn với địa điểm và thời điểm cụ thể. Những loại dữ liệu khác nhau có thể có thêm trường riêng phù hợp với nội dung cần lưu.
- **Hỗ trợ truy vấn và chỉ mục:** các trường về địa điểm, thời gian hoặc loại dữ liệu có thể được lập chỉ mục để phục vụ việc tìm kiếm và tra cứu thường xuyên.
- **Lưu trữ dữ liệu không gian:** tọa độ và ranh giới địa lý có thể được biểu diễn trong tài liệu, tạo cơ sở cho các chức năng tra cứu khu vực trên bản đồ.
- **Lưu thông tin có cấu trúc lồng nhau:** một kịch bản mô phỏng hoặc bản ghi dự báo có thể chứa tham số, kết quả và thông tin liên quan trong cùng cấu trúc tài liệu khi phù hợp với cách truy cập của ứng dụng.
- **Quản lý lịch sử dữ liệu:** thông tin về nguồn, thời điểm thu thập và các lần chạy mô phỏng có thể được lưu để phục vụ việc tra cứu và đối chiếu về sau.

#### 2.3.3. Lý do lựa chọn MongoDB

- Dữ liệu của đồ án gồm nhiều dạng như hồ sơ người dùng, chuỗi chỉ số thời tiết, thông tin vị trí và kết quả mô phỏng. Mô hình tài liệu của MongoDB cho phép biểu diễn các dạng dữ liệu này theo cấu trúc phù hợp với từng nghiệp vụ.
- Các chức năng dự báo và bản đồ thường truy vấn dữ liệu theo địa điểm và khoảng thời gian. Khả năng tạo chỉ mục trên những trường cần tra cứu giúp hệ thống tổ chức việc tìm kiếm dữ liệu hiệu quả hơn.
- Thông tin ranh giới và tọa độ cần được lưu cùng các dữ liệu liên quan để phục vụ thao tác chọn khu vực trên bản đồ. MongoDB hỗ trợ biểu diễn và truy vấn dữ liệu địa lý cho nhu cầu này.
- Trong quá trình phát triển, một số bản ghi dự báo hoặc mô phỏng có thể cần bổ sung chỉ số và tham số mới. Cấu trúc tài liệu linh hoạt giúp mở rộng dữ liệu mà vẫn giữ được các bản ghi đã có.
- Việc lưu kết quả cùng thông tin nguồn và lịch sử xử lý hỗ trợ kiểm tra, so sánh các lần dự báo hoặc mô phỏng. Các dịch vụ phía máy chủ vẫn thống nhất cấu trúc những trường quan trọng để bảo đảm dữ liệu có thể được tra cứu chính xác.

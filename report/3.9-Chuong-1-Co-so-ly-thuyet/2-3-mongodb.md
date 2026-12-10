### 2.3. MongoDB

#### 2.3.1. Giới thiệu

MongoDB là hệ quản trị cơ sở dữ liệu hướng tài liệu, lưu thông tin dưới dạng các trường và cấu trúc lồng nhau [9]. Trong đồ án, MongoDB lưu trữ tài khoản, dữ liệu khí tượng, địa giới hành chính, dự báo, kịch bản và lịch sử mô phỏng. Các dịch vụ phía máy chủ đảm nhiệm truy cập và kiểm soát cấu trúc dữ liệu theo từng nghiệp vụ.

#### 2.3.2. Đặc điểm của MongoDB

- **Mô hình tài liệu linh hoạt:** có thể biểu diễn nhiều chỉ số khí tượng, tham số và kết quả trong cấu trúc phù hợp với cách truy cập; cho phép bổ sung trường khi yêu cầu thay đổi.
- **Truy vấn và chỉ mục:** hỗ trợ lập chỉ mục trên các trường thường tra cứu như địa điểm, thời gian và loại dữ liệu, phục vụ tìm kiếm theo điều kiện.
- **Dữ liệu không gian và lịch sử:** hỗ trợ lưu, truy vấn thông tin địa lý; các trường nguồn, thời điểm thu thập và phiên chạy được lưu cùng dữ liệu liên quan để đối chiếu về sau.

#### 2.3.3. Lý do lựa chọn MongoDB

Dữ liệu của hệ thống có nhiều dạng, từ hồ sơ người dùng đến chuỗi chỉ số thời tiết và kết quả mô phỏng. Mô hình tài liệu phù hợp với sự khác nhau về cấu trúc giữa các nhóm này, trong khi khả năng truy vấn địa lý và tạo chỉ mục hỗ trợ tra cứu theo khu vực, khoảng thời gian. Khi mở rộng bộ chỉ số hoặc tham số mô phỏng, hệ thống có thể bổ sung trường dữ liệu; các dịch vụ vẫn cần thống nhất những trường quan trọng để bảo đảm khả năng kiểm tra và tìm kiếm.

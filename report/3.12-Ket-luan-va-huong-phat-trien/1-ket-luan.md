## 1. Kết luận

### 1.1. Kết quả đạt được

Đồ án đã xây dựng một ứng dụng web về thời tiết Việt Nam theo kiến trúc nhiều dịch vụ, kết hợp giao diện bản đồ, dữ liệu khí tượng, máy chủ nghiệp vụ và phân hệ suy luận AI. Các kết quả cụ thể được đối chiếu với Chương 3 như sau:

- **Tài khoản và phân quyền:** hoàn thành đăng ký, đăng nhập bằng nhiều phương thức, làm mới phiên và điều hướng theo vai trò (mục 3.2–3.3); quản trị viên có thể quản lý tài khoản và xem nhật ký thao tác (mục 3.11).
- **Quan sát thời tiết:** giao diện bản đồ hỗ trợ các lớp dữ liệu, cấp hành chính, lớp phủ và thanh thời gian (mục 3.4); trang dự báo cung cấp dự báo theo giờ, theo ngày và đối chiếu với ngày trước tại vị trí được chọn (mục 3.5).
- **Cảnh báo cá nhân:** hệ thống hiển thị cảnh báo theo loại và mức độ, cho phép lưu địa điểm yêu thích và thiết lập khung giờ đi làm (mục 3.6).
- **Mô phỏng và đánh giá:** nhà nghiên cứu có thể tạo kịch bản theo vùng và tham số, gửi phiên chạy đến máy chủ suy luận, theo dõi tiến độ, xem kết quả và đối chiếu sai số với dữ liệu quan trắc có sẵn (mục 3.7–3.8).
- **Dữ liệu và quản trị mô hình:** hệ thống hỗ trợ tra cứu, xuất dữ liệu khí tượng, theo dõi nguồn dữ liệu, quản lý phiên bản mô hình và trạng thái nạp mô hình trên máy chủ suy luận (mục 3.9–3.10).

Các kết quả trên đáp ứng phạm vi ứng dụng web đã xác định ở Phần mở đầu. Mô phỏng của đồ án là khả năng tạo và kiểm tra kịch bản trên dữ liệu, mô hình đã triển khai; kết quả không được hiểu là cảnh báo khí tượng chính thức hay dự báo có độ tin cậy đã được kiểm định độc lập trên mọi khu vực.

### 1.2. Những điểm hạn chế

- **Phụ thuộc nguồn dữ liệu ngoài:** dự báo và một số lớp phủ dựa vào dịch vụ khí tượng công khai. Khi nguồn không phản hồi, hệ thống chỉ có thể dùng bản lưu gần nhất hoặc thông báo thiếu dữ liệu; đối chiếu hôm trước có thể thiếu giờ quan trắc (mục 3.4–3.5).
- **Độ chi tiết không gian và hiệu năng hiển thị:** bản đồ nhiệt được tính trên trình duyệt nên lần vẽ đầu có thể chậm trên thiết bị yếu. Một số cảnh báo và dự báo khung giờ đi làm được tính theo điểm đại diện cấp tỉnh, chưa phản ánh đầy đủ vi khí hậu cấp xã (mục 3.4 và 3.6).
- **Giới hạn đánh giá mô phỏng:** kịch bản cho tương lai chưa thể tính sai số ngay; độ đo hiện tổng hợp các giờ có quan trắc mà chưa tách theo tầm dự báo. Việc chạy mô phỏng còn phụ thuộc phiên bản mô hình đã được nạp thành công (mục 3.7–3.8).
- **Giới hạn của nghiệp vụ tài khoản:** chưa có xác thực thư điện tử sau đăng ký, luồng quên mật khẩu và cơ chế giới hạn số lần đăng ký hoặc đăng nhập sai theo địa chỉ mạng hay tài khoản (mục 3.2–3.3).
- **Giới hạn lưu trữ và kiểm toán:** tệp xuất chỉ được lưu tạm thời và hàng đợi xuất có số luồng giới hạn. Nhật ký thao tác mới ghi các trường được chọn, chưa hỗ trợ xuất để lưu trữ dài hạn (mục 3.9 và 3.11).
- **Giới hạn phạm vi sản phẩm:** bản đặc tả ban đầu có trợ lý hội thoại, thu nhận trực tiếp từ trạm IoT, WebSocket và mô phỏng ba chiều; các phần này chưa thuộc kết quả triển khai của đồ án. Hệ thống được đánh giá ở môi trường phát triển cục bộ, chưa có kiểm chứng tải và vận hành chính thức.

Những hạn chế này định hướng các hạng mục tiếp theo; chúng không làm thay đổi phạm vi nghiệm thu đã xác định cho phiên bản hiện tại.

# Module 2: Giao diện dự báo thời tiết theo vị trí cụ thể

## 1. Xác định vị trí dự báo

**Tên chức năng:** Xác định vị trí dự báo.

**Chức năng:** Cho phép người dùng chọn vị trí cần xem dự báo bằng cách cấp quyền định vị hoặc nhập thủ công địa điểm mong muốn.

**Cơ chế hoạt động:** Hệ thống nhận tọa độ từ thiết bị hoặc tên địa điểm do người dùng nhập, sau đó chuẩn hóa thành đơn vị hành chính, tọa độ và vùng khí tượng tương ứng. Nếu vị trí nằm giữa nhiều vùng dữ liệu, hệ thống chọn điểm dự báo phù hợp nhất hoặc nội suy từ các trạm khí tượng lân cận.

**Vai trò trong module:** Đây là bước đầu vào bắt buộc để mọi dữ liệu dự báo có ngữ cảnh địa lý rõ ràng và có ý nghĩa với người dùng.

## 2. Tra cứu dự báo theo địa điểm

**Tên chức năng:** Tra cứu dự báo theo địa điểm.

**Chức năng:** Cho phép người dùng tìm kiếm tỉnh, xã, phường hoặc khu vực bất kỳ để xem thông tin dự báo thời tiết tại địa điểm đó.

**Cơ chế hoạt động:** Khi người dùng nhập từ khóa, hệ thống gợi ý các địa điểm phù hợp. Sau khi người dùng chọn địa điểm, frontend gọi API lấy dữ liệu thời tiết hiện tại, dữ liệu ngày trước đó và dữ liệu dự báo 7 hoặc 10 ngày tiếp theo của khu vực được chọn.

**Vai trò trong module:** Chức năng này giúp người dùng theo dõi thời tiết ở nhiều nơi khác nhau mà không phụ thuộc vào vị trí hiện tại.

## 3. Hiển thị dự báo theo giờ trong ngày

**Tên chức năng:** Hiển thị dự báo theo giờ trong ngày.

**Chức năng:** Cho phép người dùng xem diễn biến thời tiết theo từng khung giờ trong ngày tại vị trí đã chọn.

**Cơ chế hoạt động:** Hệ thống lấy dữ liệu dự báo dạng chuỗi thời gian trong ngày và hiển thị theo từng mốc giờ. Mỗi mốc có thể bao gồm nhiệt độ, độ ẩm, hướng gió, tốc độ gió, áp suất, lượng mưa, tình trạng mây, tia UV, tầm nhìn và tỷ lệ dự đoán nếu có.

**Vai trò trong module:** Chức năng này hỗ trợ người dùng lập kế hoạch theo từng thời điểm cụ thể trong ngày, nhất là các hoạt động ngoài trời hoặc di chuyển.

## 4. Hiển thị dự báo nhiều ngày

**Tên chức năng:** Hiển thị dự báo 7 hoặc 10 ngày tiếp theo.

**Chức năng:** Cho phép người dùng xem xu hướng thời tiết trong nhiều ngày tới tại vị trí đã chọn.

**Cơ chế hoạt động:** Hệ thống hiển thị danh sách các ngày dự báo, mỗi ngày có thông tin tổng hợp như trạng thái thời tiết, khoảng nhiệt độ, khả năng mưa và xu hướng gió. Khi người dùng chọn một ngày, hệ thống mở chi tiết dự báo 24 giờ của ngày đó.

**Vai trò trong module:** Chức năng này phục vụ nhu cầu lập kế hoạch ngắn hạn, giúp người dùng theo dõi xu hướng thời tiết trong tuần hoặc 10 ngày tới.

## 5. Đối chiếu dữ liệu ngày trước đó

**Tên chức năng:** Đối chiếu dữ liệu thời tiết ngày trước đó.

**Chức năng:** Cho phép người dùng xem lại các chỉ số thời tiết của ngày trước đó tại cùng vị trí.

**Cơ chế hoạt động:** Hệ thống truy xuất dữ liệu quan trắc thực tế từ trạm khí tượng hoặc dữ liệu đã xác thực, sau đó hiển thị cạnh dữ liệu hiện tại hoặc dữ liệu dự báo. Dữ liệu này cần được phân biệt rõ với dữ liệu dự báo.

**Vai trò trong module:** Chức năng này cung cấp mốc tham chiếu thực tế để người dùng đánh giá xu hướng tăng giảm của thời tiết.

## 6. Quản lý vị trí đã lưu

**Tên chức năng:** Quản lý vị trí dự báo đã lưu.

**Chức năng:** Cho phép người dùng lưu các địa điểm thường xuyên theo dõi và mở lại nhanh trong những lần sử dụng sau.

**Cơ chế hoạt động:** Hệ thống lưu thông tin vị trí gồm tên hiển thị, tọa độ hoặc mã đơn vị hành chính vào hồ sơ người dùng. Khi người dùng mở module, hệ thống hiển thị danh sách vị trí đã lưu và tải dữ liệu dự báo mới nhất khi một vị trí được chọn.

**Vai trò trong module:** Chức năng này cá nhân hóa trải nghiệm dự báo và giảm thao tác lặp lại cho người dùng.

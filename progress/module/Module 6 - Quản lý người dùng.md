# Module 6: Giao diện quản lý người dùng

## 1. Quản lý thông tin tài khoản

**Tên chức năng:** Cập nhật thông tin tài khoản người dùng.

**Chức năng:** Cho phép người dùng xem và cập nhật thông tin cá nhân như họ tên, email, số điện thoại, đơn vị công tác hoặc thông tin liên hệ.

**Cơ chế hoạt động:** Hệ thống hiển thị dữ liệu hồ sơ hiện tại, cho phép người dùng chỉnh sửa và kiểm tra định dạng dữ liệu trước khi lưu. Với thông tin quan trọng như email hoặc số điện thoại, hệ thống có thể yêu cầu xác nhận để bảo đảm tính chính xác.

**Vai trò trong module:** Chức năng này là nền tảng cho việc cá nhân hóa, phân quyền và truy vết hoạt động theo từng người dùng.

## 2. Đổi mật khẩu và bảo vệ đăng nhập

**Tên chức năng:** Cập nhật mật khẩu tài khoản.

**Chức năng:** Cho phép người dùng đổi mật khẩu đăng nhập để bảo vệ tài khoản.

**Cơ chế hoạt động:** Người dùng nhập mật khẩu hiện tại và mật khẩu mới. Hệ thống kiểm tra mật khẩu hiện tại, đánh giá độ mạnh của mật khẩu mới, xác nhận hai lần nhập và cập nhật thông tin nếu hợp lệ.

**Vai trò trong module:** Chức năng này bảo vệ quyền truy cập vào hệ thống, đặc biệt với tài khoản có quyền chạy mô phỏng, quản lý dữ liệu hoặc quản lý AI.

## 3. Quản lý vai trò và quyền truy cập

**Tên chức năng:** Quản lý vai trò người dùng.

**Chức năng:** Cho phép hệ thống phân chia người dùng theo các vai trò như người dùng phổ thông, nhà nghiên cứu khí tượng và quản trị viên.

**Cơ chế hoạt động:** Mỗi vai trò được gắn với nhóm quyền tương ứng. Khi người dùng truy cập một chức năng, hệ thống kiểm tra quyền trước khi cho phép xem dữ liệu, chạy mô phỏng, xuất dữ liệu hoặc quản lý model AI.

**Vai trò trong module:** Chức năng này bảo đảm người dùng chỉ thao tác trong đúng phạm vi nghiệp vụ và quyền hạn được cấp.

## 4. Thiết lập tùy chọn cá nhân

**Tên chức năng:** Thiết lập tùy chọn sử dụng hệ thống.

**Chức năng:** Cho phép người dùng cấu hình các tùy chọn cá nhân như vị trí mặc định, đơn vị đo, ngôn ngữ hiển thị, kiểu thông báo và vị trí thường theo dõi.

**Cơ chế hoạt động:** Hệ thống lưu các tùy chọn vào hồ sơ người dùng và tự động áp dụng khi người dùng mở các module liên quan như trang chủ, dự báo theo vị trí hoặc chatbot.

**Vai trò trong module:** Chức năng này giúp trải nghiệm sử dụng phù hợp hơn với từng người và giảm thao tác lặp lại.

## 5. Quản lý thông báo người dùng

**Tên chức năng:** Cấu hình và nhận thông báo thời tiết.

**Chức năng:** Cho phép người dùng bật, tắt hoặc tùy chỉnh các loại thông báo liên quan đến thời tiết, mô phỏng, dữ liệu và AI.

**Cơ chế hoạt động:** Người dùng chọn loại thông báo muốn nhận. Hệ thống lưu cấu hình và gửi thông báo khi có sự kiện phù hợp, ví dụ thời tiết tại vị trí đã lưu thay đổi mạnh, mô phỏng hoàn tất hoặc sai số dự báo vượt ngưỡng.

**Vai trò trong module:** Chức năng này giúp thông tin quan trọng từ các module khác đến đúng người dùng, đúng phạm vi và đúng thời điểm.

## 6. Theo dõi lịch sử hoạt động

**Tên chức năng:** Theo dõi lịch sử thao tác tài khoản.

**Chức năng:** Cho phép ghi nhận và xem lại các thao tác quan trọng của người dùng trong hệ thống.

**Cơ chế hoạt động:** Hệ thống lưu các sự kiện như đăng nhập, đổi mật khẩu, cập nhật thông tin, lưu vị trí, chạy mô phỏng hoặc xuất dữ liệu. Mỗi bản ghi có thời gian, loại thao tác, người thực hiện và thông tin liên quan.

**Vai trò trong module:** Chức năng này hỗ trợ bảo mật, kiểm tra sự cố và truy vết trách nhiệm khi người dùng thao tác với dữ liệu hoặc mô hình AI.

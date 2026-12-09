### 4.2.1. Tài khoản và cá nhân hóa

Nhóm tài khoản hỗ trợ đăng ký, đăng nhập, cập nhật hồ sơ, thay đổi mật khẩu và tùy chọn hiển thị. Người dùng đăng ký bằng họ tên, email, mật khẩu, xác nhận mật khẩu và đồng ý điều khoản. Tài khoản mới nhận vai trò người dùng thông thường; quyền nghiên cứu hoặc quản trị được cấp qua chức năng quản lý riêng. Khi đăng ký thành công, hệ thống trả thông tin người dùng cùng cặp token để giao diện chuyển sang trạng thái đã đăng nhập.

Web và app đều hỗ trợ đăng nhập bằng email hoặc số điện thoại cùng mật khẩu. Web có luồng chuyển hướng sang nhà cung cấp liên kết rồi trở về ứng dụng; app lấy Google ID token và gửi về backend để đổi lấy phiên của WeatherTwin AI. Các lỗi nhập liệu được hiển thị tại biểu mẫu; lỗi kết nối được thông báo riêng để người dùng có hướng xử lý. Hình 35 minh họa biểu mẫu đăng ký tài khoản trên web.

> **Mô tả ảnh cần bổ sung — Hình 35:** Chụp riêng biểu mẫu đăng ký trên web, thể hiện các trường nhập và một phản hồi kiểm tra dữ liệu trong cùng màn hình. Dùng tài khoản thử nghiệm, giữ nhãn trường đủ rõ và che thông tin cá nhân.

*Hình 35: Giao diện đăng ký tài khoản trên web*

Hình 36 minh họa giao diện đăng nhập trên app.

> **Mô tả ảnh cần bổ sung — Hình 36:** Chụp riêng màn hình đăng nhập trên app, có nút Google và lựa chọn ghi nhớ. Dùng dữ liệu thử nghiệm, không hiển thị mật khẩu hoặc thông tin cá nhân.

*Hình 36: Giao diện đăng nhập trên app*

Thông tin đăng ký được kiểm tra tại giao diện và kiểm tra lại ở máy chủ. Email được chuẩn hóa trước khi đối chiếu; ràng buộc duy nhất trong cơ sở dữ liệu ngăn tạo trùng khi có yêu cầu đồng thời. Mật khẩu được băm trước khi lưu, tách khỏi hồ sơ. Nếu tạo hồ sơ thành công nhưng lưu thông tin mật khẩu thất bại, dịch vụ thực hiện xóa bù hồ sơ vừa tạo. Đây là xử lý bù trừ cho một bước ghi dữ liệu, chưa phải giao dịch nguyên tử bao phủ toàn bộ quá trình đăng ký.

Phần hồ sơ cho phép sửa họ tên, số điện thoại và đơn vị công tác; email và vai trò không được đổi qua biểu mẫu thông thường. Với đổi mật khẩu, hệ thống kiểm tra mật khẩu hiện tại, từ chối dùng lại mật khẩu cũ và chỉ cập nhật nếu thông tin đã kiểm tra chưa bị yêu cầu khác thay đổi. Tài khoản liên kết chưa có mật khẩu có thể đặt mật khẩu lần đầu. Sau thao tác thành công, refresh token cũ được thu hồi và phiên hiện tại nhận cặp token mới.

Hình 37 thể hiện màn hình hồ sơ cá nhân trên app.

> **Mô tả ảnh cần bổ sung — Hình 37:** Chụp riêng màn hình hồ sơ trên app, thể hiện các trường được phép chỉnh sửa. Dùng tài khoản thử nghiệm và tránh để bàn phím che nội dung.

*Hình 37: Giao diện hồ sơ cá nhân trên app*

Hình 38 minh họa giao diện tùy chọn đơn vị và ngôn ngữ trên app.

> **Mô tả ảnh cần bổ sung — Hình 38:** Chụp riêng màn hình tùy chọn trên app, thể hiện đơn vị nhiệt độ, tốc độ gió và ngôn ngữ. Giữ các lựa chọn và nhãn đủ rõ.

*Hình 38: Giao diện tùy chọn đơn vị và ngôn ngữ trên app*

Hồ sơ được lưu tại backend để hai nền tảng có thể đọc lại cùng thông tin. Web tải và cập nhật tùy chọn theo tài khoản; app lưu đơn vị cùng ngôn ngữ cục bộ theo định danh người dùng, đồng thời nạp lại bộ lựa chọn khi đổi tài khoản. Nhật ký cá nhân cho phép xem hoạt động của chính người đang đăng nhập, với bộ lọc theo điều kiện được hỗ trợ.

## 3.3. Phát triển module đăng ký tài khoản

### 3.3.1. Chức năng đã phát triển

Module hiện thực chức năng đăng ký tại mục 2.1, cho phép khách tạo tài khoản để sử dụng hồ sơ, thông báo và các nghiệp vụ cần xác thực. Cả web và app đều có biểu mẫu họ tên, email, mật khẩu, xác nhận mật khẩu và lựa chọn đồng ý điều khoản. Backend còn nhận số điện thoại và đơn vị công tác ở dạng tùy chọn; biểu mẫu chính của app không yêu cầu hai trường này.

Tài khoản được tạo với vai trò mặc định của người dùng thông thường. Giao diện không cho người đăng ký tự chọn quyền nghiên cứu hoặc quản trị. Khi đăng ký thành công, backend trả luôn cặp access token, refresh token và thông tin người dùng, nên ứng dụng có thể chuyển sang trạng thái đã đăng nhập mà không yêu cầu nhập lại mật khẩu.

### 3.3.2. Công nghệ và luồng triển khai

Trên cả web và app, thông tin đăng ký được gửi đến dịch vụ xác thực dùng chung. Máy chủ kiểm tra dữ liệu, tạo hồ sơ tài khoản, lưu thông tin mật khẩu và trả phiên đăng nhập. Cách xử lý tập trung giúp hai nền tảng áp dụng cùng quy tắc đối với email trùng, độ mạnh mật khẩu và vai trò ban đầu.

Giao diện kiểm tra trường bắt buộc, định dạng email, mật khẩu có chữ và số, xác nhận mật khẩu và đồng ý điều khoản. Máy chủ kiểm tra lại dữ liệu, giới hạn họ tên và email tối đa 150 ký tự, mật khẩu từ 8 đến 64 ký tự. Mật khẩu được băm trước khi lưu, tách khỏi thông tin hồ sơ để phục vụ xác thực.

Email được loại bỏ khoảng trắng thừa và chuyển về chữ thường; số điện thoại nếu có được đưa về định dạng thống nhất. Khi định danh đã tồn tại, hệ thống trả thông báo để người dùng sửa hoặc chuyển sang đăng nhập. Việc kiểm tra này được kết hợp với ràng buộc duy nhất khi lưu để xử lý cả yêu cầu đăng ký đồng thời.

### 3.3.3. Giao diện và thao tác trên hai nền tảng

Người dùng điền biểu mẫu, xem lỗi tại từng ô rồi gửi yêu cầu. Trong lúc xử lý, giao diện thể hiện trạng thái tải; khi thông tin không hợp lệ, nội dung đã nhập được giữ để sửa. Trên app, lỗi kết nối và hết thời gian chờ được phân biệt với lỗi dữ liệu để người dùng biết cần kiểm tra mạng hay điều chỉnh biểu mẫu.

Hình 35 minh họa biểu mẫu web và lỗi trùng email.

> [CẦN CHỤP HÌNH 35: Web, trang đăng ký; ghép (a) biểu mẫu hợp lệ với dữ liệu minh họa và (b) thông báo email đã được sử dụng. Không để lộ mật khẩu hoặc email cá nhân.]

*Hình 35: Giao diện đăng ký tài khoản và phản hồi trùng email trên web*

Hình 36 minh họa cách app đặt lỗi cạnh trường nhập.

> [CẦN CHỤP HÌNH 36: App, màn hình đăng ký; ghép (a) biểu mẫu và (b) lỗi xác nhận mật khẩu không khớp hoặc chưa đồng ý điều khoản. Chụp từ ứng dụng chạy thật.]

*Hình 36: Giao diện đăng ký tài khoản và kiểm tra biểu mẫu trên app*

### 3.3.4. Xử lý trùng định danh và bù trừ dữ liệu

Hai yêu cầu đăng ký cùng lúc có thể đều đi qua bước kiểm tra email chưa tồn tại. Hệ thống sử dụng ràng buộc duy nhất tại cơ sở dữ liệu để chỉ cho phép một tài khoản được tạo; yêu cầu còn lại nhận phản hồi định danh đã được sử dụng. Nhờ đó, kết quả lưu không phụ thuộc riêng vào thời điểm kiểm tra trên giao diện.

Một tình huống khác là hồ sơ đã tạo nhưng bước lưu mật khẩu thất bại. Hệ thống thực hiện bù trừ bằng cách xóa hồ sơ vừa tạo để tránh để lại tài khoản không có thông tin xác thực. Cơ chế này nằm trong hàm register của dịch vụ xác thực và được thể hiện ở Đoạn code 1.

**Đoạn code 1: Bù trừ hồ sơ khi không ghi được thông tin mật khẩu**

~~~java
try {
    credentialRepository.insert(UserCredential.builder()
            .userId(user.getId())
            .passwordHash(passwordHash)
            .updatedAt(now)
            .build());
} catch (RuntimeException e) {
    // Bù trừ thủ công thay cho rollback: không để lại user không có mật khẩu.
    userRepository.deleteById(user.getId());
    throw e;
}
~~~

Cách xử lý này áp dụng chung cho đăng ký từ web và app, giúp dọn hồ sơ vừa tạo nếu bước lưu mật khẩu thất bại. Đây là bù trừ cho một đoạn quy trình cụ thể, không phải giao dịch nguyên tử cho toàn bộ đăng ký, cấp token và ghi nhật ký. Nếu thao tác bù trừ cũng gặp lỗi hạ tầng, việc khôi phục vẫn cần cơ chế vận hành bổ sung.

### 3.3.5. Kết quả triển khai và giới hạn

Chức năng đăng ký đã được phát triển trên cả web và app, từ nhập thông tin, kiểm tra, phản hồi lỗi đến lưu phiên sau khi tạo tài khoản. Khi thành công, người dùng có thể tiếp tục sử dụng các chức năng cần đăng nhập; khi có lỗi, biểu mẫu chỉ ra nội dung cần sửa. Các trường hợp cần xác nhận qua kiểm thử được tổng hợp tại mục 3.16.

Lựa chọn đồng ý điều khoản hiện được kiểm tra trên giao diện, chưa lưu thành lịch sử xác nhận riêng. Luồng đăng ký bằng email và mật khẩu cũng chưa xác minh quyền sở hữu email trước khi cấp phiên. Đây là những phần còn cần bổ sung để hoàn thiện quy trình đăng ký.

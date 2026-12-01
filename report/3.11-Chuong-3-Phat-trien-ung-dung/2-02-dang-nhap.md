## 3.4. Phát triển module đăng nhập và quản lý phiên

### 3.4.1. Chức năng đã phát triển

Module bao phủ mục 2.2, gồm đăng nhập bằng email hoặc số điện thoại và mật khẩu, ghi nhớ phiên, đăng xuất và làm mới token. Web còn có luồng đăng nhập liên kết qua trang nhà cung cấp và trang callback; app có luồng Google native gửi ID token về backend. Cấu hình nhà cung cấp quyết định phương thức nào thực sự khả dụng khi vận hành.

Access token dùng để gọi API, còn refresh token dùng để cấp phiên mới khi access token không còn hợp lệ. Quyền truy cập không được quyết định chỉ bởi trang đang hiển thị: backend tiếp tục kiểm tra vai trò, chủ sở hữu và trạng thái tài khoản tùy nghiệp vụ.

### 3.4.2. Luồng xác thực dùng chung và khác biệt nền tảng

Khi người dùng gửi thông tin đăng nhập, hệ thống chuẩn hóa email hoặc số điện thoại, tìm tài khoản và đối chiếu mật khẩu đã băm. Thông báo tài khoản bị khóa chỉ được trả sau khi mật khẩu đúng, hạn chế việc dò trạng thái tài khoản. Đăng nhập hợp lệ sẽ cập nhật thời điểm truy cập gần nhất, cấp phiên và ghi nhận hoạt động; trường hợp thất bại cũng được ghi nhận để tra cứu.

Với đăng nhập liên kết trên web, người dùng được chuyển sang nhà cung cấp để xác thực rồi quay về ứng dụng. Trên app, người dùng chọn tài khoản Google và ứng dụng gửi ID token đến backend để kiểm tra, liên kết tài khoản và cấp phiên WeatherTwin AI. Cách tích hợp khác nhau giữa hai nền tảng nhưng đều kết thúc bằng phiên của hệ thống.

Trên app, bật ghi nhớ đăng nhập sẽ lưu phiên trên thiết bị; nếu tắt, phiên chỉ được giữ trong bộ nhớ khi ứng dụng đang hoạt động. Khi đổi tài khoản hoặc nhận token mới, ứng dụng cập nhật lại thông tin vai trò và bộ tùy chọn tương ứng. Phần lưu phiên hiện sử dụng bộ lưu trữ tùy chọn cục bộ, chưa có kho bí mật được mã hóa riêng.

### 3.4.3. Giao diện đăng nhập và xử lý lỗi

Trên web, người dùng nhập email hoặc số điện thoại, mật khẩu, chọn ghi nhớ hoặc chuyển sang đăng nhập liên kết. App có thao tác tương tự cho mật khẩu và nút Google. Lỗi dữ liệu, tài khoản hoặc kết nối được hiển thị tại biểu mẫu; nếu người dùng hủy chọn tài khoản Google, ứng dụng dừng luồng đăng nhập và giữ màn hình hiện tại.

Hình 37 dành cho giao diện web và phản hồi đăng nhập không thành công.

> [CẦN CHỤP HÌNH 37: Web, biểu mẫu đăng nhập và một lỗi sai thông tin xác thực; có thể ghép hai trạng thái cùng luồng. Dùng tài khoản thử nghiệm.]

*Hình 37: Giao diện đăng nhập và phản hồi lỗi xác thực trên web*

Hình 38 thể hiện lựa chọn đăng nhập trên app.

> [CẦN CHỤP HÌNH 38: App, màn hình đăng nhập có nút Google và lựa chọn ghi nhớ. Nếu có minh chứng Google thành công, chụp màn hình app sau callback; che thông tin định danh.]

*Hình 38: Giao diện đăng nhập bằng mật khẩu và Google trên app*

### 3.4.4. Xoay vòng refresh token và phối hợp yêu cầu đồng thời

Hệ thống sinh refresh token ngẫu nhiên và chỉ lưu giá trị băm SHA-256 cùng thời hạn trong cơ sở dữ liệu. Khi làm mới, token được tiêu thụ bằng cập nhật nguyên tử trên một bản ghi trước khi cấp cặp token mới. Nhờ đó, trạng thái sử dụng token được quyết định tại máy chủ, kể cả khi nhiều yêu cầu đến gần nhau.

Hàm refresh trong dịch vụ quản lý phiên xử lý tình huống nhiều tab hoặc yêu cầu cùng gửi một refresh token. Token vừa được xoay có thể được chấp nhận trong khoảng dung sai ngắn sau khi kiểm tra tài khoản còn hoạt động. Nếu phát hiện token đã thu hồi bị dùng lại ngoài điều kiện cho phép, hệ thống thu hồi các phiên làm mới của người dùng và yêu cầu xác thực lại.

Web phối hợp các yêu cầu trong cùng trang để dùng chung một lần làm mới phiên. App kiểm tra xem token mới đã được cấp bởi yêu cầu trước đó hay chưa; nếu có thì dùng lại, nếu chưa mới yêu cầu cấp lại. Cách này giảm yêu cầu trùng và giúp những thao tác đang chờ có thể tiếp tục sau khi phiên được khôi phục.

Theo quy ước dự án, token hết hạn trả 403, còn các lỗi khác dùng 401 kèm code. Web không tự làm mới khi code thể hiện thiếu quyền hoặc tài khoản bị khóa. App có thêm một lần thử làm mới khi gặp lỗi thiếu quyền để cập nhật vai trò; cờ roleRefreshed giới hạn nhánh xử lý đó. Vì vậy hai nền tảng dùng chung hợp đồng lỗi nhưng chưa có hành vi thử lại hoàn toàn giống nhau.

### 3.4.5. Kết quả triển khai và giới hạn

Chức năng đã hỗ trợ đăng nhập bằng mật khẩu, Google trên app và phục hồi phiên để giảm việc người dùng phải nhập lại thông tin. Cả hai nền tảng có phản hồi khi sai thông tin, thiếu quyền hoặc phiên không còn sử dụng được. Mức kiểm chứng của từng luồng được trình bày tại mục 3.16.

Thu hồi refresh token chặn việc cấp access token mới, nhưng không đồng nghĩa mọi access token đã cấp lập tức bị vô hiệu tại mọi dịch vụ. Hiệu lực thực tế còn phụ thuộc thời hạn JWT và việc dịch vụ có đối chiếu trạng thái tài khoản hay không. Ngoài ra, Google chỉ hoạt động khi client ID, audience, thông tin ký ứng dụng và cấu hình chuyển hướng phù hợp; có nút đăng nhập không đủ để kết luận tích hợp nhà cung cấp đã chạy đạt trên mọi thiết bị.

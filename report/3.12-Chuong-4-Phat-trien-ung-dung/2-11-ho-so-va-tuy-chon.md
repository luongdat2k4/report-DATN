## 4.13. Phát triển module hồ sơ và tùy chọn cá nhân

### 4.13.1. Chức năng đã phát triển trên từng nền tảng

Module bao phủ mục 2.11, gồm xem/sửa hồ sơ, đổi hoặc đặt mật khẩu lần đầu, xem nhật ký cá nhân và điều chỉnh cách hiển thị. Hồ sơ dùng chung backend nên thay đổi họ tên, số điện thoại hoặc đơn vị công tác có thể được đọc lại từ web và app. Email và vai trò không được đổi qua biểu mẫu sửa hồ sơ thông thường.

Web có tùy chọn vị trí mặc định, đơn vị, ngôn ngữ và chế độ giao diện với cơ chế đồng bộ theo tài khoản. App có tùy chọn nhiệt độ, tốc độ gió và ngôn ngữ; các giá trị này được lưu cục bộ theo định danh tài khoản. Mức đồng bộ của hai nền tảng khác nhau và là một giới hạn triển khai so với phạm vi thiết kế rộng hơn ở Chương 2.

### 4.13.2. Cập nhật hồ sơ và thay mật khẩu

Khi lưu hồ sơ, hệ thống kiểm tra họ tên, định dạng điện thoại và tính duy nhất của số mới. Nếu thay số điện thoại, trạng thái xác minh được đặt lại để không kế thừa kết quả của số cũ. Chỉ những trường được phép chỉnh sửa được cập nhật, giúp giữ nguyên các thông tin tài khoản và quyền không thuộc phạm vi biểu mẫu.

Chức năng mật khẩu xử lý hai trường hợp: đổi mật khẩu đã có và đặt mật khẩu lần đầu cho tài khoản đăng nhập liên kết. Với trường hợp đổi, người dùng phải nhập đúng mật khẩu hiện tại và không được dùng lại chính mật khẩu đó. Với tài khoản chưa có mật khẩu, biểu mẫu cho phép tạo mật khẩu theo yêu cầu hợp lệ mà không yêu cầu mật khẩu cũ.

Để tránh hai yêu cầu đổi mật khẩu ghi đè nhau, hệ thống chỉ lưu khi giá trị mật khẩu đang giữ vẫn khớp với giá trị đã kiểm tra. Nếu một yêu cầu khác đã thay đổi trước, thao tác trả lỗi xung đột. Sau khi thành công, hệ thống thu hồi refresh token cũ và cấp cặp token mới để phiên hiện tại có thể tiếp tục sử dụng.

### 4.13.3. Giao diện hồ sơ, mật khẩu và hoạt động

Web bố trí thông tin hồ sơ và các lựa chọn hiển thị trong trang tài khoản. App tách hồ sơ, mật khẩu, tùy chọn và lịch sử hoạt động thành các màn hình riêng, giúp người dùng tập trung vào từng thao tác và hạn chế biểu mẫu dài trên thiết bị nhỏ.

Hình 57 minh họa hồ sơ và tùy chọn trên web.

> [CẦN CHỤP HÌNH 57: Web; ghép (a) phần hồ sơ và (b) phần đơn vị/ngôn ngữ/giao diện. Dùng hồ sơ minh họa, giữ nhãn phân biệt trường chỉ đọc và trường có thể sửa.]

*Hình 57: Giao diện hồ sơ và tùy chọn cá nhân trên web*

Hình 58 minh họa cách tổ chức tương ứng của app.

> [CẦN CHỤP HÌNH 58: App; ghép (a) màn hình hồ sơ với (b) tùy chọn đơn vị và ngôn ngữ. Chụp dữ liệu thật của tài khoản thử nghiệm; che định danh cá nhân.]

*Hình 58: Giao diện hồ sơ và tùy chọn cá nhân trên app*

Trong lịch sử hoạt động, người dùng xem các thao tác của chính mình và lọc theo điều kiện được hỗ trợ. Dữ liệu được lấy theo tài khoản đang đăng nhập; màn hình này không cung cấp quyền đọc nhật ký của người khác.

### 4.13.4. Đồng bộ tùy chọn trên web và cô lập cục bộ trên app

Trên web, tùy chọn của tài khoản được tải khi đăng nhập hoặc mở lại ứng dụng và áp dụng lên giao diện. Khi người dùng đổi nhiều lựa chọn liên tiếp, hệ thống gộp các thay đổi trong khoảng ngắn rồi gửi cập nhật theo thứ tự. Cách xử lý này giảm yêu cầu lặp và giữ các lựa chọn vừa thay đổi không bị ghi đè bởi phản hồi trước đó.

Đối với vị trí mặc định cấp xã, web giữ lựa chọn trên trình duyệt do phần đồng bộ máy chủ hiện ở cấp tỉnh. Khi lưu tùy chọn lên máy chủ thất bại, giao diện vẫn giữ lựa chọn đang dùng và thông báo lỗi; thay đổi có thể được gửi lại ở lần điều chỉnh sau. Lựa chọn trên thiết bị khác được nhận khi tải lại tùy chọn, chưa cập nhật tức thời.

Trên app, đơn vị nhiệt độ, tốc độ gió và ngôn ngữ được lưu riêng cho từng tài khoản trên thiết bị. Khi người dùng đổi tài khoản, ứng dụng nạp bộ lựa chọn tương ứng để tránh sử dụng nhầm cài đặt của người trước. Các giá trị được kiểm tra trước khi lưu và áp dụng cho các màn hình liên quan.

Đơn vị và ngôn ngữ của app hiện chưa đồng bộ lên máy chủ, nên thay đổi ở app chưa tự xuất hiện trên web. Riêng cài đặt thông báo và giờ đi lại được lưu qua backend dùng chung và có thể được đọc lại từ nền tảng khác.

### 4.13.5. Kết quả triển khai và giới hạn

Module đã hỗ trợ xem/sửa hồ sơ, đổi hoặc đặt mật khẩu và xem lịch sử cá nhân trên cả web và app. Người dùng có thể điều chỉnh đơn vị và ngôn ngữ để thay đổi cách hiển thị. Hồ sơ và mật khẩu dùng chung quy tắc xử lý tại máy chủ, còn tùy chọn hiển thị được lưu theo phạm vi của từng nền tảng.

Giới hạn chính là khác biệt phạm vi và nơi lưu tùy chọn: app chưa có bộ vị trí mặc định/chế độ giao diện tương đương web, còn lựa chọn đơn vị/ngôn ngữ đang tách cục bộ. Khả năng tiếp tục dùng access token cũ sau đổi mật khẩu còn tùy thời hạn và chính sách kiểm tra tại dịch vụ, như đã phân tích ở mục 4.4.

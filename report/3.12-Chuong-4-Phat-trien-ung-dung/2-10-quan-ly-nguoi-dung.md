## 4.12. Phát triển module quản trị người dùng và nhật ký thao tác

### 4.12.1. Chức năng và đối tượng sử dụng

Module hiện thực mục 2.10, cung cấp cho quản trị viên chức năng tìm kiếm, lọc, xem chi tiết, tạo tài khoản, gán vai trò, khóa/mở khóa và tra cứu nhật ký. Phần giao diện quản trị nằm trên web; app hiện chưa có màn hình quản lý tài khoản người khác hoặc nhật ký toàn hệ thống.

Nhật ký cá nhân trên app và web được trình bày tại mục 4.13. Điểm khác biệt là quyền tra cứu: người dùng thông thường chỉ đọc hoạt động của chính mình, trong khi ADMIN có bộ lọc người thực hiện và kết quả trên phạm vi hệ thống.

### 4.12.2. Công nghệ và luồng triển khai

Trang quản trị trên web tập trung các nhóm người dùng, vai trò, nhật ký và thông báo hệ thống. Người quản trị có thể tìm tài khoản, mở thông tin chi tiết rồi chọn tạo mới, đổi quyền hoặc khóa/mở khóa. Những thao tác cần nhập thông tin được thực hiện trong hộp thoại để giữ ngữ cảnh danh sách đang xem.

Mỗi yêu cầu quản trị được kiểm tra với quyền hiện hành trong cơ sở dữ liệu, thay vì chỉ dựa vào vai trò có sẵn trong token. Khi tài khoản đã bị gỡ quyền hoặc khóa, các thao tác quản trị bị từ chối dù phiên cũ chưa hết hạn. Cách xử lý này giúp việc thay đổi quyền có hiệu lực đối với nhóm chức năng quản trị.

Bộ lọc danh sách có từ khóa, vai trò, trạng thái và phân trang; các thao tác ghi trả đối tượng mới để giao diện cập nhật. Đổi vai trò và khóa tài khoản là thao tác riêng, giúp nhật ký mô tả đúng hành động thay vì gộp tất cả thành một lần sửa hồ sơ.

### 4.12.3. Giao diện quản trị trên web

Người quản trị xem thống kê tài khoản, thu hẹp danh sách rồi chọn thao tác của từng dòng. Hộp thoại khóa/mở khóa cho phép cung cấp lý do; luồng đổi vai trò thể hiện bộ quyền sẽ áp dụng. Hình 55 minh họa ngữ cảnh và thao tác này.

> [CẦN CHỤP HÌNH 55: Web, danh sách người dùng và hộp thoại đổi vai trò hoặc khóa tài khoản thử nghiệm. Che email/số điện thoại cá nhân; không thực hiện khóa tài khoản thật chỉ để có ảnh.]

*Hình 55: Giao diện quản lý tài khoản và phân quyền người dùng trên web*

Thẻ nhật ký có bộ lọc thời gian, hành động, kết quả và người thực hiện. Mỗi bản ghi có thể mở để đọc thông tin trước/sau. Hình 56 thể hiện cách đối chiếu một thay đổi.

> [CẦN CHỤP HÌNH 56: Web, nhật ký của tài khoản thử nghiệm; mở chi tiết một thay đổi vai trò/hồ sơ để thấy dữ liệu trước và sau. Che địa chỉ IP hoặc thông tin định danh riêng.]

*Hình 56: Giao diện tra cứu nhật ký thao tác và thông tin trước sau trên web*

### 4.12.4. Bảo vệ tài khoản quản trị và xử lý thay đổi đồng thời

Để duy trì khả năng quản lý hệ thống, chức năng đổi quyền chặn quản trị viên tự bỏ quyền quản trị của mình; chức năng khóa cũng chặn tự khóa tài khoản. Hệ thống đồng thời kiểm tra để không loại bỏ quản trị viên đang hoạt động cuối cùng.

Việc chỉ đếm trước khi cập nhật chưa giải quyết tình huống hai người quản trị thay đổi đồng thời. Vì vậy sau khi ghi, dịch vụ kiểm tra lại số ADMIN hoạt động; nếu kết quả bằng 0 thì bù lại thao tác vừa thực hiện và trả lỗi xung đột. Khi khóa thành công, tokenService.revokeAll thu hồi các refresh token của tài khoản đích.

Cơ chế bù trừ hỗ trợ giữ lại khả năng quản trị khi các thao tác thay đổi quyền diễn ra gần nhau. Tuy nhiên, tính nhất quán còn phụ thuộc việc cập nhật và bù trừ thành công. Những tình huống lỗi giữa các bước hoặc nhiều yêu cầu đồng thời cần được kiểm tra thêm.

### 4.12.5. Ghi nhật ký và giới hạn truy vết

Khi phát sinh thao tác, hệ thống ghi hành động, kết quả, người thực hiện, đối tượng và những thông tin thay đổi trước/sau. Dữ liệu ngữ cảnh như thời gian và nguồn truy cập giúp tra cứu khi cần. Nếu bước ghi nhật ký gặp lỗi, nghiệp vụ chính vẫn được tiếp tục; vì vậy khả năng lưu đầy đủ nhật ký còn phụ thuộc trạng thái lưu trữ.

Quyền xem nhật ký được phân biệt theo đối tượng sử dụng. Người dùng thông thường chỉ đọc hoạt động của chính mình, còn quản trị viên có thể lọc theo người thực hiện, hành động, kết quả và thời gian. Thông tin trước/sau chỉ phản ánh những trường đã được ghi nhận, chưa đủ để phục hồi toàn bộ trạng thái hệ thống.

### 4.12.6. Kết quả triển khai và giới hạn

Chức năng đã hỗ trợ quản lý tài khoản trên web với tìm kiếm, phân quyền, khóa/mở khóa và truy vết thay đổi. Các quy tắc ngăn tự khóa, tự bỏ quyền và làm mất quản trị viên cuối cùng được xử lý ở máy chủ. Khi khóa tài khoản, hệ thống thu hồi khả năng làm mới phiên của tài khoản đó.

App chưa có phần quản trị tài khoản người khác tương đương web. Nhật ký hiện hỗ trợ tra cứu trên giao diện, chưa có chức năng xuất riêng; nội dung ghi nhận còn phụ thuộc các trường được chọn và khả năng lưu tại thời điểm thao tác.

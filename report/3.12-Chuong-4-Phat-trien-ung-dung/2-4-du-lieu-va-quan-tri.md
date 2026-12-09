### 4.2.4. Tra cứu dữ liệu và quản trị

Nhóm Dữ liệu & AI cung cấp các thẻ dữ liệu đầu vào, dữ liệu lịch sử, nguồn, phiên bản mô hình và tác vụ xuất. Nhà nghiên cứu và quản trị được tra cứu dữ liệu theo quyền; các thao tác sửa tài nguyên được giới hạn ở backend. Dữ liệu đầu vào thể hiện nguồn, thời điểm tiếp nhận và trạng thái xử lý, giúp theo dõi những lượt thu thập cần kiểm tra. Dữ liệu lịch sử cho phép chọn vùng, khoảng thời gian và loại tổng hợp để xem bảng hoặc biểu đồ.

Máy chủ kiểm tra bộ lọc, giới hạn khoảng truy vấn và trả dữ liệu theo trang. App tải chuỗi biểu đồ theo từng trang, giới hạn mặc định 800 điểm để phù hợp khả năng hiển thị. Việc xuất tệp sử dụng bộ lọc gửi lên máy chủ, độc lập với số điểm đang có trên biểu đồ. Hình 47 minh họa bộ lọc và kết quả tra cứu dữ liệu trên web.

> **Mô tả ảnh cần bổ sung — Hình 47:** Chụp riêng thẻ dữ liệu lịch sử trên web với bộ lọc vùng, khoảng ngày và bảng hoặc biểu đồ. Chọn dữ liệu có nguồn, đơn vị và thời gian rõ ràng.

*Hình 47: Giao diện tra cứu dữ liệu khí tượng trên web*

Hình 48 minh họa giao diện theo dõi tác vụ xuất Excel trên app.

> **Mô tả ảnh cần bổ sung — Hình 48:** Chụp riêng danh sách tác vụ xuất trên app, có một tác vụ thực tế đã hoàn thành và thao tác tải hoặc chia sẻ. Không hiển thị đường dẫn nội bộ hoặc đích chia sẻ cá nhân.

*Hình 48: Giao diện theo dõi tác vụ xuất Excel trên app*

Xuất Excel được tổ chức thành công việc nền với trạng thái chờ, đang xử lý, hoàn thành hoặc lỗi. Dịch vụ dùng Apache POI ghi dữ liệu theo dòng để hạn chế lượng bộ nhớ cần giữ khi tạo tệp lớn. Khi hoàn thành, tác vụ lưu số dòng, kích thước và thời hạn tải; trường hợp vượt giới hạn dòng có thông tin cho biết kết quả đã bị cắt. Điểm tải xuống kiểm tra người yêu cầu, trạng thái công việc và sự tồn tại của tệp. App lưu bản tải vào vùng tạm của thiết bị để mở hoặc chia sẻ qua hệ điều hành.

Nguồn dữ liệu và phiên bản mô hình được quản lý qua danh sách cùng biểu mẫu theo quyền. Nguồn có mã, loại kết nối, phạm vi và trạng thái; thao tác đồng bộ ngay được chuyển đến dịch vụ đã tích hợp bộ thu thập tương ứng. Nguồn đang được sử dụng bị chặn xóa để bảo toàn liên hệ với dữ liệu đã nhận. Khai báo một địa chỉ nguồn mới chưa tự tạo ra quy trình thu thập nếu dịch vụ chưa có xử lý tương ứng.

Mô hình được quản lý theo phiên bản và trạng thái vòng đời. Người quản trị đăng ký gói triển khai, xem thông tin huấn luyện/đánh giá và yêu cầu đưa phiên bản vào phục vụ. Giao diện phân biệt trạng thái quản lý với khả năng nạp thực tế trên AI engine; phiên bản đã được chọn triển khai vẫn có thể chưa sẵn sàng suy luận. Hình 49 minh họa danh sách và trạng thái nguồn dữ liệu trên web.

> **Mô tả ảnh cần bổ sung — Hình 49:** Chụp riêng danh sách nguồn dữ liệu trên web, thể hiện trạng thái và thao tác đồng bộ theo quyền. Che thông tin kết nối nhạy cảm.

*Hình 49: Giao diện quản lý nguồn dữ liệu trên web*

Hình 50 minh họa giao diện quản lý phiên bản mô hình trên web.

> **Mô tả ảnh cần bổ sung — Hình 50:** Chụp riêng danh sách phiên bản mô hình trên web với trạng thái triển khai và nạp thực tế. Dùng tài khoản có quyền phù hợp, che vị trí gói chứa đường dẫn cá nhân; giữ đúng trạng thái nếu engine chưa nạp được mô hình.

*Hình 50: Giao diện quản lý phiên bản mô hình trên web*

Phần quản trị người dùng được phát triển trên web, gồm tìm kiếm, lọc, tạo tài khoản, đổi vai trò, khóa/mở khóa và tra cứu nhật ký. Máy chủ đối chiếu quyền hiện hành khi xử lý yêu cầu quản trị. Các quy tắc chặn tự khóa, tự bỏ quyền quản trị và bảo vệ quản trị viên hoạt động cuối cùng được kiểm tra trong dịch vụ; thao tác khóa đồng thời thu hồi refresh token của tài khoản đích. Nhật ký ghi hành động, người thực hiện, kết quả và thông tin thay đổi để phục vụ tra cứu.

Hình 51 thể hiện ngữ cảnh quản lý và một thao tác thay đổi quyền.

> **Mô tả ảnh cần bổ sung — Hình 51:** Chụp một màn hình danh sách người dùng trên web khi mở hộp thoại đổi vai trò hoặc khóa tài khoản thử nghiệm. Giữ ngữ cảnh danh sách và tên thao tác; che email, số điện thoại và địa chỉ IP. Không bổ sung màn hình nhật ký vào cùng ảnh.

*Hình 51: Giao diện quản lý người dùng và phân quyền trên web*

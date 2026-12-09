## 4.11. Phát triển module quản lý nguồn dữ liệu và phiên bản mô hình

### 4.11.1. Chức năng đã phát triển

Module hiện thực mục 2.9, tập trung hai loại tài nguyên: cấu hình nguồn dữ liệu và phiên bản mô hình AI. Web và app đều có thẻ tra cứu, biểu mẫu tạo/sửa và thao tác theo quyền trong nhóm Dữ liệu & AI. Nhà nghiên cứu được đọc; các thao tác quản trị tài nguyên được giới hạn cho ADMIN ở backend và được giao diện ẩn/hiện tương ứng.

Nguồn dữ liệu có mã, tên, loại, phương thức kết nối, cấu hình, phạm vi và trạng thái. Phiên bản mô hình có tên, phiên bản, mục đích mô phỏng, vị trí gói triển khai, thông tin huấn luyện và chỉ số đánh giá. Người quản trị đăng ký và điều khiển việc đưa gói mô hình đã có vào phục vụ; giao diện chưa cung cấp chức năng huấn luyện trực tiếp.

### 4.11.2. Quản lý nguồn và kích hoạt đồng bộ đúng dịch vụ

Khi tạo nguồn, hệ thống kiểm tra mã trùng và chỉ chấp nhận mã chưa được sử dụng. Cập nhật thông tin quản trị được tách khỏi các thông tin vận hành như thời điểm đồng bộ để tránh ghi đè thay đổi của tác vụ đang chạy. Người quản trị có thể bật hoặc tạm dừng nguồn bằng thao tác đổi trạng thái riêng.

Với nguồn đã có tác vụ thu thập, người quản trị có thể yêu cầu đồng bộ ngay. Hệ thống chuyển yêu cầu đến dịch vụ phụ trách nguồn và trả thông tin tác vụ đã được tiếp nhận hay chưa. Kết quả tiếp nhận chưa phải kết quả cuối cùng của quá trình tải và xử lý dữ liệu.

Nguồn chưa có tác vụ thu thập tương ứng sẽ được thông báo không hỗ trợ đồng bộ. Việc khai báo tên và địa chỉ kết nối mới chưa tự hình thành một bộ thu thập; tích hợp thêm nhà cung cấp vẫn cần xử lý lấy dữ liệu, chuẩn hóa và lịch cập nhật.

Trước khi xóa nguồn, hệ thống kiểm tra nguồn đã gắn tác vụ hoặc đã có lượt thu thập hay chưa. Nguồn đang được sử dụng sẽ bị từ chối xóa, giúp giữ mối liên hệ giữa dữ liệu đã tiếp nhận và nơi cung cấp.

### 4.11.3. Vòng đời mô hình và trạng thái nạp thực tế

Phiên bản mô hình được quản lý qua các trạng thái bản nháp, kiểm tra, đã triển khai và ngừng sử dụng. Khi triển khai, hệ thống yêu cầu gói mô hình, ghi thời điểm áp dụng, ngừng bản đang triển khai trước đó cùng mục đích và yêu cầu máy chủ suy luận nạp lại. Các thông tin quan trọng của mô hình đang phục vụ được bảo vệ khỏi thay đổi trực tiếp.

Giao diện phân biệt trạng thái quản lý của phiên bản với trạng thái mô hình đã được nạp thực tế. Khi yêu cầu nạp lại chưa thành công, danh sách vẫn có thể hiển thị thông tin quản lý cùng tình trạng máy chủ suy luận. Sự phân biệt này giúp người quản trị biết mô hình đã được chọn triển khai nhưng chưa sẵn sàng phục vụ.

Trước khi nhận một phiên mô phỏng, hệ thống kiểm tra lại cả phiên bản được triển khai và khả năng phục vụ của máy chủ suy luận. Nhờ đó, người dùng nhận thông báo chưa sẵn sàng khi mô hình chưa nạp được, thay vì tạo phiên chạy chỉ dựa vào nhãn triển khai.

### 4.11.4. Giao diện quản lý trên web và app

Web trình bày bảng nguồn cùng thao tác đồng bộ/đổi trạng thái và bảng mô hình cùng trạng thái engine. Hình 53 dành cho hai thẻ tài nguyên liên quan.

> [CẦN CHỤP HÌNH 53: Web, Dữ liệu & AI; ghép (a) danh sách nguồn với thao tác theo quyền ADMIN và (b) danh sách model có trạng thái triển khai/nạp. Che endpoint riêng hoặc cấu hình chứa khóa.]

*Hình 53: Giao diện quản lý nguồn dữ liệu và phiên bản mô hình trên web*

Trên app, danh sách tài nguyên và các biểu mẫu được bố trí thành từng thẻ để người dùng xem hoặc thực hiện thao tác theo quyền. Hình 54 minh họa cách trình bày nguồn và mô hình trên màn hình di động.

> [CẦN CHỤP HÌNH 54: App; ghép thẻ Nguồn và Model AI, hoặc danh sách và biểu mẫu của cùng một tài nguyên. Dùng tài khoản có quyền; không để lộ đường dẫn cá nhân hoặc thông tin kết nối nhạy cảm.]

*Hình 54: Giao diện quản lý nguồn dữ liệu và phiên bản mô hình trên app*

### 4.11.5. Kết quả triển khai và giới hạn

Module đã cung cấp khả năng tra cứu nguồn và phiên bản mô hình trên cả web và app; quản trị viên có thêm thao tác tạo, sửa, đổi trạng thái và xóa theo điều kiện. Chức năng đồng bộ giúp chủ động yêu cầu cập nhật nguồn đã tích hợp, còn trạng thái nạp mô hình hỗ trợ xác định khả năng chạy mô phỏng.

Khả năng sử dụng mô hình phụ thuộc tính hợp lệ của gói triển khai và việc nạp thành công trên máy chủ suy luận. Chuyển trạng thái quản lý chưa thay thế việc đánh giá chất lượng mô hình bằng thực nghiệm. Chức năng hiện tập trung vào quản lý vòng đời; phương pháp và mức xác nhận kết quả so sánh mô hình được trình bày tại mục 3.6–3.7, còn kiểm thử tích hợp ứng dụng được tổng hợp ở mục 4.16.

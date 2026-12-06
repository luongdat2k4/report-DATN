## 3. Biểu đồ hoạt động

Phần này trình bày biểu đồ hoạt động của mười ba module tương ứng với các nhóm chức năng đã đặc tả ở mục 2. Trong mỗi module, luồng trên web và luồng trên ứng dụng di động được trình bày bằng hai biểu đồ riêng, ký hiệu a và b của cùng số hình. Hai nền tảng dùng chung nghiệp vụ nhưng có thể khác điểm vào, màn hình, thứ tự thao tác, cách lưu dữ liệu và xử lý kết quả; không coi một biểu đồ là luồng chung cho cả hai.

Các biểu đồ app được đối chiếu với mã nguồn DATN_Mobile và kịch bản app ở mục 2. Đăng ký và đăng nhập là các luồng vào ứng dụng; các chức năng còn lại được thực hiện sau khi đã đăng nhập. Với module quản lý người dùng và nhật ký, biểu đồ web mô tả quản trị toàn hệ thống, còn biểu đồ app chỉ mô tả lịch sử hoạt động cá nhân đã được triển khai. Mỗi biểu đồ thể hiện các bước chính, điểm kiểm tra điều kiện và các nhánh kết quả; những thao tác tùy chọn được giải thích kèm hình.

## 3. Biểu đồ hoạt động

Phần này trình bày biểu đồ hoạt động của mười bốn module tương ứng với các nhóm chức năng đã đặc tả ở mục 2. Trong mỗi module, luồng trên web và luồng trên ứng dụng di động được trình bày bằng hai biểu đồ riêng, ký hiệu a và b của cùng số hình. Hai nền tảng dùng chung nghiệp vụ nhưng có thể khác điểm vào, màn hình, thứ tự thao tác, cách lưu dữ liệu và xử lý kết quả; không coi một biểu đồ là luồng chung cho cả hai.

Các biểu đồ được xây dựng ở mức nghiệp vụ, bám theo chuỗi sự kiện chính của kịch bản web và app tương ứng ở mục 2. Mỗi biểu đồ giữ các hoạt động chính, quyết định làm thay đổi luồng và kết quả xử lý; các thao tác giao diện nhỏ, chi tiết lưu phiên, gọi dịch vụ và tải lại dữ liệu được gộp vào hoạt động tương ứng. Ngoại lệ phụ và luồng thay thế được giải thích ngắn dưới hình, không triển khai toàn bộ thành các nhánh trong sơ đồ. Bản Mermaid và PlantUML của mỗi hình mô tả cùng một luồng.

Đăng ký và đăng nhập là các luồng vào ứng dụng; các chức năng app còn lại có điều kiện đã đăng nhập. Những điều kiện chung như phiên đăng nhập và vai trò được nêu trong kịch bản hoặc phần giải thích, chỉ thể hiện thành quyết định khi cần phân biệt các nhánh nghiệp vụ. Với module quản lý người dùng và nhật ký, biểu đồ web mô tả quản trị toàn hệ thống, còn biểu đồ app chỉ mô tả lịch sử hoạt động cá nhân.

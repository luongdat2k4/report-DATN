## 4. Biểu đồ tuần tự

Phần này chọn các kịch bản chuẩn thành công từ biểu đồ hoạt động tại mục 3, đối chiếu use case tại mục 2. Mỗi hình mô tả một đường đi cụ thể với điều kiện xác định; không gộp toàn bộ chức năng, luồng thay thế và ngoại lệ vào cùng hình. Web và app giữ hình riêng, hậu tố a và b; trợ lý có hai kịch bản: hỏi đáp dự báo và xác nhận mô phỏng.

**Cách viết kịch bản và thông điệp**

Kịch bản ghi ngắn thao tác người dùng, đối tượng nhận yêu cầu, phương thức xử lý chính và kết quả. Một bước có thể tương ứng nhiều thông điệp trên hình. Mũi tên liền ghi tên phương thức của đối tượng nhận, ví dụ register(request); mũi tên nét đứt ghi dữ liệu hoặc kết quả trả về, ví dụ AuthResponse, hồ sơ mới hoặc danh sách cảnh báo. Hàm trả bool ghi true trong kịch bản thành công; hàm void ghi Hoàn tất để biểu thị trả quyền điều khiển, dữ liệu hiển thị lấy từ trạng thái đã cập nhật. Không dùng call/return chung chung khi đã xác định được phương thức và kết quả.

Các đường sống giữ tên lớp/controller/service/repository thực tế ở những tầng cần thiết để hiểu kịch bản. Giao diện dùng Boundary, thành phần điều phối dùng Control, repository ghi nhãn «repository». Repository không đồng nhất với entity User. Thanh thực thi biểu thị khoảng xử lý từ lúc nhận lời gọi đến khi trả kết quả; lời gọi hàm và dữ liệu trả về là hai thông điệp khác nhau.

Mỗi hình chỉ giữ chuỗi gọi chính. Các tầng phụ, thao tác lưu trữ, cache, mapper và nhật ký có thể nằm trong phần xử lý nội bộ của đối tượng được gọi, ghi chú khi cần; không đổi tên hoặc gán phương thức cho lớp khác. Trên app, một số hình dừng tại lớp service HTTP để giữ ngắn; chi tiết backend nằm trong lời gọi đó. Không bắt buộc thêm đường sống cho mọi đối tượng được truyền làm tham số.

**Phạm vi kịch bản chuẩn**

Điều kiện đầu hình xác định dữ liệu, quyền và trạng thái hợp lệ. Ví dụ: đăng nhập bằng mật khẩu đúng; đọc một thông báo chưa đọc; triển khai một phiên bản hợp lệ; xác nhận một đề xuất PENDING. Các nhánh lỗi, hủy, thiếu dữ liệu hoặc không đủ quyền thuộc use case/activity và không vẽ trong hình chuẩn này.

Với mô phỏng và xuất Excel, hệ thống trả mã phiên/công việc trước khi hoàn tất; tác vụ vẫn chạy nền. Hình chọn lượt theo dõi nhận COMPLETED, lược các lượt kiểm tra trước đó và không hàm ý tác vụ chạy đồng bộ. Luồng xác nhận mô phỏng qua trợ lý chọn phiên hoàn tất trong thời gian chờ. Nạp mô hình chọn trường hợp engine xác nhận đã nạp đúng phiên bản; đánh giá sai số chọn trường hợp có quan trắc phù hợp.

Mermaid và PlantUML của mỗi hình giữ cùng đối tượng, lời gọi, phản hồi và thanh thực thi. Số hình được giữ để đối chiếu báo cáo; số thông điệp trên hình không bắt buộc khớp số bước của kịch bản.

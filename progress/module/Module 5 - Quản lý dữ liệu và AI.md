# Module 5: Giao diện quản lý dữ liệu và AI

## 1. Theo dõi dữ liệu khí tượng đầu vào

**Tên chức năng:** Theo dõi dữ liệu khí tượng đầu vào.

**Chức năng:** Cho phép người quản trị hoặc nhà nghiên cứu xem dữ liệu dạng bảng, text và hình ảnh mà hệ thống thu thập từ các nguồn khí tượng.

**Cơ chế hoạt động:** Hệ thống phân loại dữ liệu theo nguồn, thời điểm, khu vực, loại chỉ số và trạng thái xử lý. Với dữ liệu ảnh, hệ thống hiển thị metadata như thời điểm chụp, phạm vi ảnh và trạng thái phân tích.

**Vai trò trong module:** Chức năng này giúp kiểm soát chất lượng dữ liệu đầu vào trước khi dữ liệu được dùng cho dự báo và mô phỏng AI.

## 2. Kiểm tra trạng thái xử lý dữ liệu

**Tên chức năng:** Kiểm tra trạng thái tiền xử lý dữ liệu.

**Chức năng:** Cho phép người dùng biết dữ liệu thô đã được tiếp nhận, làm sạch, chuẩn hóa hay đang gặp lỗi.

**Cơ chế hoạt động:** Backend cập nhật trạng thái xử lý cho từng bản ghi dữ liệu. Giao diện hiển thị các trạng thái như đã tiếp nhận, đang làm sạch, đã chuẩn hóa, lỗi dữ liệu hoặc sẵn sàng cho AI, kèm thông tin lỗi nếu có.

**Vai trò trong module:** Chức năng này giúp phát hiện sớm dữ liệu thiếu, nhiễu, sai đơn vị đo hoặc mất kết nối nguồn.

## 3. Tra cứu và lọc dữ liệu theo thời gian

**Tên chức năng:** Tra cứu dữ liệu theo khoảng thời gian và khu vực.

**Chức năng:** Cho phép người dùng lọc dữ liệu khí tượng theo thời gian, khu vực, nguồn dữ liệu và loại chỉ số.

**Cơ chế hoạt động:** Người dùng chọn bộ lọc trên giao diện, frontend gửi điều kiện truy vấn đến backend và nhận về danh sách dữ liệu phù hợp. Với lượng dữ liệu lớn, hệ thống cần phân trang hoặc tải theo lô để bảo đảm hiệu năng.

**Vai trò trong module:** Chức năng này giúp dữ liệu có thể được tra cứu và kiểm chứng khi cần phân tích nguyên nhân của một kết quả dự báo.

## 4. Xuất dữ liệu phục vụ báo cáo

**Tên chức năng:** Xuất dữ liệu khí tượng ra Excel.

**Chức năng:** Cho phép người dùng xuất dữ liệu đang xem hoặc dữ liệu theo bộ lọc ra file Excel.

**Cơ chế hoạt động:** Hệ thống lấy tập dữ liệu theo điều kiện lọc hiện tại và tạo file Excel gồm thời gian đo, khu vực, nguồn dữ liệu, đơn vị đo, giá trị chỉ số và trạng thái xử lý. Với dữ liệu ảnh, file có thể lưu đường dẫn hoặc metadata thay vì nhúng toàn bộ ảnh.

**Vai trò trong module:** Chức năng này phục vụ báo cáo, lưu trữ và phân tích ngoại tuyến ngoài hệ thống.

## 5. Quản lý phiên bản model AI

**Tên chức năng:** Quản lý và hiển thị phiên bản model AI.

**Chức năng:** Cho phép người dùng xem model AI nào đang được sử dụng, trạng thái của model và lịch sử cập nhật phiên bản.

**Cơ chế hoạt động:** Backend quản lý các trường hợp cập nhật version và cung cấp API cho frontend hiển thị thông tin version. Mỗi kết quả dự báo hoặc mô phỏng cần gắn với phiên bản model đã tạo ra kết quả đó.

**Vai trò trong module:** Chức năng này giúp truy vết kết quả AI và đánh giá tác động khi model được cập nhật.

## 6. Giám sát chất lượng kết quả AI

**Tên chức năng:** Giám sát chất lượng dự báo và mô phỏng.

**Chức năng:** Cho phép người dùng theo dõi mức độ chính xác và độ ổn định của kết quả AI.

**Cơ chế hoạt động:** Hệ thống tổng hợp các chỉ số như sai số dự báo, độ lệch giữa mô phỏng và dữ liệu thực tế, tỷ lệ tin cậy và khu vực thường có sai số cao. Khi sai lệch vượt ngưỡng, hệ thống đánh dấu để người dùng kiểm tra.

**Vai trò trong module:** Chức năng này hỗ trợ vòng phản hồi và cải thiện chất lượng mô hình AI theo thời gian.

## 7. Quản lý nguồn dữ liệu khí tượng

**Tên chức năng:** Quản lý nguồn dữ liệu khí tượng.

**Chức năng:** Cho phép người quản trị theo dõi các nguồn dữ liệu đang được hệ thống sử dụng.

**Cơ chế hoạt động:** Hệ thống lưu thông tin từng nguồn dữ liệu như trạng thái kết nối, tần suất cập nhật, phạm vi dữ liệu và quyền khai thác. Khi một nguồn mất kết nối hoặc không hợp lệ, giao diện hiển thị cảnh báo để tránh dùng dữ liệu không đáng tin cậy.

**Vai trò trong module:** Chức năng này bảo đảm dữ liệu phục vụ AI và bản đồ thời tiết có nguồn gốc rõ ràng, ổn định và đúng phạm vi sử dụng.

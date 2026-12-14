### 4.2.5. Trợ lý thời tiết và thông báo

Trợ lý trả lời câu hỏi thời tiết, dự báo, chất lượng không khí và cảnh báo qua khung chat web hoặc màn hình hội thoại app. Người dùng đăng nhập có thể quản lý và tiếp tục hội thoại trong bảy ngày.

> **Mô tả ảnh cần bổ sung — Hình 52:** Chụp riêng khung chat web với câu hỏi đủ địa điểm, thời gian và câu trả lời dựa trên dữ liệu thực tế. Giữ đủ nội dung để đọc được ngữ cảnh.

*Hình 52: Giao diện hỏi đáp với trợ lý thời tiết trên web*

Hệ thống xác định chủ đề, địa điểm, thời gian và hỏi thêm khi thiếu. Số liệu lấy từ dịch vụ nghiệp vụ; mô hình ngôn ngữ hỗ trợ hiểu, diễn đạt. Câu trả lời được kiểm tra và có mẫu dự phòng khi lỗi diễn đạt.

Tài khoản nghiên cứu và quản trị có thể đề xuất mô phỏng qua trợ lý. Người dùng xác nhận hoặc hủy phạm vi, thời gian, tham số trên thẻ đề xuất. Backend kiểm tra quyền và trả trạng thái hoặc kết quả phiên.

> **Mô tả ảnh cần bổ sung — Hình 53:** Chụp riêng thẻ đề xuất mô phỏng trên app, có vùng, thời hạn, tham số điều chỉnh và nút xác nhận/hủy. Dùng tài khoản đủ quyền, giữ trạng thái chờ nếu chưa chạy; thông số phải là phản hồi thực tế.

*Hình 53: Giao diện xác nhận đề xuất mô phỏng trên app*

Hộp thông báo hỗ trợ lọc, xem, đánh dấu đã đọc và ẩn. Nội dung gồm cảnh báo, bản tin ngày, giờ đi lại và thông báo hệ thống; trạng thái đọc lưu riêng theo tài khoản.

> **Mô tả ảnh cần bổ sung — Hình 54:** Chụp riêng hộp thông báo trên app có bộ lọc và phân biệt đã đọc/chưa đọc. Dùng tài khoản thử nghiệm. Ảnh này minh họa hộp thông báo trong ứng dụng, chưa phải bằng chứng tiếp nhận thông báo đẩy.

*Hình 54: Giao diện hộp thông báo trên app*

Loại thông báo, mức nhận và giờ yên lặng được lưu tại backend, dùng chung cho web và app. Backend hỗ trợ Firebase Cloud Messaging; app cần hoàn thiện luồng nhận thông báo đẩy.

> **Mô tả ảnh cần bổ sung — Hình 55:** Chụp riêng màn hình cài đặt nhận thông báo trên app, thể hiện loại thông báo, mức nhận hoặc giờ yên lặng. Giữ rõ trạng thái các lựa chọn.

*Hình 55: Giao diện cài đặt nhận thông báo trên app*

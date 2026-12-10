### 4.2.5. Trợ lý thời tiết và thông báo

Trợ lý hỗ trợ hỏi đáp về thời tiết, dự báo, chất lượng không khí và cảnh báo bằng ngôn ngữ tự nhiên. Web sử dụng khung chat nổi, còn app có màn hình hội thoại riêng. Người dùng đã đăng nhập có thể quản lý và tiếp tục hội thoại trong thời hạn lưu bảy ngày. Hình 52 minh họa một lượt hỏi đáp trên web.

> **Mô tả ảnh cần bổ sung — Hình 52:** Chụp riêng khung chat web với câu hỏi đủ địa điểm, thời gian và câu trả lời dựa trên dữ liệu thực tế. Giữ đủ nội dung để đọc được ngữ cảnh.

*Hình 52: Giao diện hỏi đáp với trợ lý thời tiết trên web*

Hệ thống xác định chủ đề, địa điểm, thời gian và hỏi bổ sung khi thiếu thông tin. Số liệu trả lời được truy vấn từ dịch vụ nghiệp vụ; mô hình ngôn ngữ hỗ trợ hiểu yêu cầu và diễn đạt. Câu trả lời được kiểm tra trước khi hiển thị, với nội dung theo mẫu dự phòng khi dịch vụ diễn đạt gặp lỗi.

Tài khoản nghiên cứu và quản trị có thể đề xuất mô phỏng qua trợ lý. Thẻ đề xuất trình bày phạm vi, thời gian và tham số để người dùng xác nhận hoặc hủy như Hình 53. Backend kiểm tra quyền trước khi tạo phiên; trợ lý trả thông tin trạng thái hoặc kết quả tùy tiến trình thực thi.

> **Mô tả ảnh cần bổ sung — Hình 53:** Chụp riêng thẻ đề xuất mô phỏng trên app, có vùng, thời hạn, tham số điều chỉnh và nút xác nhận/hủy. Dùng tài khoản đủ quyền, giữ trạng thái chờ nếu chưa chạy; thông số phải là phản hồi thực tế.

*Hình 53: Giao diện xác nhận đề xuất mô phỏng trên app*

Hộp thông báo cho phép lọc, đọc chi tiết, đánh dấu đã đọc và ẩn nội dung. Thông báo được tạo từ cảnh báo, bản tin ngày, giờ đi lại hoặc thông báo hệ thống. Mỗi tài khoản có trạng thái đọc riêng. Hình 54 thể hiện hộp thông báo trên app.

> **Mô tả ảnh cần bổ sung — Hình 54:** Chụp riêng hộp thông báo trên app có bộ lọc và phân biệt đã đọc/chưa đọc. Dùng tài khoản thử nghiệm. Ảnh này minh họa hộp thông báo trong ứng dụng, chưa phải bằng chứng tiếp nhận thông báo đẩy.

*Hình 54: Giao diện hộp thông báo trên app*

Người dùng tùy chỉnh loại thông báo, mức nhận và giờ yên lặng tại màn hình cài đặt như Hình 55. Cài đặt được lưu tại backend để sử dụng trên web và app. Backend đã hỗ trợ gửi qua Firebase Cloud Messaging, còn luồng tiếp nhận thông báo đẩy trên app cần tiếp tục hoàn thiện.

> **Mô tả ảnh cần bổ sung — Hình 55:** Chụp riêng màn hình cài đặt nhận thông báo trên app, thể hiện loại thông báo, mức nhận hoặc giờ yên lặng. Giữ rõ trạng thái các lựa chọn.

*Hình 55: Giao diện cài đặt nhận thông báo trên app*

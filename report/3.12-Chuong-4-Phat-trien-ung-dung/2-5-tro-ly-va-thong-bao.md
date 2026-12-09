### 4.2.5. Trợ lý thời tiết và thông báo

Trợ lý cho phép hỏi thời tiết, dự báo, chất lượng không khí, cảnh báo, bão và lũ bằng ngôn ngữ tự nhiên. Web bố trí khung chat nổi, còn app sử dụng màn hình hội thoại riêng. Người dùng đã đăng nhập có thể tạo, chọn, tiếp tục hoặc xóa hội thoại trong thời hạn lưu bảy ngày. Tài khoản nghiên cứu và quản trị có thêm chức năng đề xuất mô phỏng, xác nhận chạy và yêu cầu giải thích kết quả.

Khi tiếp nhận câu hỏi, hệ thống kết hợp luật với mô hình ngôn ngữ để xác định chủ đề, địa điểm và thời gian; nếu thiếu thông tin thì hỏi bổ sung. Địa danh được đối chiếu với danh mục nội bộ, sau đó chatbot-service truy vấn các dịch vụ nghiệp vụ bằng token của người dùng. Số liệu trả lời lấy từ kết quả truy vấn, còn mô hình ngôn ngữ hỗ trợ hiểu yêu cầu và diễn đạt. Hình 52 minh họa một lượt trao đổi với trợ lý trên web.

> **Mô tả ảnh cần bổ sung — Hình 52:** Chụp riêng khung chat web với câu hỏi đủ địa điểm, thời gian và câu trả lời dựa trên dữ liệu thực tế. Giữ đủ nội dung để đọc được ngữ cảnh.

*Hình 52: Giao diện hỏi đáp với trợ lý thời tiết trên web*

Hình 53 minh họa giao diện xác nhận đề xuất mô phỏng trên app.

> **Mô tả ảnh cần bổ sung — Hình 53:** Chụp riêng thẻ đề xuất mô phỏng trên app, có vùng, thời hạn, tham số điều chỉnh và nút xác nhận/hủy. Dùng tài khoản đủ quyền, giữ trạng thái chờ nếu chưa chạy; thông số phải là phản hồi thực tế.

*Hình 53: Giao diện xác nhận đề xuất mô phỏng trên app*

Luồng trợ lý tách nhiệm vụ hiểu câu hỏi với nhiệm vụ diễn đạt từ dữ liệu. Ollama hỗ trợ phân tích yêu cầu và trích thông số; dịch vụ mô hình ngôn ngữ tương thích OpenAI hỗ trợ diễn đạt theo cấu hình. Trước khi trả lời, bộ kiểm tra đối chiếu các giá trị số với dữ liệu được phép sử dụng, đồng thời kiểm tra độ dài và định dạng. Khi dịch vụ diễn đạt gặp lỗi hoặc câu trả lời không đạt điều kiện, hệ thống dùng nội dung theo mẫu từ dữ liệu đã truy vấn. Cơ chế này hạn chế số liệu không có căn cứ, nhưng chưa đủ phát hiện mọi trường hợp gắn nhầm chỉ số, đơn vị hoặc địa điểm.

Đề xuất mô phỏng được hiển thị thành thẻ để người dùng kiểm tra trước khi chạy. Khi xác nhận, máy chủ kiểm tra chủ sở hữu hội thoại, trạng thái hành động và quyền mô phỏng rồi tạo kịch bản và phiên. Trợ lý trả kết quả nếu phiên đã hoàn thành, hoặc thông tin phiên nếu còn chạy; hủy đề xuất kết thúc hành động mà không khởi chạy. Trạng thái đã xác nhận của thẻ chỉ thể hiện thao tác đã được tiếp nhận, không đồng nghĩa phiên suy luận đã hoàn thành.

Hộp thông báo cung cấp danh sách, số chưa đọc, bộ lọc, đọc chi tiết, đánh dấu đã đọc và ẩn. Nội dung được tạo từ cảnh báo, bản tin ngày, giờ đi lại hoặc thông báo hệ thống do quản trị viên phát hành. Dữ liệu sự kiện tách khỏi trạng thái người nhận để mỗi tài khoản có trạng thái đọc độc lập; dấu nhận diện sự kiện và người nhận giúp hạn chế tạo trùng khi tác vụ đánh giá lặp lại. Hình 54 thể hiện danh sách thông báo trên app.

> **Mô tả ảnh cần bổ sung — Hình 54:** Chụp riêng hộp thông báo trên app có bộ lọc và phân biệt đã đọc/chưa đọc. Dùng tài khoản thử nghiệm. Ảnh này minh họa hộp thông báo trong ứng dụng, chưa phải bằng chứng tiếp nhận thông báo đẩy.

*Hình 54: Giao diện hộp thông báo trên app*

Hình 55 minh họa giao diện cài đặt nhận thông báo trên app.

> **Mô tả ảnh cần bổ sung — Hình 55:** Chụp riêng màn hình cài đặt nhận thông báo trên app, thể hiện loại thông báo, mức nhận hoặc giờ yên lặng. Giữ rõ trạng thái các lựa chọn.

*Hình 55: Giao diện cài đặt nhận thông báo trên app*

Cài đặt thông báo được lưu tại backend để đọc lại trên web và app. Mỗi yêu cầu xem, đọc hoặc ẩn đều được kiểm tra theo người nhận. Backend đã có xử lý đăng ký thiết bị và gửi qua Firebase Cloud Messaging; luồng tiếp nhận thông báo đẩy trên app vẫn cần hoàn thiện, trong khi hộp thông báo có thể sử dụng khi truy cập ứng dụng.

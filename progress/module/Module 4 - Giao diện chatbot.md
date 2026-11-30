# Module 4: Giao diện chatbot

## 1. Hỏi đáp thời tiết bằng ngôn ngữ tự nhiên

**Tên chức năng:** Hỏi đáp thời tiết bằng ngôn ngữ tự nhiên.

**Chức năng:** Cho phép người dùng hỏi chatbot về tình hình thời tiết, chỉ số khí tượng hoặc dự báo tại một khu vực cụ thể bằng câu hỏi tự nhiên.

**Cơ chế hoạt động:** Chatbot phân tích câu hỏi để xác định vị trí, thời gian và chỉ số cần truy vấn. Sau đó hệ thống gọi dữ liệu từ backend hoặc kết quả AI đã xử lý để tạo câu trả lời kèm thời điểm dữ liệu.

**Vai trò trong module:** Chức năng này giúp người dùng tiếp cận dữ liệu thời tiết dễ hơn mà không cần thao tác nhiều trên bản đồ hoặc biểu đồ.

## 2. Trích xuất tham số mô phỏng từ câu lệnh

**Tên chức năng:** Trích xuất tham số mô phỏng từ câu lệnh.

**Chức năng:** Cho phép nhà nghiên cứu thiết lập kịch bản mô phỏng thông qua hội thoại với AI.

**Cơ chế hoạt động:** Chatbot phân tích câu lệnh để tách các thành phần như khu vực, chỉ số cần thay đổi, mức thay đổi và thời gian mô phỏng. Nếu thiếu thông tin, chatbot hỏi lại; nếu đủ thông tin, hệ thống chuyển câu lệnh thành bộ tham số có cấu trúc gửi sang module mô phỏng.

**Vai trò trong module:** Chức năng này biến chatbot thành công cụ điều khiển mô phỏng, giúp giảm thao tác nhập liệu thủ công.

## 3. Giải thích kết quả dự báo và mô phỏng

**Tên chức năng:** Giải thích kết quả dự báo bằng AI.

**Chức năng:** Cho phép người dùng yêu cầu chatbot giải thích vì sao kết quả dự báo hoặc mô phỏng cho ra một hiện tượng thời tiết cụ thể.

**Cơ chế hoạt động:** Chatbot đọc dữ liệu đầu vào, kết quả dự báo, kết quả mô phỏng, độ tin cậy và các chỉ số liên quan. Sau đó hệ thống tạo phần giải thích theo ngôn ngữ dễ hiểu, đồng thời nêu rõ mức độ chắc chắn nếu kết quả còn có sai số.

**Vai trò trong module:** Chức năng này tăng tính minh bạch của AI và giúp nhà nghiên cứu hiểu ý nghĩa nghiệp vụ của kết quả.

## 4. Chỉnh sửa kịch bản mô phỏng qua chatbot

**Tên chức năng:** Chỉnh sửa kịch bản mô phỏng qua chatbot.

**Chức năng:** Cho phép người dùng tiếp tục điều chỉnh một kịch bản mô phỏng đang có bằng các câu lệnh hội thoại.

**Cơ chế hoạt động:** Chatbot xác định kịch bản đang được nhắc tới, cập nhật các tham số bị thay đổi và giữ nguyên các tham số còn lại. Với thay đổi quan trọng, hệ thống tóm tắt lại kịch bản mới để người dùng xác nhận trước khi chạy mô phỏng.

**Vai trò trong module:** Chức năng này hỗ trợ quy trình thử nghiệm lặp lại, giúp người dùng tinh chỉnh giả thuyết nhanh hơn.

## 5. Cảnh báo sai lệch và gợi ý kiểm tra

**Tên chức năng:** Cảnh báo sai lệch dự báo qua chatbot.

**Chức năng:** Cho phép chatbot thông báo cho người dùng khi hệ thống phát hiện kết quả dự báo hoặc mô phỏng lệch đáng kể so với dữ liệu thực tế.

**Cơ chế hoạt động:** Khi backend ghi nhận sai lệch vượt ngưỡng, hệ thống gửi thông tin gồm khu vực, chỉ số, mức sai lệch và thời điểm sang chatbot. Chatbot trình bày cảnh báo và gợi ý kiểm tra dữ liệu đầu vào, phiên bản model hoặc phạm vi mô phỏng.

**Vai trò trong module:** Chức năng này đưa chatbot vào vòng phản hồi nghiệp vụ, giúp người dùng theo dõi chất lượng dự báo kịp thời.

## 6. Quản lý ngữ cảnh hội thoại

**Tên chức năng:** Quản lý ngữ cảnh làm việc với AI.

**Chức năng:** Cho phép chatbot hiểu các câu hỏi nối tiếp dựa trên vị trí, kịch bản, chỉ số hoặc kết quả mà người dùng vừa trao đổi.

**Cơ chế hoạt động:** Hệ thống lưu ngữ cảnh trong phạm vi phiên làm việc, bao gồm địa điểm đang xem, kịch bản mô phỏng đang mở và kết quả gần nhất. Khi người dùng hỏi tiếp bằng câu ngắn, chatbot sử dụng ngữ cảnh này để hiểu đúng yêu cầu.

**Vai trò trong module:** Chức năng này giúp hội thoại tự nhiên hơn và giảm việc người dùng phải lặp lại thông tin.

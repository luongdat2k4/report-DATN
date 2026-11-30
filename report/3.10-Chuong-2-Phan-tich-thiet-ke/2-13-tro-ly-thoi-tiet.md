### 2.13. Trao đổi với trợ lý thời tiết

Chức năng trợ lý cho phép người dùng đã đăng nhập đặt câu hỏi bằng ngôn ngữ tự nhiên về thời tiết, dự báo, chất lượng không khí, cảnh báo, bão và lũ. Hệ thống kết hợp luật nhận diện với mô hình ngôn ngữ Qwen2.5-3B chạy qua Ollama để xác định ý định và địa điểm. Các con số và tham số mô phỏng được tách, kiểm tra bằng mã xử lý; địa danh được đối chiếu với dữ liệu hành chính và dịch vụ vị trí. Số liệu trả lời được lấy từ các dịch vụ nghiệp vụ, không lấy từ kiến thức sẵn có của mô hình ngôn ngữ. Khi thiếu thông tin, trợ lý yêu cầu người dùng bổ sung thay vì tự chọn giá trị.

Mỗi tài khoản có thể tạo, xem lại và xóa các hội thoại của mình. Hệ thống lưu ngữ cảnh gồm chủ đề, địa điểm, thời gian và thông số mô phỏng để xử lý câu hỏi tiếp nối như “còn ngày mai?”. Tin nhắn được giữ bảy ngày kể từ lúc gửi; hội thoại được giữ bảy ngày kể từ lần cập nhật cuối. Việc truy cập hội thoại phải được kiểm tra theo chủ sở hữu.

Với tài khoản có quyền nghiên cứu hoặc quản trị, trợ lý có thể đề xuất kịch bản mô phỏng theo tỉnh, kiểm tra giới hạn và hiển thị thẻ thông số để xác nhận hoặc hủy. Chỉ sau khi người dùng xác nhận, hệ thống mới tạo kịch bản và yêu cầu chạy bằng quyền của chính người dùng. Địa điểm cấp xã được quy về tỉnh chứa nó khi đề xuất mô phỏng. Trợ lý còn hỗ trợ giải thích kết quả phiên chạy từ dữ liệu đã có.

**Bảng 16: Kịch bản use case trao đổi với trợ lý thời tiết**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Trao đổi với trợ lý thời tiết</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập; chạy mô phỏng yêu cầu vai trò nghiên cứu hoặc quản trị</td></tr>
  <tr><td><strong>Kênh giao diện</strong></td><td>Khung chat trên web; backend cung cấp API dùng chung cho ứng dụng di động</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Phiên đăng nhập hợp lệ; nếu mở hội thoại đã có thì hội thoại phải thuộc người dùng hiện tại; tạo hội thoại mới gắn chủ sở hữu với tài khoản đang đăng nhập. Các dịch vụ dữ liệu tương ứng phải khả dụng khi xử lý câu hỏi cần tra cứu</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không cho truy cập hội thoại của người khác; không tự chạy mô phỏng khi chưa xác nhận; không tự tạo số liệu thời tiết khi thiếu dữ liệu nguồn</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Câu hỏi và phản hồi được lưu vào hội thoại; câu trả lời phù hợp địa điểm, thời gian và dữ liệu nguồn; ngữ cảnh được cập nhật để hỗ trợ lượt hỏi tiếp theo</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở trợ lý và tạo hội thoại mới hoặc chọn một hội thoại còn trong thời hạn lưu.<br>
    2. Người dùng nhập câu hỏi và chọn <strong>Gửi</strong>.<br>
    3. Hệ thống kiểm tra nội dung, nhận diện ý định, xác định địa điểm và thời gian từ câu hỏi cùng ngữ cảnh trước đó.<br>
    4. Hệ thống lấy số liệu từ dịch vụ thời tiết, chất lượng không khí hoặc cảnh báo tương ứng.<br>
    5. Trợ lý hiển thị câu trả lời và lưu tin nhắn, phản hồi cùng ngữ cảnh hội thoại.<br>
    6. Người dùng có thể hỏi tiếp, xem lại lịch sử hoặc xóa hội thoại của mình.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    1.1 Phiên đăng nhập không hợp lệ: yêu cầu xác thực lại; hội thoại không tồn tại, đã hết hạn hoặc không thuộc tài khoản: thông báo không tìm thấy.<br>
    2.1 Nội dung rỗng hoặc vượt hai nghìn ký tự: yêu cầu sửa trước khi gửi.<br>
    3.1 Thiếu hoặc không nhận ra địa điểm, thời gian hay tham số cần thiết: trợ lý hỏi lại; câu ngoài phạm vi được trả lời bằng hướng dẫn chức năng.<br>
    3.2 Mô hình ngôn ngữ không khả dụng: hệ thống vẫn có thể xử lý các câu nhận diện được bằng luật; phạm vi hiểu câu hỏi bị giới hạn.<br>
    4.1 Không có số liệu hoặc không lấy được dữ liệu: thông báo chưa thể trả lời thay vì suy diễn số liệu.<br>
    5.1 Lịch sử quá thời hạn lưu: người dùng tạo hội thoại mới hoặc chọn hội thoại còn hiệu lực.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế — đề xuất và chạy mô phỏng:</strong><br>
    1. Người dùng có quyền nghiên cứu hoặc quản trị mô tả tỉnh, thời lượng và tham số muốn điều chỉnh.<br>
    2. Hệ thống kiểm tra quyền và giới hạn rồi hiển thị thẻ thông số ở trạng thái chờ xác nhận; nếu thiếu hoặc sai thông tin thì yêu cầu bổ sung.<br>
    3. Người dùng chọn <strong>Hủy</strong> để kết thúc đề xuất, hoặc chọn <strong>Xác nhận</strong> để tạo kịch bản và chạy mô phỏng.<br>
    4. Hệ thống trả kết quả và phần giải thích khi phiên hoàn tất; nếu phiên còn chạy sau thời gian chờ thì cung cấp mã phiên để theo dõi trong mục Mô phỏng.<br>
    5. Nếu chưa có mô hình sẵn sàng hoặc thực thi thất bại, thẻ hiển thị trạng thái lỗi cùng lý do. Thẻ đã xác nhận hoặc hủy không được thực hiện lại.<br>
    Người dùng cũng có thể yêu cầu giải thích một phiên mô phỏng được phép truy cập mà không tạo phiên mới.
  </td></tr>
</table>

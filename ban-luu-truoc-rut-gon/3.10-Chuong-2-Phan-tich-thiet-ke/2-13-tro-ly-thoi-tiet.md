### 2.13. Trao đổi với trợ lý thời tiết

Chức năng trợ lý cho phép người dùng đã đăng nhập hỏi thông tin thời tiết và quản lý hội thoại. Người dùng có vai trò nghiên cứu hoặc quản trị có thể yêu cầu giải thích kết quả hoặc đề xuất mô phỏng; việc chạy mô phỏng cần được xác nhận.

Kịch bản trên web và ứng dụng di động lần lượt được trình bày trong Bảng 2.26 và Bảng 2.27.

**Bảng 2.26: Kịch bản use case trao đổi với trợ lý thời tiết (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Trao đổi với trợ lý thời tiết (trên web)</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập; chạy mô phỏng yêu cầu vai trò nghiên cứu hoặc quản trị</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Phiên đăng nhập hợp lệ; nếu mở hội thoại đã có thì hội thoại phải thuộc người dùng hiện tại; tạo hội thoại mới gắn chủ sở hữu với tài khoản đang đăng nhập. Các dịch vụ dữ liệu tương ứng phải khả dụng khi xử lý câu hỏi cần tra cứu</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không cho truy cập hội thoại của người khác; không tự chạy mô phỏng khi chưa xác nhận; không tự tạo số liệu thời tiết khi thiếu dữ liệu nguồn</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Câu hỏi và phản hồi được lưu vào hội thoại; câu trả lời phù hợp địa điểm, thời gian và dữ liệu nguồn; ngữ cảnh được cập nhật để hỗ trợ lượt hỏi tiếp theo</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
    1. Người dùng mở <strong>Trợ lý thời tiết</strong>, tạo hội thoại mới hoặc chọn hội thoại còn hiệu lực.<br>
    2. Người dùng nhập câu hỏi và chọn <strong>Gửi</strong>.<br>
    3. Hệ thống kiểm tra câu hỏi, xác định ý định, địa điểm và thời gian theo ngữ cảnh.<br>
    4. Hệ thống lấy số liệu từ dịch vụ thời tiết, chất lượng không khí hoặc cảnh báo tương ứng.<br>
    5. Trợ lý hiển thị câu trả lời; hệ thống lưu tin nhắn, phản hồi và ngữ cảnh.<br>
    6. Người dùng có thể hỏi tiếp, xem lại lịch sử hoặc xóa hội thoại của mình.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên web:</strong><br>
    1.1 Phiên đăng nhập không hợp lệ: yêu cầu xác thực lại; hội thoại không tồn tại, đã hết hạn hoặc không thuộc tài khoản: thông báo không tìm thấy.<br>
    2.1 Nội dung rỗng hoặc vượt hai nghìn ký tự: yêu cầu sửa trước khi gửi.<br>
    3.1 Thiếu hoặc không nhận ra địa điểm, thời gian hay tham số cần thiết: trợ lý hỏi lại; câu ngoài phạm vi được trả lời bằng hướng dẫn chức năng.<br>
    3.2 Mô hình ngôn ngữ không khả dụng: hệ thống vẫn có thể xử lý các câu nhận diện được bằng luật; phạm vi hiểu câu hỏi bị giới hạn.<br>
    4.1 Không có số liệu hoặc không lấy được dữ liệu: thông báo chưa thể trả lời thay vì suy diễn số liệu.<br>
    5.1 Lịch sử quá thời hạn lưu: người dùng tạo hội thoại mới hoặc chọn hội thoại còn hiệu lực.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên web — đề xuất và chạy mô phỏng:</strong><br>
    1. Người dùng có quyền nghiên cứu hoặc quản trị mô tả tỉnh, thời lượng và tham số muốn điều chỉnh.<br>
    2. Hệ thống kiểm tra quyền và giới hạn rồi hiển thị thẻ thông số ở trạng thái chờ xác nhận; nếu thiếu hoặc sai thông tin thì yêu cầu bổ sung.<br>
    3. Người dùng chọn <strong>Hủy</strong> để kết thúc đề xuất, hoặc chọn <strong>Xác nhận</strong> để tạo kịch bản và chạy mô phỏng.<br>
    4. Hệ thống trả kết quả và phần giải thích khi phiên hoàn tất; nếu phiên còn chạy sau thời gian chờ thì khung trợ lý cung cấp mã phiên để người dùng theo dõi tại trang Mô phỏng trên website.<br>
    5. Nếu chưa có mô hình sẵn sàng hoặc thực thi thất bại, thẻ hiển thị trạng thái lỗi cùng lý do. Thẻ đã xác nhận hoặc hủy không được thực hiện lại.<br>
    6. Người dùng cũng có thể yêu cầu giải thích một phiên mô phỏng được phép truy cập mà không tạo phiên mới.
  </td></tr>
</table>

**Bảng 2.27: Kịch bản use case trao đổi với trợ lý thời tiết (trên ứng dụng di động)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Trao đổi với trợ lý thời tiết — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập vào app; hội thoại và các phiên mô phỏng được truy cập phải thuộc phạm vi được phép.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>App hiển thị câu hỏi, phản hồi và lịch sử hội thoại; thẻ đề xuất mô phỏng chỉ được thực thi khi người dùng chọn Xác nhận.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Người dùng mở Tài khoản → Trợ lý thời tiết.<br>
    2. App tải danh sách và mở hội thoại đầu tiên; nếu chưa có thì hiển thị gợi ý bắt đầu.<br>
    3. Người dùng chọn hội thoại khác hoặc tạo mới.<br>
    4. Người dùng nhập câu hỏi hoặc chọn gợi ý rồi gửi; app tạo hội thoại mới ở lần gửi đầu tiên.<br>
    5. App hiển thị câu hỏi tạm, trạng thái đang trả lời và gửi câu hỏi cùng ngôn ngữ đã chọn.<br>
    6. App thay tin nhắn tạm bằng câu hỏi, phản hồi đã lưu và cập nhật danh sách hội thoại.<br>
    7. Nếu có đề xuất mô phỏng chờ xử lý, app hiển thị thông số cùng nút Xác nhận và Hủy.<br>
    8. Người dùng xác nhận hoặc hủy; app gửi thao tác, cập nhật thẻ và ẩn hai nút khi thẻ hết trạng thái chờ.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên app:</strong><br>
    1. Không tải được hội thoại hoặc tin nhắn: app hiển thị lỗi và cho thử lại hoặc chọn lại.<br>
    2. Nội dung rỗng: nút gửi không khả dụng; ô nhập giới hạn hai nghìn ký tự.<br>
    3. Gửi thất bại: app bỏ câu hỏi tạm, hiển thị lỗi và phục hồi nội dung vào ô nhập nếu người dùng chưa nhập nội dung khác.<br>
    4. Xác nhận/hủy đề xuất thất bại: app hiển thị lỗi thao tác; trong khi đang gửi thao tác thì khóa các nút của thẻ đang xử lý.<br>
    5. Không thể làm mới phiên: app chuyển về Đăng nhập.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên app:</strong><br>
    1. Người dùng mở bảng lịch sử để chọn hoặc xóa hội thoại. Xóa hội thoại đang mở thì app mở hội thoại còn lại nếu có, nếu không thì trở về trạng thái hội thoại mới. Người dùng có quyền nghiên cứu hoặc quản trị có thể yêu cầu đề xuất mô phỏng; backend kiểm tra quyền và mô hình khi xác nhận.
  </td></tr>
</table>

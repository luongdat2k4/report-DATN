### 2.13. Trao đổi với trợ lý thời tiết

Chức năng này cho phép người dùng đã đăng nhập trao đổi bằng ngôn ngữ tự nhiên để tra cứu thời tiết, dự báo, chất lượng không khí, cảnh báo, bão và lũ. Trợ lý trả lời dựa trên dữ liệu từ các dịch vụ nghiệp vụ, ghi nhớ ngữ cảnh để hỗ trợ câu hỏi tiếp nối và yêu cầu bổ sung khi thiếu thông tin. Người dùng có thể tạo, xem lại và xóa hội thoại của mình trong thời hạn lưu bảy ngày. Với tài khoản có quyền nghiên cứu hoặc quản trị, trợ lý còn hỗ trợ đề xuất kịch bản mô phỏng theo tỉnh và giải thích kết quả; việc tạo và chạy mô phỏng chỉ được thực hiện sau khi người dùng xác nhận thông số.

Module dùng chung nghiệp vụ và dịch vụ xử lý cho hai nền tảng. Phần mô tả tổng quát nêu các khả năng của hệ thống; bảng đầu trình bày kịch bản trên web, còn kịch bản và phạm vi ứng dụng di động được đặc tả riêng ở cuối mục theo mã nguồn hiện tại.

**Bảng 16: Kịch bản use case trao đổi với trợ lý thời tiết (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Trao đổi với trợ lý thời tiết</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập; chạy mô phỏng yêu cầu vai trò nghiên cứu hoặc quản trị</td></tr>
  <tr><td><strong>Kênh giao diện của module</strong></td><td>Web và ứng dụng di động; app có màn hình trợ lý riêng mở từ Tài khoản</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Phiên đăng nhập hợp lệ; nếu mở hội thoại đã có thì hội thoại phải thuộc người dùng hiện tại; tạo hội thoại mới gắn chủ sở hữu với tài khoản đang đăng nhập. Các dịch vụ dữ liệu tương ứng phải khả dụng khi xử lý câu hỏi cần tra cứu</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không cho truy cập hội thoại của người khác; không tự chạy mô phỏng khi chưa xác nhận; không tự tạo số liệu thời tiết khi thiếu dữ liệu nguồn</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Câu hỏi và phản hồi được lưu vào hội thoại; câu trả lời phù hợp địa điểm, thời gian và dữ liệu nguồn; ngữ cảnh được cập nhật để hỗ trợ lượt hỏi tiếp theo</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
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

**Kịch bản trên ứng dụng di động**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Trao đổi với trợ lý thời tiết — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng đã đăng nhập</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập vào app; hội thoại và các phiên mô phỏng được truy cập phải thuộc phạm vi được phép.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>App hiển thị câu hỏi, phản hồi và lịch sử hội thoại; thẻ đề xuất mô phỏng chỉ được thực thi khi người dùng chọn Xác nhận.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Người dùng mở Tài khoản → Trợ lý thời tiết.<br>
    2. App tải danh sách hội thoại và tự mở tin nhắn của hội thoại đầu tiên nếu có; nếu chưa có thì hiển thị phần gợi ý bắt đầu.<br>
    3. Người dùng chọn hội thoại khác trong bảng lịch sử hoặc chọn tạo hội thoại mới.<br>
    4. Người dùng nhập câu hỏi hoặc chọn gợi ý, sau đó gửi; nếu đang ở hội thoại mới, app tạo hội thoại ở lần gửi đầu tiên.<br>
    5. App hiển thị tạm câu hỏi và trạng thái đang trả lời, gửi nội dung cùng ngôn ngữ đang chọn tới hệ thống.<br>
    6. Khi có kết quả, app thay tin nhắn tạm bằng câu hỏi và phản hồi đã lưu; cập nhật danh sách hội thoại.<br>
    7. Nếu phản hồi có đề xuất mô phỏng chờ xử lý, app hiển thị thẻ thông số với nút Xác nhận và Hủy.<br>
    8. Người dùng chọn một trong hai; app gửi thao tác và thay thẻ bằng phản hồi cập nhật. Khi thẻ không còn chờ xử lý, các nút xác nhận/hủy không còn hiển thị.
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

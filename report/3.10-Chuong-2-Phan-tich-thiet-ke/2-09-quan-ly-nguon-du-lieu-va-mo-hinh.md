### 2.9. Quản lý nguồn dữ liệu và phiên bản mô hình AI

Chức năng này cho phép người dùng có vai trò quản trị quản lý nguồn dữ liệu và phiên bản mô hình AI. Người dùng có thể cập nhật nguồn, yêu cầu đồng bộ, thay đổi trạng thái mô hình và kiểm tra khả năng phục vụ của máy chủ suy luận.

Kịch bản trên web và ứng dụng di động lần lượt được trình bày trong Bảng 20 và Bảng 21.

**Bảng 20: Kịch bản use case quản lý nguồn dữ liệu và phiên bản mô hình AI (trên web)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý nguồn dữ liệu và phiên bản mô hình AI (trên web)</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng có vai trò quản trị</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập với vai trò quản trị; tài khoản còn hiệu lực và chưa bị gỡ quyền</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không cho xóa nguồn đang có tác vụ chạy hoặc đã phát sinh lượt thu thập; không cho đổi đường dẫn gói mô hình của phiên bản đang triển khai; mọi thay đổi đều được ghi nhật ký</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Thông tin nguồn và trạng thái quản lý phiên bản được lưu đúng. Hệ thống yêu cầu máy chủ suy luận nạp lại mô hình và cung cấp trạng thái nạp thực tế để đối chiếu; chỉ khi mô hình đã nạp và máy chủ khả dụng thì nghiệp vụ mô phỏng mới được phép chạy</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên web:</strong><br>
    1. Người dùng mở trang <strong>Dữ liệu</strong> trên website và chọn phần <strong>Nguồn dữ liệu</strong>.<br>
    2. Trang web hiển thị danh sách nguồn cùng loại dữ liệu, trạng thái và các thao tác quản lý.<br>
    3. Người dùng chọn <strong>Thêm</strong> hoặc <strong>Sửa</strong>, nhập thông tin nguồn rồi chọn <strong>Lưu</strong>.<br>
    4. Hệ thống cập nhật danh sách và xác nhận nguồn đã được lưu.<br>
    5. Người dùng có thể đổi trạng thái nguồn hoặc chọn đồng bộ ngay trên nguồn hỗ trợ thao tác này.<br>
    6. Người dùng chuyển sang phần <strong>Mô hình AI</strong> để xem các phiên bản và trạng thái hiện tại.<br>
    7. Người dùng thêm phiên bản mô hình mới với thông tin gói mô hình và chỉ số đánh giá.<br>
    8. Người dùng chuyển trạng thái phiên bản từ nháp sang thử nghiệm rồi triển khai.<br>
    9. Trang web hiển thị trạng thái triển khai và danh sách mô hình thực tế đã được nạp để người dùng có vai trò quản trị đối chiếu.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên web:</strong><br>
    3.1 Mã nguồn trùng, sai định dạng hoặc thiếu thông tin: giao diện web đánh dấu trường cần sửa và không lưu.<br>
    5.1 Nguồn không hỗ trợ đồng bộ ngay hoặc đồng bộ thất bại: giao diện web thông báo trạng thái để người dùng có vai trò quản trị thử lại.<br>
    7.1 Tên và số phiên bản mô hình đã tồn tại: giao diện web yêu cầu chọn định danh khác.<br>
    9.1 Không yêu cầu được máy chủ suy luận nạp lại hoặc mô hình chưa nạp thành công: trạng thái quản lý đã lưu không tự hoàn tác; hệ thống cung cấp tình trạng thực tế để người dùng có vai trò quản trị đối chiếu. Nhãn triển khai trong danh mục không đồng nghĩa mô hình đã sẵn sàng chạy.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên web:</strong><br>
    1. Người dùng chọn xóa một nguồn không còn dùng. Hệ thống yêu cầu xác nhận; nếu nguồn còn ràng buộc với tác vụ hoặc dữ liệu đã thu thập, giao diện web thông báo không thể xóa và gợi ý tạm ngừng nguồn.
  </td></tr>
</table>

**Bảng 21: Kịch bản use case quản lý nguồn dữ liệu và phiên bản mô hình AI (trên ứng dụng di động)**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý nguồn dữ liệu và phiên bản mô hình AI — ứng dụng di động</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng có quyền nghiên cứu hoặc quản trị; thao tác quản lý cần người dùng có vai trò quản trị</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng có quyền nghiên cứu hoặc quản trị để mở Dữ liệu &amp; AI; các thao tác thêm, sửa, đổi trạng thái và xóa yêu cầu ADMIN.</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Danh sách nguồn, phiên bản mô hình và trạng thái máy chủ suy luận được cập nhật sau thao tác thành công.</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính trên app:</strong><br>
    1. Người dùng mở Dữ liệu &amp; AI rồi chọn thẻ Nguồn hoặc Model AI.<br>
    2. App tải danh sách tài nguyên; thẻ Model AI tải thêm trạng thái máy chủ suy luận.<br>
    3. Người dùng có vai trò quản trị chọn thêm hoặc sửa nguồn; app mở biểu mẫu dạng bảng trượt, gửi thông tin khi lưu và tải lại danh sách sau thành công.<br>
    4. Người dùng có vai trò quản trị bật hoặc tạm dừng nguồn, đồng bộ ngay với nguồn hỗ trợ; tạm dừng cần xác nhận. Khi nguồn đáp ứng điều kiện xóa trên giao diện, người dùng có vai trò quản trị có thể xác nhận xóa.<br>
    5. Tại Model AI, người dùng có vai trò quản trị thêm hoặc sửa phiên bản qua biểu mẫu; người dùng có thể mở bảng chi tiết để xem thông tin mô hình.<br>
    6. Người dùng có vai trò quản trị chọn chuyển trạng thái thử nghiệm, triển khai hoặc ngừng sử dụng và xác nhận thao tác.<br>
    7. App tải lại danh sách và trạng thái engine để đối chiếu phiên bản quản lý với mô hình thực tế đã nạp.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ trên app:</strong><br>
    1. Tải danh sách thất bại: app hiển thị lỗi và cho thử lại.<br>
    2. Tải trạng thái engine thất bại: app hiển thị lỗi riêng của engine; không tự kết luận mô hình đã sẵn sàng từ nhãn triển khai.<br>
    3. Thông tin không hợp lệ hoặc backend từ chối lưu, đổi trạng thái, đồng bộ hay xóa: app hiển thị thông báo lỗi và không báo thành công.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế trên app:</strong><br>
    1. Tài khoản nghiên cứu được xem danh sách và chi tiết nhưng không có các nút thay đổi dành cho người dùng có vai trò quản trị. Người dùng có vai trò quản trị có thể xóa phiên bản ở trạng thái nháp hoặc ngừng sử dụng sau khi xác nhận, nếu backend chấp nhận.
  </td></tr>
</table>

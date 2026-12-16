### 2.9. Quản lý nguồn dữ liệu và phiên bản mô hình AI

Chức năng này cho phép người dùng có vai trò quản trị quản lý nguồn dữ liệu và phiên bản mô hình AI. Người dùng có thể cập nhật nguồn, yêu cầu đồng bộ, thay đổi trạng thái mô hình và kiểm tra khả năng phục vụ của máy chủ suy luận.

Kịch bản chung cho chức năng được trình bày trong Bảng 2.10.

**Bảng 2.10: Kịch bản use case quản lý nguồn dữ liệu và phiên bản mô hình AI**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý nguồn dữ liệu và phiên bản mô hình AI</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Người dùng có vai trò quản trị; người nghiên cứu đối với thao tác xem được cho phép</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập và tài khoản còn hiệu lực; thao tác quản lý yêu cầu quyền quản trị.</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không cho xóa nguồn đang có tác vụ chạy hoặc đã phát sinh lượt thu thập; không cho đổi đường dẫn gói mô hình của phiên bản đang triển khai; mọi thay đổi đều được ghi nhật ký</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Thông tin nguồn và trạng thái quản lý phiên bản được lưu đúng. Hệ thống yêu cầu máy chủ suy luận nạp lại mô hình và cung cấp trạng thái nạp thực tế để đối chiếu; chỉ khi mô hình đã nạp và máy chủ khả dụng thì nghiệp vụ mô phỏng mới được phép chạy</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Người dùng mở <strong>Dữ liệu</strong> → <strong>Nguồn dữ liệu</strong>.<br>
    2. Giao diện hiển thị danh sách nguồn cùng loại dữ liệu, trạng thái và các thao tác quản lý.<br>
    3. Người dùng chọn <strong>Thêm</strong> hoặc <strong>Sửa</strong>, nhập thông tin nguồn rồi chọn <strong>Lưu</strong>.<br>
    4. Hệ thống cập nhật danh sách và xác nhận nguồn đã được lưu.<br>
    5. Người dùng có thể đổi trạng thái nguồn hoặc chọn đồng bộ ngay trên nguồn hỗ trợ thao tác này.<br>
    6. Người dùng chuyển sang phần <strong>Mô hình AI</strong> để xem các phiên bản và trạng thái hiện tại.<br>
    7. Người dùng thêm phiên bản mô hình mới với thông tin gói mô hình và chỉ số đánh giá.<br>
    8. Người dùng chuyển trạng thái phiên bản từ nháp sang thử nghiệm rồi triển khai.<br>
    9. Giao diện hiển thị trạng thái triển khai và mô hình thực tế đã nạp để quản trị viên đối chiếu.<br>
    Người dùng có quyền xem mở danh sách và chi tiết; quản trị viên có thể thêm, sửa, đổi trạng thái, đồng bộ hoặc xóa tài nguyên đủ điều kiện sau khi xác nhận.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Mã nguồn trùng, sai định dạng hoặc thiếu thông tin: giao diện đánh dấu trường cần sửa và không lưu.<br>
    5.1 Nguồn không hỗ trợ đồng bộ ngay hoặc đồng bộ thất bại: giao diện thông báo trạng thái để người dùng có vai trò quản trị thử lại.<br>
    7.1 Tên và số phiên bản mô hình đã tồn tại: giao diện yêu cầu chọn định danh khác.<br>
    9.1 Không yêu cầu được máy chủ suy luận nạp lại hoặc mô hình chưa nạp thành công: trạng thái quản lý đã lưu không tự hoàn tác; hệ thống cung cấp tình trạng thực tế để người dùng có vai trò quản trị đối chiếu. Nhãn triển khai trong danh mục không đồng nghĩa mô hình đã sẵn sàng chạy.<br>
    Nếu không lấy được trạng thái engine, hiển thị lỗi riêng và không kết luận mô hình sẵn sàng chỉ từ nhãn triển khai.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    1. Người dùng chọn xóa một nguồn không còn dùng. Hệ thống yêu cầu xác nhận; nếu nguồn còn ràng buộc với tác vụ hoặc dữ liệu đã thu thập, giao diện thông báo không thể xóa và gợi ý tạm ngừng nguồn.<br>
    Tài khoản nghiên cứu được xem tài nguyên theo quyền; quản trị viên có thể xóa phiên bản nháp hoặc ngừng sử dụng nếu backend chấp nhận.
  </td></tr>
</table>

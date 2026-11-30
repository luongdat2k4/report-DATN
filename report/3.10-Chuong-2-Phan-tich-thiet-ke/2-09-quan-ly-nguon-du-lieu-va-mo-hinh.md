### 2.9. Quản lý nguồn dữ liệu và phiên bản mô hình AI

Chức năng này dành cho quản trị viên, gồm hai nhóm quản lý có cùng bản chất là cấu hình tài nguyên hệ thống. Nhóm thứ nhất quản lý danh mục nguồn dữ liệu: mỗi nguồn có mã, tên, loại dữ liệu, phương thức kết nối, địa chỉ điểm cuối, phạm vi phủ và trạng thái hoạt động; quản trị viên có thể thêm, sửa thông tin, tạm ngừng hoặc kích hoạt lại nguồn và yêu cầu đồng bộ ngay đối với nguồn có hỗ trợ. Nhóm thứ hai quản lý vòng đời phiên bản mô hình AI: mỗi phiên bản có tên, số phiên bản, mục đích sử dụng, khung tính toán, đường dẫn gói mô hình, bộ chỉ số đánh giá và trạng thái; quản trị viên chuyển phiên bản qua bốn trạng thái nháp, thử nghiệm, triển khai và ngừng sử dụng. Khi một phiên bản được triển khai, hệ thống yêu cầu máy chủ suy luận nạp lại mô hình và hiển thị trạng thái nạp thực tế để quản trị viên đối chiếu.

**Bảng 12: Kịch bản use case quản lý nguồn dữ liệu và phiên bản mô hình AI**

<table border="1" cellspacing="0" cellpadding="6" width="100%">
  <tr><td><strong>Tên use case</strong></td><td>Quản lý nguồn dữ liệu và phiên bản mô hình AI</td></tr>
  <tr><td><strong>Tác nhân chính</strong></td><td>Quản trị viên</td></tr>
  <tr><td><strong>Kênh giao diện</strong></td><td>Web</td></tr>
  <tr><td><strong>Điều kiện</strong></td><td>Người dùng đã đăng nhập với vai trò quản trị; tài khoản còn hiệu lực và chưa bị gỡ quyền</td></tr>
  <tr><td><strong>Đảm bảo tối thiểu</strong></td><td>Không cho xóa nguồn đang có tác vụ chạy hoặc đã phát sinh lượt thu thập; không cho đổi đường dẫn gói mô hình của phiên bản đang triển khai; mọi thay đổi đều được ghi nhật ký</td></tr>
  <tr><td><strong>Đảm bảo thành công</strong></td><td>Thông tin nguồn và trạng thái quản lý phiên bản được lưu đúng. Hệ thống yêu cầu máy chủ suy luận nạp lại mô hình và cung cấp trạng thái nạp thực tế để đối chiếu; chỉ khi mô hình đã nạp và máy chủ khả dụng thì nghiệp vụ mô phỏng mới được phép chạy</td></tr>
  <tr><td colspan="2"><strong>Chuỗi sự kiện chính:</strong><br>
    1. Quản trị viên mở mục <strong>Dữ liệu</strong> và chọn phần <strong>Nguồn dữ liệu</strong>.<br>
    2. Hệ thống hiển thị danh sách nguồn cùng loại dữ liệu, trạng thái và các thao tác quản lý.<br>
    3. Quản trị viên chọn <strong>Thêm</strong> hoặc <strong>Sửa</strong>, nhập thông tin nguồn rồi chọn <strong>Lưu</strong>.<br>
    4. Hệ thống cập nhật danh sách và xác nhận nguồn đã được lưu.<br>
    5. Quản trị viên có thể đổi trạng thái nguồn hoặc chọn đồng bộ ngay trên nguồn hỗ trợ thao tác này.<br>
    6. Quản trị viên chuyển sang phần <strong>Mô hình AI</strong> để xem các phiên bản và trạng thái hiện tại.<br>
    7. Quản trị viên thêm phiên bản mô hình mới với thông tin gói mô hình và chỉ số đánh giá.<br>
    8. Quản trị viên chuyển trạng thái phiên bản từ nháp sang thử nghiệm rồi triển khai.<br>
    9. Hệ thống hiển thị trạng thái triển khai và danh sách mô hình thực tế đã được nạp để quản trị viên đối chiếu.
  </td></tr>
  <tr><td colspan="2"><strong>Ngoại lệ:</strong><br>
    3.1 Mã nguồn trùng, sai định dạng hoặc thiếu thông tin: giao diện đánh dấu trường cần sửa và không lưu.<br>
    5.1 Nguồn không hỗ trợ đồng bộ ngay hoặc đồng bộ thất bại: giao diện thông báo trạng thái để quản trị viên thử lại.<br>
    7.1 Tên và số phiên bản mô hình đã tồn tại: giao diện yêu cầu chọn định danh khác.<br>
    9.1 Không yêu cầu được máy chủ suy luận nạp lại hoặc mô hình chưa nạp thành công: trạng thái quản lý đã lưu không tự hoàn tác; hệ thống cung cấp tình trạng thực tế để quản trị viên đối chiếu. Nhãn triển khai trong danh mục không đồng nghĩa mô hình đã sẵn sàng chạy.
  </td></tr>
  <tr><td colspan="2"><strong>Luồng thay thế:</strong><br>
    Quản trị viên chọn xóa một nguồn không còn dùng. Hệ thống yêu cầu xác nhận; nếu nguồn còn ràng buộc với tác vụ hoặc dữ liệu đã thu thập, giao diện thông báo không thể xóa và gợi ý tạm ngừng nguồn.
  </td></tr>
</table>

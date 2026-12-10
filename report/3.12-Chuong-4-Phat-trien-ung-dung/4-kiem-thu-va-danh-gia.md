## 4.4. Kiểm thử và đánh giá

### 4.4.1. Phạm vi và cách kiểm thử

Kiểm thử tập trung vào chức năng chính, dữ liệu không hợp lệ, phân quyền và kết nối giữa giao diện với backend. Dữ liệu dùng chung cần được kiểm tra trên cả web và app, chẳng hạn cập nhật hồ sơ hoặc trạng thái đọc thông báo.

Backend có kiểm thử đơn vị và tích hợp cho một số nhóm nghiệp vụ. App đã xây dựng kịch bản cho cảnh báo và thao tác bản đồ. Kết quả dưới đây phân biệt các ca đã có báo cáo với những luồng còn cần xác nhận; việc xây dựng kịch bản hoặc đóng gói ứng dụng chưa đủ xác nhận toàn bộ chức năng.

### 4.4.2. Kết quả kiểm thử đã ghi nhận

Bảng 36 tổng hợp các báo cáo kiểm thử backend đã lưu. Đây là kết quả lịch sử của các bộ kiểm thử tương ứng, chưa phải lần chạy lại toàn bộ phiên bản hiện tại.

**Bảng 36: Tổng hợp kết quả kiểm thử backend đã ghi nhận**

| Nhóm kiểm thử | Số bộ | Số ca | Không đạt | Lỗi thực thi | Bỏ qua |
|---|---:|---:|---:|---:|---:|
| Cổng vào và xác thực yêu cầu | 2 | 10 | 0 | 0 | 0 |
| Bộ nhớ đệm | 1 | 9 | 0 | 0 | 0 |
| Bản đồ, địa lý, cảnh báo và thông báo | 20 | 167 | 0 | 0 | 0 |
| **Tổng** | **23** | **186** | **0** | **0** | **0** |

Trong 186 ca có 41 ca luật cảnh báo, 9 ca truy vấn cảnh báo và 9 ca nghiệp vụ thông báo. Các báo cáo không ghi nhận lỗi, nhưng kết quả chỉ phản ánh phạm vi đã kiểm tra với dữ liệu kiểm soát. Các luồng tài khoản, dự báo, mô phỏng, dữ liệu và trợ lý chưa có kết quả thực thi được xác nhận trong tập tổng hợp này.

### 4.4.3. Tổng hợp kịch bản chức năng và tích hợp

Bảng 37 tóm tắt mức xác nhận của các nhóm chức năng. Trạng thái cần xác nhận thể hiện còn thiếu bằng chứng chạy, không đồng nghĩa chức năng đã thất bại.

**Bảng 37: Kịch bản kiểm thử tiêu biểu và mức xác nhận**

| Nhóm chức năng | Nội dung kiểm tra | Kết quả và mức xác nhận |
|---|---|---|
| Tài khoản và phân quyền | Đăng ký, đăng nhập, phiên và quyền truy cập | 10 ca cổng vào không ghi nhận lỗi; luồng tài khoản và quản trị cần xác nhận |
| Bản đồ, dự báo và cảnh báo | Tra cứu, đổi lớp/vị trí, lọc cảnh báo và lỗi nguồn | Có kết quả backend về địa lý, cảnh báo; luồng giao diện và dự báo cần xác nhận |
| Mô phỏng | Tạo phiên, nạp mô hình, chạy, lưu và đánh giá | Cần kiểm thử tích hợp với gói mô hình thực tế và các tình huống lỗi |
| Dữ liệu và Excel | Lọc, xuất, tải và đối chiếu tệp | Cần xác nhận dữ liệu, đơn vị và quyền tải |
| Trợ lý | Hỏi đáp, thiếu ngữ cảnh, xác nhận/hủy mô phỏng | Cần kiểm thử với dịch vụ suy luận và dữ liệu thực tế |
| Thông báo và đồng bộ | Đọc/ẩn thông báo, cập nhật chéo web và app | 9 ca nghiệp vụ thông báo không ghi nhận lỗi; giao diện và đồng bộ cần xác nhận |
| Thông báo đẩy | Đăng ký thiết bị, nhận khi chạy nền | Backend đã hỗ trợ; app chưa hoàn thành luồng tiếp nhận |

Kiểm thử bổ sung cần ưu tiên luồng mô phỏng từ tạo kịch bản đến mở lại kết quả, sau đó là xuất tệp, trợ lý và đồng bộ giữa hai nền tảng. Mỗi lần chạy cần lưu phiên bản, môi trường, dữ liệu và kết quả thực tế để đối chiếu.

### 4.4.4. Mức độ hoàn thành và hạn chế

Web đã phát triển các nhóm chức năng từ tra cứu thời tiết đến mô phỏng và quản trị. App có tài khoản, bản đồ, dự báo, cảnh báo, Dữ liệu & AI, hội thoại và hộp thông báo. Các hạn chế chính gồm:

- App chưa có màn hình tạo kịch bản, phân tích kết quả và quản trị người dùng tương đương web; quản lý địa điểm yêu thích còn hạn chế.
- Đơn vị và ngôn ngữ trên app chưa đồng bộ với web; đăng ký chưa có bước xác minh quyền sở hữu email.
- Mô phỏng và xuất tệp chạy trong tiến trình máy chủ; phục hồi tác vụ và lưu trữ tệp khi triển khai nhiều máy cần hoàn thiện.
- Khả năng cung cấp dữ liệu và suy luận phụ thuộc nguồn ngoài, gói mô hình; trợ lý và tiếp nhận thông báo đẩy trên app cần kiểm thử, hoàn thiện thêm.

Chưa có kết quả đo tải, độ trễ và thời gian suy luận trong điều kiện xác định. Vì vậy, đánh giá hiện tập trung vào phạm vi đã phát triển và các ca có báo cáo, chưa kết luận định lượng về hiệu năng toàn hệ thống.

<!-- GHI CHÚ BIÊN TẬP, KHÔNG ĐƯA VÀO BẢN IN:
Số liệu 23 bộ/186 ca được giữ từ 23 báo cáo Surefire trong bản thảo ngày 01/12/2026. Cần đối chiếu báo cáo gốc, bổ sung phiên bản, thời điểm và môi trường trước khi nghiệm thu; chỉ đổi trạng thái kiểm thử khi có bằng chứng thực thi.
-->

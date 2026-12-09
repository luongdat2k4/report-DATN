## 4.4. Kiểm thử và đánh giá

### 4.4.1. Phạm vi và cách kiểm thử

Kiểm thử tập trung vào thao tác chính, phản hồi khi dữ liệu không hợp lệ, quyền truy cập và sự phối hợp giữa giao diện với backend. Với dữ liệu dùng chung, cần kiểm tra cùng tài khoản trên web và app, chẳng hạn sửa hồ sơ hoặc đánh dấu thông báo đã đọc rồi tải lại ở nền tảng còn lại. Các khác biệt về tính năng được đánh giá theo đúng phạm vi hỗ trợ của từng giao diện.

Backend đã có kiểm thử đơn vị cho luật cảnh báo, thời gian, đơn vị và các phép tính; kiểm thử tích hợp kiểm tra yêu cầu, phản hồi và thay đổi dữ liệu với nguồn kiểm soát. App đã xây dựng kịch bản cho lọc/nhóm cảnh báo, vị trí biểu tượng và thao tác bản đồ trên màn hình nhỏ. Việc xây dựng kịch bản và việc chạy thành công được ghi nhận riêng; kết quả đóng gói ứng dụng chưa đủ xác nhận toàn bộ luồng sử dụng.

Mỗi lần kiểm thử bổ sung cần lưu phiên bản, môi trường chạy, dữ liệu và kết quả thực tế. Với đăng nhập liên kết, nguồn ngoài, suy luận hoặc chia sẻ tệp, cần kiểm tra trong điều kiện có cấu hình và dịch vụ tương ứng. Các kết quả chưa có bằng chứng thực thi được giữ ở trạng thái cần xác nhận.

### 4.4.2. Kết quả kiểm thử đã ghi nhận

Bảng 39 tổng hợp số liệu từ các báo cáo kiểm thử backend đã lưu. Đây là kết quả lịch sử của những bộ kiểm thử tương ứng, chưa đại diện cho một lần chạy lại toàn bộ phiên bản hiện tại.

**Bảng 39: Tổng hợp kết quả kiểm thử backend đã ghi nhận**

| Nhóm kiểm thử | Số bộ | Số ca | Không đạt | Lỗi thực thi | Bỏ qua |
|---|---:|---:|---:|---:|---:|
| Cổng vào và xác thực yêu cầu | 2 | 10 | 0 | 0 | 0 |
| Bộ nhớ đệm | 1 | 9 | 0 | 0 | 0 |
| Bản đồ, địa lý, cảnh báo và thông báo | 20 | 167 | 0 | 0 | 0 |
| **Tổng** | **23** | **186** | **0** | **0** | **0** |

Trong tập báo cáo này có 41 ca kiểm tra luật cảnh báo, 9 ca truy vấn cảnh báo và 9 ca nghiệp vụ thông báo. Các ca không ghi nhận lỗi trong lần chạy tương ứng. Kết quả phản ánh những nhánh xử lý đã được kiểm tra với dữ liệu kiểm soát; chưa chứng minh độ đúng của mọi giao diện hoặc chất lượng dự báo khí tượng.

Một báo cáo cổng vào ghi nhận Windows 11 và Java 21.0.11, trong khi mức ngôn ngữ backend khai báo là Java 17. Thông tin này chỉ mô tả môi trường của báo cáo đó, chưa đủ xác định cấu hình, thời điểm và phiên bản của tất cả các lần chạy. Các nhóm xác thực tài khoản, dự báo, mô phỏng, dữ liệu và trợ lý chưa có kết quả thực thi được xác nhận trong tập tổng hợp này.

### 4.4.3. Tổng hợp kịch bản chức năng và tích hợp

Bảng 40 giữ các kịch bản đại diện và mức xác nhận hiện có. “Cần xác nhận” biểu thị còn thiếu kết quả chạy, không đồng nghĩa chức năng đã thất bại. Bộ kịch bản chi tiết có thể được lưu riêng cùng bằng chứng thực hiện để tránh kéo dài phần trình bày.

**Bảng 40: Kịch bản kiểm thử tiêu biểu và mức xác nhận**

| Nhóm chức năng | Nền tảng | Kịch bản | Kết quả mong đợi | Kết quả thực tế | Đánh giá |
|---|---|---|---|---|---|
| Tài khoản | Web/app | Đăng ký hợp lệ/trùng email; đăng nhập sai; làm mới phiên | Tạo đúng tài khoản, báo lỗi phù hợp, chỉ cấp phiên hợp lệ | Chưa có kết quả chạy được xác nhận | Cần xác nhận |
| Quyền truy cập | Backend | Thiếu, sai hoặc hết hạn token trên tuyến bảo vệ | Từ chối hoặc chuyển yêu cầu đúng quy tắc | 10 ca cổng vào không ghi nhận lỗi | Đạt trong các ca đã lưu |
| Bản đồ và cảnh báo | Backend | Tra cứu địa giới, luật ngưỡng và khoảng hiệu lực | Đúng vùng, mức độ và thời gian | Có kết quả dịch vụ; 41 ca luật và 9 ca truy vấn cảnh báo không ghi nhận lỗi | Đạt trong phạm vi đã kiểm tra |
| Bản đồ và dự báo | Web/app | Đổi lớp/vị trí liên tục, thiếu dữ liệu, nguồn ngoài lỗi | Không hiển thị nhầm phản hồi; thể hiện rỗng, cũ hoặc lỗi phù hợp | Chưa có kết quả luồng giao diện được xác nhận | Cần xác nhận |
| Mô phỏng đầu cuối | Web/backend/AI engine | Tạo kịch bản, nạp mô hình, chạy, lưu và mở lại kết quả | Phiên chuyển đúng trạng thái, kết quả khớp cấu hình | Chưa xác nhận luồng với gói mô hình thực tế | Cần kiểm thử tích hợp |
| Lỗi và đánh giá mô phỏng | Backend/web | Thiếu mô hình, engine lỗi, thiếu mẫu lịch sử hoặc mẫu ở tương lai | Từ chối/báo lỗi đúng; chỉ đánh giá cặp hợp lệ | Đã có xử lý, chưa có kết quả thực thi được xác nhận | Cần xác nhận |
| Dữ liệu và Excel | Web/app | Lọc dữ liệu, tạo tác vụ, tải và đối chiếu tệp | Tệp khớp bộ lọc, đơn vị, giới hạn và quyền | Chưa có tệp cùng kết quả đối chiếu được xác nhận | Cần xác nhận |
| Quản trị | Web/backend | Tự khóa, đổi vai trò, gỡ quyền khi phiên còn hạn | Chặn thao tác không hợp lệ, kiểm tra quyền hiện hành | Chưa có kết quả thực thi được xác nhận | Cần xác nhận |
| Trợ lý | Web/app | Thiếu địa điểm, mô hình ngôn ngữ lỗi, xác nhận/hủy mô phỏng | Hỏi bổ sung/dùng mẫu; chỉ chạy khi đủ quyền và xác nhận | Chưa xác nhận suy luận thật và xác nhận đồng thời | Cần kiểm thử tích hợp |
| Hộp thông báo | Backend/web/app | Đọc, ẩn và kiểm tra người nhận | Chỉ thay đổi dữ liệu của tài khoản hiện tại | 9 ca nghiệp vụ không ghi nhận lỗi; giao diện chưa xác nhận | Đạt ở cấp dịch vụ đã kiểm tra |
| Dữ liệu dùng chung | Web ↔ app | Sửa hồ sơ, đọc thông báo rồi tải lại ở nền tảng kia | Nhận đúng thay đổi theo tài khoản | Chưa có kết quả chạy chéo được xác nhận | Cần xác nhận |
| Thông báo đẩy | App | Đăng ký thiết bị và nhận khi chạy nền | Thiết bị nhận thông báo phù hợp | Backend hỗ trợ; app chưa hoàn thiện tiếp nhận | Chưa hoàn thành đầu cuối |

Kiểm thử tích hợp cần ưu tiên toàn bộ chuỗi mô phỏng, từ điều kiện sẵn sàng của engine đến mở lại kết quả đã lưu. Những tình huống xóa phiên đang chạy, gửi xác nhận đồng thời hoặc tiến trình máy chủ bị gián đoạn cần được thực hiện riêng để kiểm tra tính nhất quán. Với trợ lý, bộ câu hỏi cần bao gồm sai ngữ cảnh, số liệu đúng nhưng gắn nhầm chỉ số và tình huống nguồn dữ liệu không khả dụng.

### 4.4.4. Mức độ hoàn thành và hạn chế

Web đã phát triển phạm vi thao tác từ tra cứu thời tiết đến thiết lập mô phỏng, dữ liệu và quản trị. App đã có nhóm tài khoản, bản đồ, dự báo, cảnh báo, Dữ liệu & AI, hội thoại và hộp thông báo. Backend dùng chung giúp tập trung quy tắc xử lý và dữ liệu theo tài khoản. Tuy nhiên, việc có mã nguồn và giao diện chưa thay thế bằng chứng chạy; các luồng chưa được xác nhận cần tiếp tục kiểm chứng trước khi kết luận nghiệm thu.

Các hạn chế chính của phiên bản hiện tại gồm:

- **Phạm vi app:** chưa có trình tạo kịch bản, trang phân tích kết quả và quản trị người dùng tương đương web; quản lý địa điểm yêu thích chưa đầy đủ, dự báo chính còn ưu tiên GPS.
- **Tài khoản và đồng bộ:** đăng ký chưa xác minh quyền sở hữu email trước khi cấp phiên; phiên app lưu bằng cơ chế tùy chọn cục bộ. Đơn vị và ngôn ngữ app chưa đồng bộ với web, trong khi hồ sơ và cài đặt thông báo sử dụng backend chung.
- **Tác vụ và lưu trữ:** mô phỏng và xuất tệp thực thi trong tiến trình máy chủ; tự phục hồi sau gián đoạn chưa được xác nhận. Tệp xuất lưu theo cấu hình cục bộ, cần tổ chức lưu trữ phù hợp nếu triển khai nhiều máy.
- **Nguồn và mô hình:** khả năng cung cấp dữ liệu phụ thuộc nguồn cập nhật; khả năng suy luận phụ thuộc gói đã nạp. Chưa có đủ bằng chứng thực nghiệm để công bố chất lượng và tốc độ của toàn bộ luồng mô phỏng.
- **Trợ lý và thông báo:** cần đánh giá nhiều tình huống hỏi đáp, kiểm tra xác nhận đồng thời và hoàn thiện nhận thông báo đẩy trên app.

Chưa có kết quả đo tải, độ trễ, bộ nhớ, độ mượt bản đồ hoặc thời gian suy luận trong điều kiện thiết bị xác định. Vì vậy phần đánh giá hiện tập trung vào phạm vi đã phát triển và các ca kiểm thử có báo cáo, chưa đưa ra kết luận định lượng về hiệu năng toàn hệ thống.

<!-- GHI CHÚ BIÊN TẬP, KHÔNG ĐƯA VÀO BẢN IN:
Số liệu 23 bộ/186 ca được giữ từ tổng hợp 23 báo cáo Surefire có sẵn trong bản thảo ngày 01/12/2026, không phải kết quả chạy lại khi biên tập chương. Cần đối chiếu báo cáo gốc và bổ sung phiên bản, thời điểm, môi trường trước khi nghiệm thu. Không chuyển trạng thái cần xác nhận thành đạt khi chưa có bằng chứng thực thi.
-->

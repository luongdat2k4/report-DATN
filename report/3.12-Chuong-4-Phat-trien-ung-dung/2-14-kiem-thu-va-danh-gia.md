## 4.16. Kiểm thử và đánh giá kết quả

### 4.16.1. Phạm vi và phương pháp kiểm thử

Kiểm thử tập trung vào các thao tác chính của người dùng, phản hồi khi dữ liệu không hợp lệ và khả năng bảo vệ dữ liệu theo tài khoản. Đối với chức năng có trên cả web và app, nội dung đánh giá còn bao gồm sự nhất quán của hồ sơ, dự báo, thông báo và quyền truy cập. Những khác biệt về giao diện hoặc phạm vi hỗ trợ được đánh giá theo từng nền tảng.

Ở backend, kiểm thử đơn vị được xây dựng cho các luật cảnh báo, xử lý thời gian, đơn vị và các phép tính; kiểm thử tích hợp kiểm tra yêu cầu, phản hồi và thay đổi dữ liệu. Các ca sử dụng cơ sở dữ liệu tạm và nguồn dữ liệu kiểm soát để có thể tái hiện tình huống thành công, thiếu dữ liệu hoặc dịch vụ ngoài gặp lỗi. Kết quả của các ca này phản ánh xử lý trong điều kiện kiểm thử, chưa thay thế việc vận hành với nguồn dữ liệu thật.

Trên app, các tình huống kiểm thử đã xây dựng tập trung vào nhóm và lọc cảnh báo, tọa độ biểu tượng, menu sáu lớp bản đồ và thao tác trên màn hình hẹp khi tăng cỡ chữ. Đối với web, việc xây dựng bản ứng dụng và việc kiểm thử nghiệp vụ được phân biệt: đóng gói thành công chưa đủ xác nhận người dùng đã thực hiện được toàn bộ luồng chức năng.

Kết quả đã ghi nhận được tổng hợp riêng với những kịch bản chưa có kết quả thực thi. Các chức năng chưa được xác nhận không được tự động đánh giá là đạt chỉ vì đã hoàn thành phần phát triển.

### 4.16.2. Tổng hợp kết quả kiểm thử đã ghi nhận

Bảng 40 tổng hợp kết quả trong các báo cáo kiểm thử đã lưu của hệ thống. Phạm vi gồm cổng vào, dịch vụ bộ nhớ đệm và nhóm xử lý bản đồ, địa lý, cảnh báo, thông báo. Đây là kết quả đã được ghi nhận trước đó, chưa đại diện cho một lần kiểm thử lại toàn bộ phiên bản hiện tại.

**Bảng 40: Tổng hợp kết quả kiểm thử backend đã ghi nhận**

| Nhóm chức năng | Số bộ kiểm thử | Số ca | Không đạt | Lỗi thực thi | Bỏ qua | Phạm vi đánh giá |
|---|---:|---:|---:|---:|---:|---|
| Cổng vào và xác thực yêu cầu | 2 | 10 | 0 | 0 | 0 | Định tuyến và kiểm soát yêu cầu truy cập |
| Bộ nhớ đệm | 1 | 9 | 0 | 0 | 0 | Các tình huống đã kiểm tra của dịch vụ bộ nhớ đệm |
| Bản đồ, địa lý, cảnh báo và thông báo | 20 | 167 | 0 | 0 | 0 | Xử lý dữ liệu, quy tắc nghiệp vụ và phản hồi dịch vụ |
| Tổng | 23 | 186 | 0 | 0 | 0 | Các ca có kết quả đã lưu |

Trong tập kết quả này, các ca cảnh báo gồm 41 ca kiểm tra luật và 9 ca kiểm tra truy vấn; phần thông báo có 9 ca kiểm tra nghiệp vụ. Các ca đều không ghi nhận lỗi trong báo cáo tương ứng. Kết quả này cho thấy những nhánh xử lý được kiểm tra đã đáp ứng kỳ vọng với dữ liệu kiểm soát, chưa phải phép đo độ chính xác dự báo khí tượng.

Một báo cáo của nhóm cổng vào ghi nhận môi trường Windows 11 và Java 21.0.11. Thông tin môi trường này chỉ áp dụng cho lần chạy tương ứng. Các kết quả chưa đủ thông tin để xác định đầy đủ phiên bản triển khai, thời điểm và điều kiện của mọi lần chạy, nên chưa dùng để kết luận toàn hệ thống đã đạt nghiệm thu.

Các nhóm xác thực tài khoản, dự báo, mô phỏng, dữ liệu, trợ lý và xử lý AI đã có kịch bản kiểm thử nhưng chưa có kết quả thực thi tương ứng được xác nhận trong phần tổng hợp này. Kiểm thử giao diện web/app và đối chiếu cùng tài khoản giữa hai nền tảng cũng cần được bổ sung.

### 4.16.3. Đánh giá theo kịch bản chức năng

Bảng 41 tổng hợp kịch bản chính, kết quả mong đợi và mức xác nhận hiện có. “Chưa xác nhận” thể hiện còn thiếu kết quả thực thi, không đồng nghĩa chức năng đã thất bại. Những mục đã có kết quả chỉ được đánh giá trong phạm vi các ca đã kiểm tra.

**Bảng 41: Tổng hợp kịch bản kiểm thử và mức xác nhận chức năng**

| Module/chức năng | Nền tảng | Kịch bản kiểm thử | Kết quả mong đợi | Kết quả thực tế | Đánh giá |
|---|---|---|---|---|---|
| Đăng ký | Web/app | Đăng ký hợp lệ, email trùng, mật khẩu xác nhận sai | Tạo tài khoản khi hợp lệ; chỉ ra lỗi và không tạo trùng | Đã phát triển luồng; chưa có kết quả thực thi được xác nhận | Cần xác nhận |
| Đăng ký đồng thời | Backend dùng chung | Hai yêu cầu cùng email; bước lưu mật khẩu lỗi | Chỉ tạo một tài khoản; dọn hồ sơ tạo dở | Đã có cơ chế bảo vệ; chưa ghi nhận kết quả thử đồng thời | Cần kiểm thử đồng thời |
| Đăng nhập và phiên | Web/app | Sai mật khẩu, tài khoản khóa, phiên hết hạn, làm mới đồng thời | Phản hồi đúng và chỉ khôi phục phiên hợp lệ | Đã xây dựng kịch bản; chưa có kết quả thực thi được xác nhận | Cần xác nhận |
| Cổng vào | Backend dùng chung | Thiếu, sai hoặc hết hạn token; truy cập tuyến được bảo vệ | Từ chối hoặc chuyển yêu cầu đúng quy tắc | 10 ca đã ghi nhận, không có lỗi | Đạt trong các ca đã lưu |
| Địa lý và bản đồ | Backend phục vụ web/app | Tra ngược địa điểm, lấy địa giới và dữ liệu bản đồ | Đúng vùng, dữ liệu và phản hồi lỗi | Có kết quả kiểm thử không ghi nhận lỗi | Đạt ở cấp dịch vụ đã kiểm tra |
| Bản đồ app | App | Chọn sáu lớp, phóng/thu và xem biểu tượng | Đổi lớp đúng, biểu tượng giữ vị trí | Đã xây dựng kiểm thử; chưa có kết quả chạy được xác nhận | Cần xác nhận trên thiết bị |
| Dự báo | Web/app | Đủ dữ liệu, nguồn lỗi, thiếu tọa độ, thiếu đối chiếu | Hiển thị dự báo hoặc trạng thái thiếu/cũ phù hợp | Đã xây dựng kịch bản; chưa có kết quả thực thi được xác nhận | Cần xác nhận |
| Cảnh báo | Backend phục vụ web/app | Ngưỡng, thời gian hiệu lực và cửa sổ mưa | Phân loại và thời gian ảnh hưởng đúng | 41 ca luật và 9 ca truy vấn không ghi nhận lỗi | Đạt trong các ca đã lưu |
| Cảnh báo app | App | Lọc thời gian/mức độ, nhóm vùng, tăng cỡ chữ | Danh sách và bản đồ nhất quán, thao tác được | Đã xây dựng kiểm thử; chưa có kết quả chạy được xác nhận | Cần xác nhận |
| Chạy mô phỏng | Web; qua trợ lý trên web/app | Tham số sai, thiếu mô hình, máy chủ suy luận lỗi, chạy hợp lệ | Từ chối đúng hoặc tạo phiên và lưu kết quả | Chưa có kết quả suy luận đầu cuối được xác nhận | Cần thử với mô hình triển khai |
| Đánh giá mô phỏng | Web | Đủ mẫu đối chiếu, thiếu mẫu hoặc thời gian ở tương lai | Tính theo cặp hợp lệ hoặc báo chưa thể đánh giá | Đã có chức năng; chưa có kết quả thực nghiệm được xác nhận | Chưa đủ số liệu đánh giá |
| Tra cứu dữ liệu | Web/app | Lọc ngày, phân trang, khoảng sai và dữ liệu rỗng | Trả đúng tập dữ liệu hoặc chỉ ra điều kiện cần sửa | Đã phát triển và xây dựng kịch bản; chưa có kết quả thực thi được xác nhận | Cần xác nhận |
| Xuất Excel | Web/app | Tạo, theo dõi, tải, quá hạn và vượt giới hạn dòng | Tệp khớp bộ lọc; thông báo trạng thái/cắt dữ liệu | Chưa có tệp và kết quả đối chiếu được xác nhận | Cần kiểm tra nội dung tệp |
| Nguồn và mô hình | Web/app | Nguồn trùng/đang dùng; mô hình triển khai nhưng chưa nạp | Chặn thao tác sai, hiển thị đúng khả năng phục vụ | Đã có xử lý; chưa có kết quả thực thi được xác nhận | Cần xác nhận |
| Quản trị tài khoản | Web | Tự khóa, bỏ quản trị cuối cùng, gỡ quyền khi phiên còn hạn | Chặn thao tác không hợp lệ, áp dụng quyền hiện hành | Đã xây dựng kịch bản; chưa có kết quả thực thi được xác nhận | Cần xác nhận |
| Hồ sơ và mật khẩu | Web/app | Sửa hợp lệ, điện thoại trùng, đổi mật khẩu đồng thời | Cập nhật đúng trường, từ chối dữ liệu hoặc thay đổi xung đột | Chưa có kết quả chạy trên hai nền tảng được xác nhận | Cần xác nhận |
| Hộp thông báo | Web/app | Đọc, lọc, đánh dấu/ẩn và kiểm tra chủ sở hữu | Chỉ thay đổi thông báo của tài khoản hiện tại | 9 ca nghiệp vụ đã ghi nhận không có lỗi; giao diện chưa xác nhận | Đạt ở cấp dịch vụ đã kiểm tra |
| Nhận thông báo đẩy | App | Đăng ký thiết bị và nhận khi chạy nền | Thiết bị nhận nội dung phù hợp | Backend hỗ trợ; app chưa hoàn thiện luồng nhận | Chưa hoàn thành đầu cuối |
| Trợ lý hỏi đáp | Web/app | Đủ/thiếu địa điểm, nguồn lỗi, phản hồi có số không hợp lệ | Trả dữ liệu, hỏi bổ sung hoặc dùng nội dung dự phòng | Đã xây dựng kịch bản; chưa có tỷ lệ đúng được xác nhận | Cần đánh giá nhiều tình huống |
| Trợ lý chạy mô phỏng | Web/app | Đề xuất, hủy, xác nhận và xác nhận đồng thời | Chỉ chạy khi đủ quyền và có xác nhận; không tạo phiên trùng | Chưa có kết quả suy luận thật hoặc thử đồng thời được xác nhận | Cần kiểm thử tích hợp |
| Nhất quán hồ sơ | Web ↔ app | Sửa ở một nền tảng rồi tải lại ở nền tảng kia | Cùng thông tin mới theo tài khoản | Đã dùng chung xử lý; chưa có kết quả chạy chéo được xác nhận | Cần xác nhận |
| Nhất quán thông báo | Web ↔ app | Đánh dấu đã đọc rồi mở lại ở nền tảng kia | Cùng trạng thái đọc theo tài khoản | Đã dùng chung dữ liệu; chưa có kết quả chạy chéo được xác nhận | Cần xác nhận |
| Tùy chọn cá nhân | Web ↔ app | Đổi đơn vị/ngôn ngữ rồi mở ở nền tảng kia | Xác định đúng lựa chọn được đồng bộ hoặc giữ cục bộ | App lưu đơn vị/ngôn ngữ trên thiết bị; web đồng bộ theo tài khoản | Chưa đồng bộ đầy đủ |

### 4.16.4. Đánh giá mức hoàn thành theo Chương 2

Đối chiếu Bảng 39 và Bảng 41 cho thấy web đã có phạm vi chức năng rộng từ tra cứu đến nghiên cứu và quản trị. App đã phát triển đăng ký/đăng nhập, bản đồ, dự báo, cảnh báo, dữ liệu & AI, hồ sơ, hộp thông báo và trợ lý. Các thao tác được tổ chức phù hợp với màn hình di động nhưng chưa bao phủ toàn bộ giao diện mô phỏng, phân tích kết quả và quản trị như web.

Việc dùng chung backend giúp thống nhất quy tắc xác thực, quyền truy cập và dữ liệu nghiệp vụ. Những khác biệt còn lại gồm cách lựa chọn địa điểm, tải đối chiếu, lưu tùy chọn, giới hạn điểm biểu đồ và theo dõi phiên mô phỏng. Đây là các nội dung cần tiếp tục hoàn thiện và xác nhận khi sử dụng cùng tài khoản trên hai nền tảng.

Phương pháp đánh giá chất lượng AI và mức xác nhận thực nghiệm được trình bày tại mục 3.6–3.7. Trong phạm vi kiểm thử ứng dụng, cần xác nhận chuỗi nạp phiên bản, chạy suy luận, lưu kết quả và hiển thị phiên mô phỏng; một yêu cầu trả thành công chưa đủ chứng minh độ chính xác khí tượng. Các kết quả backend đã ghi nhận cũng chưa đủ để kết luận tất cả luồng giao diện web/app đã đạt nghiệm thu đầu cuối.

### 4.16.5. Giới hạn đánh giá và nội dung cần tiếp tục xác nhận

Những chức năng cần ưu tiên xác nhận tiếp gồm đăng nhập Google trên thiết bị, tính nhất quán hồ sơ/thông báo giữa web và app, nội dung tệp Excel, phiên mô phỏng với mô hình thực tế và hành động xác nhận qua trợ lý. Mỗi kết quả cần gắn với môi trường, phiên bản ứng dụng và dữ liệu sử dụng để có thể đối chiếu và thực hiện lại.

Hệ thống chưa có kết quả đo tải, độ trễ, mức sử dụng bộ nhớ, độ mượt bản đồ hoặc thời gian suy luận trong điều kiện thiết bị xác định. Vì vậy đánh giá hiện tại tập trung vào phạm vi chức năng đã phát triển và kết quả kiểm thử đã ghi nhận; những kết luận định lượng cần được bổ sung bằng thực nghiệm.

<!-- GHI CHÚ BIÊN TẬP, KHÔNG ĐƯA VÀO BẢN IN:
Số liệu Bảng 40 được tổng hợp từ 23 báo cáo Surefire có sẵn tại ngày biên soạn 01/12/2026, không phải một lượt chạy mới. Chưa tái chạy test hoặc chạy toàn bộ web/app trong quá trình chỉnh báo cáo. Giữ trạng thái chưa xác nhận ở Bảng 41 cho tới khi có bằng chứng. Sau khi thử nghiệm, bổ sung môi trường, thời điểm, phiên bản và kết quả thực tế. Hình giao diện vẫn dùng ảnh chụp thật theo các ghi chú trong từng module.
-->

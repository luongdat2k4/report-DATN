## 4.4. Kiểm thử và đánh giá

### 4.4.1. Phạm vi và cách kiểm thử

Kiểm thử tập trung vào chức năng chính, dữ liệu sai, phân quyền, kết nối backend và đồng bộ web–app như hồ sơ, trạng thái đọc thông báo.

Backend có kiểm thử đơn vị, tích hợp cho một số nghiệp vụ; app có kịch bản cảnh báo và bản đồ. Phần dưới phân biệt kết quả có báo cáo với luồng cần xác nhận.

### 4.4.2. Kết quả kiểm thử đã ghi nhận

Các kết quả dưới đây được ghi nhận trong những lần kiểm thử tại các thời điểm khác nhau.

**Bảng 4.3: Tổng hợp kết quả kiểm thử backend đã ghi nhận**

| Nhóm kiểm thử | Số bộ | Số ca | Không đạt | Lỗi thực thi | Bỏ qua |
|---|---:|---:|---:|---:|---:|
| Cổng vào và xác thực yêu cầu | 2 | 10 | 0 | 0 | 0 |
| Bộ nhớ đệm | 1 | 9 | 0 | 0 | 0 |
| Bản đồ, địa lý, cảnh báo và thông báo | 20 | 167 | 0 | 0 | 0 |
| **Tổng** | **23** | **186** | **0** | **0** | **0** |

Trong 186 ca có 41 ca luật cảnh báo, 9 ca truy vấn cảnh báo và 9 ca thông báo, không ghi nhận lỗi. Kết quả giới hạn ở dữ liệu kiểm soát; tài khoản, dự báo, mô phỏng, dữ liệu và trợ lý chưa có xác nhận trong tập này.

Kết quả kiểm thử theo từng dịch vụ ngày 10/12/2026 được trình bày tại Bảng 4.4.

Lần chạy JUnit/Maven ngày 10/12/2026 ghi nhận 429 kiểm thử backend; dữ liệu kiểm thử dùng cơ sở dữ liệu tạm. Đây là kết quả của lần kiểm thử tại thời điểm trên. Ngoài ra, số liệu pytest được ghi nhận là 38 kiểm thử ai-engine và 29 kiểm thử ai-training.

**Bảng 4.4: Số kiểm thử backend theo dịch vụ ngày 10/12/2026**

| Dịch vụ | Số test |
|---|---:|
| gateway | 13 |
| authen | 35 |
| hazelcast | 10 |
| service1 | 181 |
| service2 | 108 |
| simulation | 30 |
| chatbot | 52 |
| Tổng | 429 |

**Bảng 4.5: Các trường hợp kiểm thử chức năng cần thực hiện**

| STT | Chức năng | Bước kiểm tra | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|---|
| 1 | Đăng nhập | Nhập sai mật khẩu năm lần | Yêu cầu tiếp theo bị giới hạn, trả 429 | Chưa ghi nhận lần chạy hiện tại |
| 2 | Phiên hết hạn | Gửi yêu cầu với token hết hạn | Trả 403 | Chưa ghi nhận lần chạy hiện tại |
| 3 | Mô phỏng | Chạy khi không có mô hình triển khai | Trả 409 | Chưa ghi nhận lần chạy hiện tại |
| 4 | Đợt thời tiết có thật | Chọn đợt, độ mạnh và chạy | Tạo phiên, hiển thị kết quả sau khi hoàn tất | Chưa ghi nhận lần chạy hiện tại |
| 5 | Trợ lý | Yêu cầu mô phỏng, kiểm tra thẻ rồi xác nhận | Chỉ tạo phiên sau khi xác nhận | Chưa ghi nhận lần chạy hiện tại |

Các kết quả thực tế của những trường hợp trong Bảng 4.5 chưa được ghi nhận, vì vậy chưa đưa ra kết luận đạt hoặc không đạt.

> **Kết quả cần bổ sung:** Khi có đủ điều kiện kiểm thử, thực hiện các trường hợp trong Bảng 4.5 và cập nhật kết quả thực tế cùng trạng thái đạt hoặc không đạt cho từng trường hợp.



### 4.4.3. Tổng hợp kịch bản chức năng và tích hợp

Trạng thái cần xác nhận nghĩa là thiếu bằng chứng chạy, chưa thể kết luận thất bại.

**Bảng 4.6: Kịch bản kiểm thử tiêu biểu và mức xác nhận**

| Nhóm chức năng | Nội dung kiểm tra | Kết quả và mức xác nhận |
|---|---|---|
| Tài khoản và phân quyền | Đăng ký, đăng nhập, phiên và quyền truy cập | 10 ca cổng vào không ghi nhận lỗi; luồng tài khoản và quản trị cần xác nhận |
| Bản đồ, dự báo và cảnh báo | Tra cứu, đổi lớp/vị trí, lọc cảnh báo và lỗi nguồn | Có kết quả backend về địa lý, cảnh báo; luồng giao diện và dự báo cần xác nhận |
| Mô phỏng | Tạo phiên, nạp mô hình, chạy, lưu và đánh giá | Cần kiểm thử tích hợp với gói mô hình thực tế và các tình huống lỗi |
| Dữ liệu và Excel | Lọc, xuất, tải và đối chiếu tệp | Cần xác nhận dữ liệu, đơn vị và quyền tải |
| Trợ lý | Hỏi đáp, thiếu ngữ cảnh, xác nhận/hủy mô phỏng | Cần kiểm thử với dịch vụ suy luận và dữ liệu thực tế |
| Thông báo và đồng bộ | Đọc/ẩn thông báo, cập nhật chéo web và app | 9 ca nghiệp vụ thông báo không ghi nhận lỗi; giao diện và đồng bộ cần xác nhận |
| Thông báo đẩy | Đăng ký thiết bị, nhận khi chạy nền | Backend đã hỗ trợ; app chưa hoàn thành luồng tiếp nhận |

Các luồng mô phỏng, xuất tệp, trợ lý và đồng bộ web–app chưa có đủ kết quả tích hợp để kết luận về toàn bộ chức năng.

> **Kết quả cần bổ sung:** Khi có đủ môi trường và dữ liệu, kiểm thử các luồng chưa được xác nhận trong Bảng 4.6 và cập nhật kết quả tương ứng.

### 4.4.4. Mức độ hoàn thành và hạn chế

Web đã phát triển tra cứu thời tiết, mô phỏng và quản trị; app có tài khoản, bản đồ, dự báo, cảnh báo, Dữ liệu & AI, hội thoại và thông báo. Các hạn chế chính:

- App chưa có màn hình tạo kịch bản, phân tích kết quả và quản trị người dùng tương đương web; quản lý địa điểm yêu thích còn hạn chế.
- Đơn vị và ngôn ngữ trên app chưa đồng bộ với web; đăng ký chưa có bước xác minh quyền sở hữu email.
- Mô phỏng và xuất tệp chạy trong tiến trình máy chủ; phục hồi tác vụ và lưu trữ tệp khi triển khai nhiều máy cần hoàn thiện.
- Khả năng cung cấp dữ liệu và suy luận phụ thuộc nguồn ngoài, gói mô hình; trợ lý và tiếp nhận thông báo đẩy trên app cần kiểm thử, hoàn thiện thêm.

Chưa có số đo tải, độ trễ và thời gian suy luận trong điều kiện xác định; đánh giá hiện giới hạn ở chức năng và các ca có báo cáo.

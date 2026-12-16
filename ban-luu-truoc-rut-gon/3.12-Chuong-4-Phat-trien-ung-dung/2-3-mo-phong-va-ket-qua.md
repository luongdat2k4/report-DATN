### 4.2.3. Thiết lập mô phỏng và khai thác kết quả

Tài khoản nghiên cứu và quản trị có thể mô phỏng điều kiện thời tiết giả định trên web. Người dùng chọn vùng, thời gian, tham số và mô hình, lưu kịch bản và tạo phiên chạy riêng.

> **Mô tả ảnh cần bổ sung — Hình 4.11:** Chụp một màn hình thiết lập kịch bản trên web, ưu tiên phạm vi, thời gian, mô hình và các tham số đang chỉnh. Nếu biểu mẫu dài, chọn phần đại diện và mô tả các trường còn lại bằng lời; không nối nhiều đoạn chụp của trang. Giữ các giá trị hợp lệ theo cấu hình ứng dụng.

*Hình 4.11: Giao diện thiết lập kịch bản mô phỏng thời tiết trên web*

Hệ thống kiểm tra cấu hình, quy đổi vùng thành danh sách tỉnh và cập nhật trạng thái chờ, đang chạy, hoàn thành hoặc thất bại, kèm lý do khi không thể thực thi.

Kết quả gồm bản đồ và biểu đồ so sánh chuỗi nền với chuỗi mô phỏng. Người dùng đổi chỉ số, ghi chú, đánh giá, xuất Excel và xem lại cấu hình theo phiên.

> **Mô tả ảnh cần bổ sung — Hình 4.12:** Chụp riêng phần bản đồ kết quả của phiên hoàn thành trên web, có tên phiên, phiên bản mô hình, chỉ số, thời điểm và chú giải. Chỉ bổ sung khi có phiên suy luận thực tế; nếu chưa đủ điều kiện, giữ vị trí chờ.

*Hình 4.12: Giao diện bản đồ kết quả mô phỏng trên web*

> **Mô tả ảnh cần bổ sung — Hình 4.13:** Chụp riêng biểu đồ chuỗi kết quả của cùng phiên trên web. Giữ tên vùng, đơn vị, trục thời gian và chú giải phân biệt chuỗi nền với chuỗi mô phỏng. Không dựng dữ liệu hoặc màn hình hoàn thành.

*Hình 4.13: Giao diện so sánh chuỗi nền và chuỗi mô phỏng trên web*

Đánh giá trả MAE, RMSE, bias và số mẫu hợp lệ; độ lệch cần xem cùng giả định kịch bản. Trên app, người dùng đủ quyền có thể mở chế độ mô phỏng từ bảng chi tiết tỉnh trên bản đồ, chỉnh tham số và xem kết quả; trợ lý cũng hỗ trợ đề xuất và xác nhận. Luồng tích hợp được trình bày tại mục 4.3.

Thẻ mô phỏng trên đợt thời tiết có thật cho phép chọn đợt và mức độ mạnh của khối không khí lạnh. Khi phiên hoàn tất, giao diện trình bày bản đồ, kết quả so sánh với dữ liệu thực tế và số tỉnh rét hại theo ngày. 
> **Ảnh cần bổ sung — Mô phỏng trên đợt thời tiết có thật:** Dùng tài khoản có quyền nghiên cứu hoặc quản trị, mở trang Mô phỏng, chọn thẻ đợt thời tiết và chạy một phiên với mô hình đã triển khai. Chụp riêng: (1) màn hình chọn đợt và độ mạnh khối khí; (2) bản đồ kết quả có thời điểm và chú giải; (3) bảng so sánh với dữ liệu thực tế; (4) số tỉnh rét hại theo ngày. Ghi rõ đợt và mức điều chỉnh, dùng cùng phiên chạy. Sau khi chèn, đánh số hình tiếp theo của Chương 4 và cập nhật danh mục hình, dẫn chiếu trong bài.

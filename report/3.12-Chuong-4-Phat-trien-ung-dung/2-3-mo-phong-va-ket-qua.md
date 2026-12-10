### 4.2.3. Thiết lập mô phỏng và khai thác kết quả

Chức năng mô phỏng dành cho tài khoản nghiên cứu và quản trị khảo sát thời tiết theo các điều kiện giả định. Trên web, người dùng chọn tỉnh, vùng khí hậu hoặc vùng tự vẽ, thiết lập thời gian, tham số điều chỉnh và mô hình. Kịch bản có thể lưu để sử dụng lại; mỗi lần chạy tạo một phiên với trạng thái và kết quả riêng. Hình 44 minh họa giao diện thiết lập kịch bản.

> **Mô tả ảnh cần bổ sung — Hình 44:** Chụp một màn hình thiết lập kịch bản trên web, ưu tiên phạm vi, thời gian, mô hình và các tham số đang chỉnh. Nếu biểu mẫu dài, chọn phần đại diện và mô tả các trường còn lại bằng lời; không nối nhiều đoạn chụp của trang. Giữ các giá trị hợp lệ theo cấu hình ứng dụng.

*Hình 44: Giao diện thiết lập kịch bản mô phỏng thời tiết trên web*

Hệ thống kiểm tra cấu hình trước khi chạy và quy đổi phạm vi lựa chọn thành danh sách các tỉnh liên quan. Người dùng theo dõi phiên qua các trạng thái chờ, đang chạy, hoàn thành hoặc thất bại; trường hợp không thể thực thi sẽ có thông tin lý do.

Trang kết quả kết hợp bản đồ theo vùng, thời gian và biểu đồ so sánh chuỗi nền với chuỗi mô phỏng. Người dùng có thể đổi chỉ số, thêm ghi chú, yêu cầu đánh giá và xuất Excel. Cấu hình cùng dữ liệu tham chiếu được lưu theo phiên để xem lại. Hình 45 và Hình 46 dành cho kết quả của một phiên suy luận thực tế.

> **Mô tả ảnh cần bổ sung — Hình 45:** Chụp riêng phần bản đồ kết quả của phiên hoàn thành trên web, có tên phiên, phiên bản mô hình, chỉ số, thời điểm và chú giải. Chỉ bổ sung khi có phiên suy luận thực tế; nếu chưa đủ điều kiện, giữ vị trí chờ.

*Hình 45: Giao diện bản đồ kết quả mô phỏng trên web*

> **Mô tả ảnh cần bổ sung — Hình 46:** Chụp riêng biểu đồ chuỗi kết quả của cùng phiên trên web. Giữ tên vùng, đơn vị, trục thời gian và chú giải phân biệt chuỗi nền với chuỗi mô phỏng. Không dựng dữ liệu hoặc màn hình hoàn thành.

*Hình 46: Giao diện so sánh chuỗi nền và chuỗi mô phỏng trên web*

Chức năng đánh giá đối chiếu kết quả với dữ liệu lịch sử, trả MAE, RMSE, bias và số mẫu hợp lệ. Với kịch bản có điều chỉnh, độ lệch cần được đọc cùng các giả định của phiên. App chưa có màn hình tạo kịch bản và phân tích riêng, nhưng người dùng đủ quyền có thể đề xuất, xác nhận mô phỏng và nhận thông tin qua trợ lý. Luồng tích hợp mô hình được trình bày tại mục 4.3.

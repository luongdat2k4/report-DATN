### 4.2.3. Thiết lập mô phỏng và khai thác kết quả

Chức năng mô phỏng phục vụ tài khoản nghiên cứu và quản trị khảo sát chuỗi thời tiết khi thay đổi một số điều kiện giả định. Web cung cấp trình tạo kịch bản với lựa chọn tỉnh, vùng khí hậu hoặc vùng tự vẽ; người dùng đặt thời gian, tham số điều chỉnh, chọn mô hình rồi lưu hoặc yêu cầu chạy. Kịch bản giữ cấu hình có thể sử dụng lại, còn mỗi lần chạy tạo một phiên với trạng thái và bộ kết quả riêng.

Các trường phạm vi, thời gian và tham số được kiểm tra trước khi lưu. Vùng khí hậu được chuyển thành danh sách tỉnh, vùng tự vẽ được kiểm tra hình học và quy về các tỉnh giao cắt. Vì vậy phạm vi được vẽ trên giao diện là điều kiện lựa chọn vùng; độ phân giải tính toán phụ thuộc dữ liệu và mô hình. Hình 44 minh họa các thông tin cần thiết khi thiết lập kịch bản.

> **Mô tả ảnh cần bổ sung — Hình 44:** Chụp một màn hình thiết lập kịch bản trên web, ưu tiên phạm vi, thời gian, mô hình và các tham số đang chỉnh. Nếu biểu mẫu dài, chọn phần đại diện và mô tả các trường còn lại bằng lời; không nối nhiều đoạn chụp của trang. Giữ các giá trị hợp lệ theo cấu hình ứng dụng.

*Hình 44: Giao diện thiết lập kịch bản mô phỏng thời tiết trên web*

Sau khi gửi yêu cầu, người dùng theo dõi phiên ở các trạng thái chờ xử lý, đang chạy, hoàn thành hoặc thất bại. Giao diện cập nhật định kỳ để hiển thị tiến trình, đồng thời cho biết lý do nếu không thể tiếp nhận hoặc thực thi. Khi có kết quả, người dùng mở lại phiên để xem phạm vi, thời gian, phiên bản mô hình và các tham số của lần chạy đó.

Trang kết quả kết hợp bản đồ theo vùng/giờ với biểu đồ chuỗi nền và chuỗi mô phỏng. Người dùng chọn chỉ số, mốc thời gian hoặc vùng để quan sát mức thay đổi; các thao tác bổ sung gồm ghi chú, yêu cầu đánh giá và xuất Excel. Kết quả được lưu theo phiên nên khi xem lại vẫn giữ được dữ liệu tham chiếu đã sử dụng, kể cả khi nguồn dự báo bên ngoài đã cập nhật. Hình 45 dành cho kết quả của một phiên suy luận thực tế.

> **Mô tả ảnh cần bổ sung — Hình 45:** Chụp riêng phần bản đồ kết quả của phiên hoàn thành trên web, có tên phiên, phiên bản mô hình, chỉ số, thời điểm và chú giải. Chỉ bổ sung khi có phiên suy luận thực tế; nếu chưa đủ điều kiện, giữ vị trí chờ.

*Hình 45: Giao diện bản đồ kết quả mô phỏng trên web*

Hình 46 minh họa giao diện so sánh chuỗi nền và chuỗi mô phỏng trên web.

> **Mô tả ảnh cần bổ sung — Hình 46:** Chụp riêng biểu đồ chuỗi kết quả của cùng phiên trên web. Giữ tên vùng, đơn vị, trục thời gian và chú giải phân biệt chuỗi nền với chuỗi mô phỏng. Không dựng dữ liệu hoặc màn hình hoàn thành.

*Hình 46: Giao diện so sánh chuỗi nền và chuỗi mô phỏng trên web*

Chức năng đánh giá ghép giá trị mô phỏng với dữ liệu lịch sử theo vùng và giờ, bỏ qua mốc tương lai hoặc cặp thiếu dữ liệu. Hệ thống trả MAE, RMSE, bias cùng số mẫu hợp lệ theo từng chỉ số; khi chưa đủ mẫu, giao diện thể hiện chưa thể đánh giá. Với kịch bản đã điều chỉnh, độ lệch so với lịch sử bao gồm cả tác động giả định, nên cần đọc cùng cấu hình của phiên.

App chưa có trình biên tập kịch bản và màn hình phân tích kết quả riêng. Người dùng đủ quyền có thể đề xuất và xác nhận mô phỏng qua trợ lý, nhận thông tin phiên hoặc nội dung kết quả trong hội thoại. Cách thực thi và tích hợp mô hình được trình bày tập trung tại mục 4.3.

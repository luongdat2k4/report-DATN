## 4.9. Phát triển module xem kết quả và đánh giá mô phỏng

### 4.9.1. Chức năng đã phát triển

Module hiện thực mục 2.7, cho phép mở một phiên hoàn thành, xem chuỗi mô phỏng cùng chuỗi nền, quan sát phân bố theo vùng/giờ, bổ sung ghi chú và đánh giá khi có dữ liệu lịch sử tương ứng. Các công cụ phân tích trực quan được phát triển trên web; app chưa có màn hình bản đồ kết quả và bảng đánh giá tương đương.

Chatbot có thể đọc và diễn giải một phần kết quả phiên qua API, nhưng nội dung trả lời hội thoại không thay thế toàn bộ công cụ phân tích. Người dùng cần biết phiên bản mô hình, phạm vi, tham số giả định và thời gian của phiên trước khi diễn giải các con số.

### 4.9.2. Luồng đọc kết quả và theo dõi phiên

Khi mở một phiên chưa kết thúc, web cập nhật trạng thái định kỳ để hiển thị tiến trình. Khi phiên hoàn thành, người dùng có thể xem bản đồ, biểu đồ, thực hiện đánh giá và xuất Excel. Nếu phiên thất bại, giao diện hiển thị nguyên nhân để người dùng biết kết quả chưa được tạo.

Kết quả được lưu theo phiên, vùng và giờ, gồm giá trị mô phỏng, giá trị nền và nguồn nền đã sử dụng. Vì vậy khi mở lại phiên, người dùng vẫn xem được bộ dữ liệu tham chiếu của lần chạy đó, kể cả khi nguồn dự báo đã cập nhật. Quyền đọc kết quả được kiểm tra theo chủ sở hữu phiên hoặc vai trò quản trị.

Hình 47 dành cho kết quả của một phiên có dữ liệu thật.

> [CẦN CHỤP HÌNH 47: Web, phiên COMPLETED; hiển thị tên phiên, phiên bản mô hình, bản đồ kết quả và chuỗi baseline/mô phỏng tại một vùng. Chỉ chụp khi đã có phiên suy luận thực tế; nếu chưa có, giữ ghi chú chờ bổ sung.]

*Hình 47: Giao diện bản đồ và chuỗi kết quả mô phỏng trên web*

### 4.9.3. Ghép cặp với dữ liệu lịch sử và tính sai số

Hàm cốt lõi evaluate trong dịch vụ đánh giá chỉ xử lý phiên hoàn thành và kiểm tra quyền trước khi lấy dữ liệu. Giá trị mô phỏng được ghép với dữ liệu lịch sử theo vùng và giờ. Khi dữ liệu đối chiếu chỉ có ở cấp tỉnh, kết quả cấp xã được liên kết về tỉnh cha; do đó độ chi tiết của phép đánh giá phụ thuộc dữ liệu đối chiếu thực có.

Hàm bỏ qua các giờ còn ở tương lai và các cặp thiếu giá trị. Với mỗi chỉ số có đủ cặp, sai số được tính là giá trị mô phỏng trừ giá trị đối chiếu; dịch vụ lưu các hàng đánh giá rồi tổng hợp theo chỉ số và theo vùng. Số giờ đã đánh giá, số giờ của phiên và số cặp n được trả cùng kết quả để người đọc biết phạm vi thực sự được chấm.

Hệ thống tính sai số tuyệt đối trung bình (Mean Absolute Error — MAE), căn bậc hai sai số bình phương trung bình (Root Mean Square Error — RMSE) và bias. MAE thể hiện độ lệch tuyệt đối trung bình; RMSE nhạy hơn với sai số lớn; bias cho biết khuynh hướng cao/thấp của giá trị mô phỏng. Kết quả được tính riêng theo chỉ số và giữ đơn vị tương ứng để người dùng diễn giải.

Nếu chưa có dữ liệu đối chiếu hợp lệ, hệ thống thông báo chưa thể đánh giá thay vì hiển thị sai số bằng 0. Khi có thêm dữ liệu và người dùng đánh giá lại, bảng thống kê được tính lại theo các cặp hợp lệ tại thời điểm đó.

Hình 48 minh họa cách thể hiện các chỉ số đánh giá và phạm vi mẫu.

> [CẦN CHỤP HÌNH 48: Web, bảng đánh giá có MAE/RMSE/bias và số mẫu/giờ đã đánh giá nếu đủ dữ liệu; nếu chưa có quan trắc, chụp đúng trạng thái chưa thể đánh giá. Không tự điền số minh họa vào bảng sản phẩm.]

*Hình 48: Giao diện đánh giá kết quả mô phỏng theo dữ liệu lịch sử trên web*

### 4.9.4. Ý nghĩa của phép đánh giá đối với kịch bản giả định

Điểm cần phân biệt là quan trắc chỉ mô tả diễn biến đã xảy ra, còn kịch bản what-if có thể giả định nhiệt độ hoặc lượng mưa ban đầu khác thực tế. Khi có điều chỉnh, sai khác với quan trắc bao gồm cả tác động giả định và sai số mô hình. Vì vậy không sử dụng riêng bảng sai số của một kịch bản đã can thiệp để khẳng định độ chính xác dự báo của emulator.

Để đánh giá chất lượng mô hình cần sử dụng tập kiểm tra độc lập, quy tắc chia dữ liệu theo thời gian và phương án so sánh rõ ràng. Bảng đánh giá của một phiên giúp người dùng theo dõi độ lệch và phạm vi dữ liệu đã đối chiếu, nhưng chưa thay thế thực nghiệm lựa chọn mô hình.

### 4.9.5. Kết quả triển khai và giới hạn

Module đã cung cấp cách xem lại phiên trên web với bản đồ, chuỗi giá trị, ghi chú và yêu cầu xuất tệp. Phần đánh giá hỗ trợ đối chiếu theo vùng/giờ, bỏ các mẫu thiếu và trả thống kê riêng theo chỉ số. Giá trị sai số cụ thể chỉ được công bố khi có phiên thực tế và dữ liệu đối chiếu phù hợp.

Dữ liệu đối chiếu hiện phụ thuộc nguồn lịch sử được tích hợp; dữ liệu tái phân tích không tương đương với số đo trạm khí tượng độc lập. App chưa có màn hình phân tích kết quả riêng. Quá trình đánh giá lại còn cập nhật qua nhiều bước, cần tiếp tục kiểm tra tính nhất quán khi có lỗi hoặc yêu cầu đồng thời.

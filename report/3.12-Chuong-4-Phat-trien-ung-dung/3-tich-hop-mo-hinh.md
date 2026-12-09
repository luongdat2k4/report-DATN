## 4.3. Tích hợp mô hình vào ứng dụng

### 4.3.1. Gói mô hình và điều kiện phục vụ

Phần suy luận được tách khỏi dịch vụ nghiệp vụ để sử dụng thư viện Python và thay đổi phiên bản mô hình mà vẫn giữ luồng thao tác trên giao diện. Gói triển khai cung cấp cấu trúc mạng, trọng số, thống kê chuẩn hóa, dữ liệu tĩnh và trường khí hậu cần thiết. Thông tin về danh sách biến, thứ tự kênh, miền lưới và bước thời gian phải phù hợp giữa gói mô hình với bộ xử lý đầu vào.

simulation-service quản lý phiên bản được lựa chọn, còn AI engine thực hiện nạp và chạy mô hình. Khi quản trị viên đưa một phiên bản vào phục vụ, backend yêu cầu engine nạp lại và ghi nhận tình trạng thực tế. Trước khi tiếp nhận phiên, dịch vụ kiểm tra mô hình được chọn, trạng thái triển khai và khả năng kết nối máy chủ suy luận. Nếu thông tin sẵn sàng đã cũ, hệ thống có thể kiểm tra lại trước khi từ chối yêu cầu.

Hai trạng thái quản lý và nạp mô hình được tách biệt: phiên bản đã được chọn triển khai chưa bảo đảm engine đọc được gói hoặc thực hiện suy luận. Khi thiếu gói, nạp thất bại hoặc không kết nối được engine, hệ thống trả lý do chưa thể chạy. Cách kiểm tra này giúp người dùng nhận phản hồi ngay ở bước tiếp nhận thay vì chờ một phiên không đủ điều kiện thực thi.

### 4.3.2. Tiếp nhận kịch bản và thực thi suy luận

Luồng xử lý bắt đầu từ kịch bản đã xác định vùng, thời gian và tham số điều chỉnh. Backend kiểm tra quyền sử dụng, chuẩn hóa phạm vi thành mã tỉnh và dựng chuỗi nền theo từng vùng, từng giờ. Dữ liệu nền được ưu tiên từ dự báo giờ đã lưu, bổ sung từ kho dự báo lưu trữ rồi từ dữ liệu lịch sử cho các mốc còn thiếu. Mỗi điểm giữ thông tin nguồn; mốc không tìm được dữ liệu được để trống để nhận diện mức bao phủ.

Sau khi kiểm tra điều kiện chạy, dịch vụ tạo phiên và thực thi công việc ở nền. Phiên lưu cấu hình kịch bản, mô hình, phạm vi và tham số tại thời điểm khởi chạy, tránh phụ thuộc các chỉnh sửa sau đó. Hình 56 mô tả đường đi từ yêu cầu đến dữ liệu trả cho giao diện.

> **Mô tả sơ đồ cần bổ sung — Hình 56:** Vẽ luồng gồm web hoặc trợ lý → simulation-service kiểm tra quyền/kịch bản → kiểm tra mô hình và engine → tạo phiên chờ → tác vụ nền chuẩn bị dữ liệu → AI engine suy luận → kiểm tra và lưu kết quả → cập nhật phiên. Bổ sung nhánh từ chối khi thiếu điều kiện và nhánh thất bại khi tác vụ lỗi. Thể hiện giao diện truy vấn trạng thái và đọc kết quả từ backend, không giữ kết nối trực tiếp tới engine.

*Hình 56: Luồng tích hợp mô hình và xử lý phiên mô phỏng*

AI engine dựng điều kiện ban đầu từ trường khí hậu và chênh lệch của chuỗi nền tại các điểm tỉnh, sau đó trải điều chỉnh lên lưới để tạo bản kịch bản. Quá trình suy luận chạy bản đối chứng và bản có điều chỉnh theo bước thời gian của gói, mặc định sáu giờ. Đầu ra được lấy về tọa độ tỉnh và chuyển về các mốc giờ mà ứng dụng yêu cầu. Nội suy theo thời gian giúp tạo chuỗi hiển thị; mức phân giải suy luận gốc vẫn theo mô hình.

Chuẩn hóa đầu vào sử dụng thống kê đi cùng gói triển khai, bao gồm cách biểu diễn biến, đơn vị và phép biến đổi đã áp dụng. Khi đưa đầu ra về dữ liệu nghiệp vụ, các biến phải được chuyển ngược tương ứng trước khi ghép với chuỗi nền. Chẳng hạn, mưa cần giữ đúng ý nghĩa đại lượng và phép biến đổi, tốc độ gió phải thống nhất m/s trước khi giao diện đổi đơn vị. Sự thống nhất này là điều kiện để các giá trị gửi, nhận và hiển thị có thể đối chiếu được.

Kết quả mô phỏng thể hiện tác động tương đối lên chuỗi nền. Với nhiệt độ, độ ẩm, áp suất và mây, hệ thống kết hợp giá trị nền với chênh lệch giữa bản có điều chỉnh và bản đối chứng. Với mưa và tốc độ gió, phép kết hợp sử dụng tỷ lệ có bảo vệ mẫu số cùng giới hạn phù hợp. Các giá trị được chặn trong miền vật lý; khi không có điều chỉnh, kết quả được giữ trùng chuỗi nền. Cách xây dựng này phục vụ khảo sát giả định, chưa xác nhận quan hệ nhân quả khí tượng của các tham số.

### 4.3.3. Quản lý trạng thái và bảo vệ kết quả

Phiên lần lượt chuyển từ chờ sang đang chạy, sau đó hoàn thành hoặc thất bại. Nếu hàng đợi đầy, hệ thống từ chối tiếp nhận và không giữ một phiên chờ không có công việc xử lý. Web truy vấn định kỳ để cập nhật tiến trình; trợ lý có thể trả thông tin phiên khi công việc chưa kết thúc trong thời gian chờ hội thoại.

Trước khi ghi dữ liệu, backend lọc mã vùng ngoài phạm vi, mốc giờ ngoài kỳ và cặp vùng/giờ trùng. Kết quả lưu theo mã phiên, vùng và giờ, cùng giá trị nền và thông tin nguồn tương ứng. Quyền xem và xuất được kiểm tra theo chủ sở hữu hoặc quyền quản trị, giúp dữ liệu phiên không bị truy cập chỉ qua việc biết mã định danh.

Trong thời gian chạy nền, người dùng có thể đã xóa phiên hoặc phiên đã đổi trạng thái. Hàm `runSession` trong dịch vụ thực thi kiểm tra trạng thái trước khi bắt đầu và khi cập nhật. Đoạn code 1 thể hiện bước xử lý khi kết quả đã ghi nhưng phiên không còn đủ điều kiện chuyển sang hoàn thành.

**Đoạn code 1: Dọn kết quả khi phiên không thể chuyển sang hoàn thành**

~~~java
resultRepository.insert(results);
if (!sessionRepository.markCompleted(sessionId, Instant.now())) {
    // Phiên bị xóa / đánh dấu lỗi trong lúc chạy: bỏ kết quả mồ côi.
    resultRepository.deleteBySessionIds(List.of(sessionId));
    return;
}
~~~

Việc dọn dữ liệu vừa ghi hạn chế kết quả không còn gắn với phiên hợp lệ. Đây là cơ chế bảo vệ ở một đoạn quy trình; khả năng phục hồi sau khi tiến trình máy chủ dừng đột ngột vẫn cần được hoàn thiện. Công việc hiện thực thi trong tiến trình ứng dụng, chưa có bằng chứng vận hành cho khả năng tự tiếp tục toàn bộ tác vụ sau gián đoạn.

### 4.3.4. Trả kết quả và đánh giá theo phiên

Khi hoàn thành, backend trả thông tin để giao diện dựng bản đồ, chuỗi thời gian và tải tệp xuất. Người dùng chọn vùng, giờ và chỉ số để đối chiếu chuỗi nền với kết quả. Giá trị thiếu được giữ tách với giá trị bằng không; nguồn nền được lưu cùng kết quả giúp giải thích các mốc dùng dữ liệu bổ sung.

Chức năng đánh giá ghép kết quả với dữ liệu lịch sử theo vùng và giờ. Khi dữ liệu đối chiếu chỉ có cấp tỉnh, kết quả cấp xã được liên kết về tỉnh cha; mức chi tiết đánh giá do đó phụ thuộc dữ liệu thực có. Các cặp thiếu giá trị và giờ còn ở tương lai bị loại, sau đó hệ thống tính MAE, RMSE, bias và số mẫu theo từng chỉ số. Hình 57 minh họa thông tin cần có để đọc bảng đánh giá đúng phạm vi.

> **Mô tả ảnh cần bổ sung — Hình 57:** Chụp riêng bảng đánh giá của một phiên hoàn thành trên web, giữ tên chỉ số, đơn vị, MAE, RMSE, bias và số mẫu hoặc số giờ đã đánh giá. Nếu chưa có cặp hợp lệ, chụp trạng thái chưa thể đánh giá và đổi chú thích; không tự điền số liệu. Nếu chưa có phiên thực tế, giữ vị trí chờ.

*Hình 57: Giao diện đánh giá kết quả mô phỏng và phạm vi mẫu đối chiếu trên web*

Các thống kê phản ánh độ lệch của phiên đối với bộ dữ liệu lịch sử được tích hợp. Với kịch bản có can thiệp, độ lệch chứa cả tác động giả định và sai số mô hình. Bởi vậy, giao diện cần giữ ngữ cảnh tham số cùng số mẫu, và chưa thể dùng riêng một phiên để khẳng định độ chính xác chung của mô hình hoặc sự tương đương với đo đạc tại trạm.

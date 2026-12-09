## 4.8. Phát triển module tạo và chạy kịch bản mô phỏng

### 4.8.1. Chức năng đã phát triển

Module bao phủ mục 2.6, phục vụ tài khoản nghiên cứu và quản trị khảo sát ảnh hưởng của các thay đổi giả định lên chuỗi thời tiết. Web có trình tạo/sửa kịch bản theo tỉnh, vùng khí hậu hoặc vùng tự vẽ; chọn thời gian, tham số điều chỉnh và mô hình; lưu kịch bản, chạy và theo dõi phiên. Kịch bản lưu cấu hình có thể dùng lại, còn mỗi lần chạy tạo một phiên có trạng thái và kết quả riêng.

App chưa có trình biên tập kịch bản và danh sách phiên chuyên dụng. Người có quyền có thể nhận đề xuất và xác nhận mô phỏng qua chatbot, nhưng luồng này không cung cấp toàn bộ thao tác vẽ vùng, quản lý phiên và phân tích như web. Phần xử lý mô phỏng tại backend được dùng chung cho cả yêu cầu từ web lẫn chatbot.

### 4.8.2. Chuẩn hóa kịch bản và chọn dữ liệu nền

Khi người dùng tạo kịch bản, hệ thống kiểm tra phạm vi, thời gian và giá trị điều chỉnh. Một tỉnh được chọn trực tiếp theo danh mục; vùng khí hậu được quy về các tỉnh thành phần; vùng tự vẽ được kiểm tra hình học và tìm các tỉnh giao cắt. Tham số chung và tham số riêng của từng vùng đều được kiểm tra trước khi lưu.

Việc vẽ một đa giác nhỏ không có nghĩa mô hình đã được chạy chính xác riêng cho diện tích đó. Trong triển khai hiện tại, đa giác được quy về các tỉnh giao cắt và các tham số vùng được gửi theo mã tỉnh. Giao diện bản đồ hỗ trợ chọn phạm vi, còn mức phân giải suy luận phụ thuộc dữ liệu và mô hình.

Chuỗi nền được dựng theo từng vùng và giờ để làm dữ liệu tham chiếu. Hệ thống ưu tiên dự báo giờ đã lưu, bổ sung từ kho dự báo lưu trữ rồi dùng dữ liệu lịch sử cho các mốc còn thiếu. Mỗi điểm giữ thông tin nguồn; mốc không tìm thấy dữ liệu được để trống. Chuỗi nền không thay thế yêu cầu có mô hình AI đã triển khai.

### 4.8.3. Luồng chạy nền và quản lý trạng thái

Trước khi nhận phiên chạy, hệ thống kiểm tra quyền truy cập kịch bản, mô hình được chọn và khả năng phục vụ của máy chủ suy luận. Nếu thiếu mô hình, chưa nạp được mô hình hoặc không kết nối được máy chủ, người dùng nhận lý do chưa thể chạy. Trạng thái máy chủ có thể được kiểm tra lại trước khi từ chối để hạn chế ảnh hưởng của thông tin đệm đã cũ.

Mỗi phiên lưu lại kịch bản, phiên bản mô hình, thời gian, phạm vi và tham số tại thời điểm chạy. Phiên lần lượt chuyển từ chờ xử lý sang đang chạy rồi hoàn thành hoặc thất bại. Tác vụ thực hiện ở nền để người dùng theo dõi tiến trình mà không phải giữ một yêu cầu kết nối kéo dài. Nếu hàng đợi đầy, hệ thống thông báo chưa tiếp nhận và không giữ một phiên chờ không được xử lý.

Hình 45 thể hiện nơi người dùng thiết lập phạm vi và tham số.

> [CẦN CHỤP HÌNH 45: Web, trình tạo kịch bản; hiển thị loại vùng, bản đồ/phạm vi, thời gian và các tham số thực tế được chọn. Dùng số liệu điều chỉnh hợp lệ theo cấu hình ứng dụng.]

*Hình 45: Giao diện tạo kịch bản mô phỏng thời tiết trên web*

Hình 46 thể hiện phản hồi về khả năng chạy hoặc tiến trình phiên.

> [CẦN CHỤP HÌNH 46: Web, trạng thái phiên đang chạy/hoàn thành nếu có mô hình thật đã nạp; nếu chưa đủ điều kiện, chụp thông báo không có mô hình hoặc engine chưa sẵn sàng và giữ đúng chú thích trạng thái. Không dùng màn hình hoàn thành giả.]

*Hình 46: Giao diện trạng thái xử lý kịch bản mô phỏng trên web*

### 4.8.4. Cơ chế suy luận what-if bằng emulator

Phần suy luận được tách khỏi dịch vụ nghiệp vụ Java và thực hiện bằng Python để sử dụng trọng số cùng thư viện học máy. Gói mô hình cung cấp cấu trúc mạng, thống kê chuẩn hóa, dữ liệu địa hình/tĩnh và trường khí hậu cần thiết. Cách đóng gói cho phép đăng ký các phiên bản khác nhau mà vẫn giữ cùng quy trình gửi kịch bản và nhận kết quả.

Hàm cốt lõi simulate trong bộ suy luận dựng điều kiện ban đầu từ trường khí hậu và chênh lệch của chuỗi nền tại các điểm tỉnh bằng nội suy tối ưu. Các điều chỉnh được trải ra lưới để tạo bản kịch bản, sau đó chạy song song với bản đối chứng. Mô hình tiến theo bước thời gian của gói triển khai, mặc định sáu giờ; đầu ra được lấy về tọa độ tỉnh và nội suy về các mốc giờ cần hiển thị.

Ý nghĩa phép mô phỏng là lấy tác động tương đối của kịch bản lên dữ liệu nền. Với nhiệt độ, độ ẩm, áp suất và mây, đầu ra kết hợp baseline với hiệu giữa bản nhiễu và bản đối chứng. Với mưa và tốc độ gió, dùng quan hệ tỉ lệ có bảo vệ mẫu số và giới hạn. Mã còn chặn các giá trị ngoài miền vật lý, chẳng hạn phần trăm vượt 100 hoặc lượng mưa âm.

Khi không có điều chỉnh, kết quả được giữ trùng chuỗi nền để bảo toàn đối chứng. Quy trình chuẩn bị ERA5, thiết kế bốn kiến trúc U-Net, Attention U-Net, Swin U-Net, ConvLSTM, huấn luyện và đánh giá được trình bày ở Chương 3. Module mô phỏng sử dụng gói đã xuất và phiên bản được chọn phục vụ; việc đăng ký hoặc nạp thành công chưa xác nhận chất lượng khí tượng của mô hình.

### 4.8.5. Bảo vệ kết quả khi phiên thay đổi trong lúc chạy

Trong thời gian chạy nền, phiên có thể đã bị xóa hoặc chuyển trạng thái. Hàm runSession trong dịch vụ thực thi chỉ bắt đầu khi phiên còn chờ, kiểm tra khả năng cập nhật tiến trình và xác nhận lại trước khi kết thúc. Nếu không thể đánh dấu hoàn thành sau khi ghi kết quả, hệ thống dọn các kết quả vừa tạo như Đoạn code 2.

**Đoạn code 2: Dọn kết quả khi phiên không còn có thể hoàn thành**

~~~java
resultRepository.insert(results);
if (!sessionRepository.markCompleted(sessionId, Instant.now())) {
    // Phiên bị xóa / đánh dấu lỗi trong lúc chạy: bỏ kết quả mồ côi.
    resultRepository.deleteBySessionIds(List.of(sessionId));
    return;
}
~~~

Cơ chế này hạn chế việc để lại kết quả không còn gắn với một phiên hợp lệ. Hệ thống còn loại mã vùng ngoài phạm vi, mốc giờ ngoài kỳ và cặp vùng/giờ trùng trước khi lưu. Hiện công việc được thực thi trong tiến trình máy chủ, nên khả năng tự tiếp tục sau khi tiến trình dừng đột ngột còn là giới hạn cần hoàn thiện.

### 4.8.6. Kết quả triển khai và giới hạn

Chức năng đã hỗ trợ tạo và lưu kịch bản trên web, kiểm tra điều kiện chạy, quản lý tiến trình và lưu kết quả theo từng phiên. Người dùng có thể phân biệt phiên đang chờ, đang xử lý, hoàn thành hoặc lỗi, đồng thời biết lý do khi mô hình chưa sẵn sàng. Luồng đề xuất qua chatbot dùng lại phần xử lý mô phỏng này.

Phạm vi hiện tại còn thiếu màn hình mô phỏng riêng trên app và cơ chế phục hồi tác vụ bền vững. Chất lượng mô hình và tốc độ suy luận cần được xác nhận theo phương pháp ở mục 3.6 và mức bằng chứng ở mục 3.7; khả năng chạy toàn bộ luồng ứng dụng với gói thực tế được kiểm thử tại mục 4.16. Mô phỏng phản ánh phản ứng của mô hình đối với thay đổi giả định, chưa đại diện cho quan hệ nhân quả khí tượng hoặc việc đồng bộ đầy đủ trạng thái khí quyển.

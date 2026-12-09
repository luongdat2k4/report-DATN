## 4.15. Phát triển module trợ lý thời tiết

### 4.15.1. Chức năng và phạm vi đã phát triển

Module bao phủ mục 2.13, hỗ trợ hỏi thời tiết, dự báo, không khí, cảnh báo, bão và lũ bằng ngôn ngữ tự nhiên. Người dùng đã đăng nhập có thể tạo, chọn, xem lại và xóa hội thoại trong thời hạn lưu bảy ngày. Tài khoản RESEARCHER hoặc ADMIN có thêm luồng đề xuất, xác nhận chạy mô phỏng và yêu cầu giải thích kết quả.

Web bố trí trợ lý trong khung chat nổi để người dùng hỏi ngay khi đang xem thông tin. App sử dụng màn hình hội thoại riêng với lịch sử, tin nhắn, trạng thái đang trả lời và thẻ xác nhận hành động. Cả hai nền tảng đều hỗ trợ tạo/chọn hội thoại, gửi câu hỏi và xác nhận hoặc hủy đề xuất mô phỏng.

### 4.15.2. Điều phối câu hỏi và tách nhiệm vụ của mô hình

Khi nhận câu hỏi, hệ thống xác định chủ đề, địa điểm và thời gian bằng sự kết hợp giữa luật và mô hình ngôn ngữ. Địa danh được đối chiếu với danh mục hệ thống để lựa chọn dữ liệu phù hợp. Trợ lý ghi nhớ ngữ cảnh cho câu hỏi tiếp nối và hỏi bổ sung khi chưa đủ thông tin.

Hệ thống tách hai nhiệm vụ của mô hình ngôn ngữ. Ollama với mô hình mặc định qwen2.5:3b hỗ trợ hiểu câu hỏi và trích thông số mô phỏng theo cấu trúc; dịch vụ mô hình ngôn ngữ tích hợp bên ngoài hỗ trợ diễn đạt từ bảng dữ liệu đã lấy. Khi thay đổi cấu hình nhà cung cấp, quy trình lấy dữ liệu nghiệp vụ vẫn được giữ ở hệ thống.

Sau khi hiểu yêu cầu, trợ lý truy vấn dịch vụ dự báo, bản đồ hoặc mô phỏng bằng quyền của chính người dùng. Dữ liệu được tổng hợp thành bảng thông tin trước khi diễn đạt câu trả lời. Vì vậy số liệu thời tiết đến từ dịch vụ nghiệp vụ, còn mô hình ngôn ngữ hỗ trợ cách trình bày và giao tiếp.

Khi dịch vụ diễn đạt không khả dụng hoặc phản hồi không đáp ứng điều kiện kiểm tra, hệ thống trả nội dung theo mẫu từ dữ liệu đã có. Cách dự phòng này giúp luồng tra cứu vẫn có thể cung cấp thông tin khi mô hình ngôn ngữ gặp lỗi; hệ thống đồng thời ghi nhận phản hồi được diễn đạt bằng mô hình hay bằng mẫu.

### 4.15.3. Giao diện hội thoại và xác nhận hành động

Web hiển thị lịch sử và tin nhắn trong khung chat, cho phép tiếp tục một hội thoại hoặc bắt đầu cuộc mới. Hình 61 dành cho một lượt hỏi có địa điểm và dữ liệu trả về.

> [CẦN CHỤP HÌNH 61: Web, khung trợ lý; hiển thị câu hỏi có địa điểm/thời gian và câu trả lời có dữ liệu. Nếu hỏi tiếp, giữ đủ lượt trước để thể hiện ngữ cảnh. Che tiêu đề hội thoại chứa thông tin riêng.]

*Hình 61: Giao diện trao đổi và tra cứu dữ liệu với trợ lý thời tiết trên web*

Trên app, người dùng mở danh sách để chọn hội thoại hoặc bắt đầu cuộc mới. Khi gửi câu hỏi, ứng dụng hiển thị trạng thái chờ và chặn gửi lặp trong lúc xử lý. Phản hồi thành công được đưa vào lịch sử; nếu gửi lỗi, giao diện báo để người dùng biết câu hỏi chưa hoàn tất xử lý.

Hình 62 minh họa hội thoại và hành động có xác nhận trên app.

> [CẦN CHỤP HÌNH 62: App; ghép (a) một lượt hỏi thời tiết và (b) thẻ đề xuất mô phỏng có thông số cùng nút xác nhận/hủy, nếu tài khoản có quyền. Thẻ đề xuất chưa chạy phải giữ đúng trạng thái chờ.]

*Hình 62: Giao diện trợ lý và thẻ xác nhận mô phỏng trên app*

### 4.15.4. Kiểm tra số liệu trước khi sử dụng câu trả lời

Một yêu cầu trọng tâm là hạn chế câu trả lời thêm số liệu không có trong nguồn. Trước khi hiển thị nội dung do mô hình diễn đạt, hệ thống kiểm tra độ dài, định dạng và các giá trị số; nếu không hợp lệ thì dùng nội dung dự phòng. Hàm acceptable trong bộ kiểm tra câu trả lời thể hiện bước này ở Đoạn code 3.

**Đoạn code 3: Kiểm tra câu trả lời trước khi hiển thị trong hội thoại**

~~~java
boolean acceptable(String answer, String allowedText) {
    String text = answer == null ? "" : answer.trim();
    return !text.isEmpty() && text.length() <= props.getLlm().getMaxAnswerChars()
            && !text.contains("```") && !text.startsWith("{") && supported(text, allowedText);
}
~~~

Bước kiểm tra số liệu được thực hiện bởi hàm supported, đối chiếu các số trong câu trả lời với câu hỏi và bảng dữ liệu nguồn, có chấp nhận một số cách làm tròn. Nếu xuất hiện số không được chấp nhận, hệ thống sử dụng nội dung dự phòng. Giới hạn là một số có trong nguồn vẫn có thể bị gắn nhầm chỉ số, địa điểm, thời gian hoặc đơn vị.

Bộ kiểm tra này giúp giảm số liệu không có căn cứ nhưng chưa đánh giá đầy đủ ý nghĩa của câu. Những trường hợp số đúng nhưng gắn sai ngữ cảnh, câu không chứa số hoặc hiểu sai yêu cầu vẫn cần kiểm thử riêng. Phần đánh giá phân biệt khả năng hiểu câu hỏi với khả năng diễn đạt câu trả lời.

### 4.15.5. Mô phỏng qua đề xuất có xác nhận

Khi nhận yêu cầu mô phỏng, trợ lý lập đề xuất gồm vùng, thời hạn và giá trị điều chỉnh. Người dùng đọc thẻ thông số rồi chọn xác nhận hoặc hủy. Giai đoạn đề xuất chưa tạo và chạy phiên, giúp người dùng có cơ hội kiểm tra cách hệ thống hiểu yêu cầu.

Hàm cốt lõi confirmAction kiểm tra người dùng sở hữu hội thoại, hành động còn chờ và quyền chạy mô phỏng. Khi hợp lệ, hệ thống tạo kịch bản, khởi chạy phiên và theo dõi trong khoảng thời gian cho phép. Trợ lý trả kết quả nếu đã hoàn thành, thông tin phiên nếu còn chạy hoặc lý do nếu thất bại; lựa chọn hủy kết thúc đề xuất mà không chạy.

Trạng thái hành động hội thoại và trạng thái phiên mô phỏng là hai khái niệm khác nhau. CONFIRMED có thể chỉ cho biết phiên đã được khởi chạy, không có nghĩa phiên đã COMPLETED. Trên app, do chưa có trang mô phỏng riêng, nội dung chat chưa cung cấp đầy đủ cách theo dõi và phân tích trực quan như trên web.

Việc xác nhận đồng thời từ nhiều yêu cầu vẫn cần được kiểm tra thêm để đánh giá khả năng tạo phiên trùng. Khóa nút trên giao diện giúp hạn chế thao tác lặp trong một màn hình nhưng chưa thay thế việc kiểm soát tiếp nhận hành động tại máy chủ.

### 4.15.6. Kết quả triển khai và giới hạn

Trợ lý đã cung cấp hội thoại và lịch sử trên cả web lẫn app, hỗ trợ hỏi dữ liệu thời tiết và đề xuất mô phỏng có xác nhận. Với những thao tác cần chờ mô hình, app cho phép thời gian nhận phản hồi đến 65 giây. Lịch sử được giữ trong bảy ngày để người dùng tiếp tục các cuộc trao đổi gần đây.

Phần mô phỏng qua chat cần tiếp tục xác nhận bằng phiên chạy với mô hình đã triển khai thực tế. Một số nội dung sau xác nhận hoặc hủy còn chỉ có tiếng Việt, chưa đồng nhất hoàn toàn với lựa chọn hai ngôn ngữ. Độ đúng của trợ lý cũng cần được đánh giá trên nhiều câu hỏi và tình huống, thay vì suy ra từ một cuộc hội thoại riêng.

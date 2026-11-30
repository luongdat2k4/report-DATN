## 1. Giới thiệu

### 1.1. Định nghĩa và tính chất cơ bản

Ứng dụng bản sao số thời tiết là một hệ thống kết hợp dữ liệu khí tượng, bản đồ tương tác và công cụ mô phỏng để theo dõi, dự báo thời tiết tại Việt Nam. Hệ thống phục vụ người dùng muốn tra cứu thời tiết hằng ngày, đồng thời hỗ trợ nhà nghiên cứu khảo sát dữ liệu và thử nghiệm các kịch bản thời tiết. Thông tin được trình bày theo địa điểm và thời gian, giúp người dùng dễ nhận biết thời tiết hiện tại cũng như sự thay đổi có thể xảy ra trong những giờ, ngày tiếp theo.

Ứng dụng không chỉ hiển thị các chỉ số dự báo. Người dùng có thể chọn khu vực quan tâm, xem dữ liệu trên bản đồ, theo dõi cảnh báo và tìm hiểu sự thay đổi của thời tiết qua các chuỗi số liệu. Với nhà nghiên cứu, hệ thống cung cấp thêm khả năng điều chỉnh một số tham số khí tượng để quan sát kết quả mô phỏng trong phạm vi mô hình cho phép.

Khái niệm **bản sao số** (Digital Twin) chỉ sự liên kết giữa đối tượng thực, mô hình số đại diện cho đối tượng đó và dữ liệu trao đổi giữa hai phía [1]. Trong đề tài này, đối tượng được quan sát là trạng thái thời tiết của từng khu vực. Các chỉ số như nhiệt độ, độ ẩm, lượng mưa, gió, khí áp và độ phủ mây được gắn với vị trí, thời điểm cụ thể để tạo nên cách biểu diễn số của trạng thái ấy. Việc kết hợp dữ liệu thực tế với mô hình tính toán cho phép hệ thống thể hiện thời tiết trên bản đồ và hỗ trợ thử nghiệm tình huống giả định. Đây cũng là hướng tiếp cận được nghiên cứu trong sáng kiến Destination Earth [2].

Ứng dụng gồm các nhóm chức năng chính sau:

- **Bản đồ thời tiết:**
  - Hiển thị các lớp dữ liệu như mây, gió, nhiệt độ và lượng mưa trên bản đồ Việt Nam.
  - Cho phép xem thông tin theo khu vực, từ phạm vi toàn quốc đến tỉnh, xã hoặc phường khi có dữ liệu tương ứng.
  - Cung cấp thêm thông tin về chất lượng không khí, biển, bão, lũ và cảnh báo thời tiết.
- **Dự báo theo vị trí:**
  - Cho phép tìm kiếm địa điểm hoặc dùng vị trí được người dùng cung cấp để xem thời tiết hiện tại.
  - Hiển thị dự báo theo giờ, dự báo trong 7 hoặc 10 ngày và đối chiếu một số chỉ số với ngày hôm trước.
  - Hỗ trợ lưu địa điểm quan tâm để thuận tiện theo dõi ở những lần sử dụng sau.
- **Mô phỏng kịch bản thời tiết:**
  - Cho phép nhà nghiên cứu chọn vùng, thời gian và điều chỉnh các tham số như nhiệt độ, độ ẩm, lượng mưa, gió, khí áp hoặc độ phủ mây.
  - Lưu kịch bản và phiên mô phỏng để xem lại kết quả theo giờ, theo khu vực và đối chiếu với số liệu quan trắc khi có dữ liệu phù hợp.
  - Việc chạy mô phỏng phụ thuộc vào mô hình AI đã được triển khai trong hệ thống.
- **Quản lý dữ liệu và tài khoản:**
  - Hỗ trợ tra cứu dữ liệu thu thập, quan trắc, nguồn dữ liệu và phiên bản mô hình; người có quyền phù hợp có thể xuất dữ liệu ra tệp Excel.
  - Cho phép người dùng quản lý tài khoản, địa điểm yêu thích và một số tùy chọn hiển thị theo nhu cầu cá nhân.

Các chức năng trên có một số tính chất nổi bật. Dữ liệu thời tiết được gắn với nguồn, địa điểm và thời điểm để phân biệt số liệu quan trắc với dự báo. Bản đồ giúp quan sát sự khác nhau giữa các khu vực, còn dự báo theo giờ và theo ngày cho thấy diễn biến theo thời gian. Kịch bản mô phỏng lưu lại tham số đầu vào và kết quả, giúp nhà nghiên cứu kiểm tra và so sánh các lần thử. Hệ thống sử dụng các dịch vụ phía máy chủ dùng chung, nhờ đó thông tin tài khoản và dữ liệu đã lưu có thể được truy cập qua các giao diện của ứng dụng.

### 1.2. Ứng dụng và phát triển

Đối với người dùng phổ thông, ứng dụng giúp việc theo dõi thời tiết gắn với địa điểm cụ thể hơn. Thay vì chỉ xem một con số chung cho cả vùng, người dùng có thể tìm vị trí quan tâm, xem dự báo theo giờ hoặc theo ngày, quan sát các lớp bản đồ và nhận biết cảnh báo liên quan. Những thông tin này hỗ trợ lựa chọn thời gian di chuyển, sinh hoạt và chuẩn bị cho các thay đổi của thời tiết.

Đối với nhà nghiên cứu khí tượng, ứng dụng cung cấp môi trường để xem dữ liệu, thiết lập giả thuyết và quan sát kết quả mô phỏng. Chẳng hạn, nhà nghiên cứu chọn một khu vực, thay đổi nhiệt độ hoặc lượng mưa trong giới hạn cho phép, sau đó xem kết quả theo từng giờ và so sánh với dữ liệu nền. Khi có quan trắc thực tế, kết quả còn có thể được đối chiếu để đánh giá sai số. Khả năng này giúp quá trình khảo sát kịch bản rõ ràng và dễ kiểm tra hơn.

Ứng dụng mang lại các giá trị thiết thực:

- Giúp người dùng tiếp cận thông tin thời tiết theo vị trí và thời điểm một cách trực quan.
- Hỗ trợ theo dõi dự báo và cảnh báo để chủ động sắp xếp hoạt động hằng ngày.
- Tạo điều kiện cho nhà nghiên cứu lưu, xem lại và đánh giá các kịch bản mô phỏng.
- Tập trung dữ liệu thời tiết, lịch sử mô phỏng và thông tin mô hình trong cùng một hệ thống để thuận tiện quản lý.

Về hướng phát triển, đề tài có thể mở rộng khả năng mô phỏng trực quan, giải thích kết quả dự báo và tương tác với bản đồ. Chatbot điều khiển mô phỏng bằng ngôn ngữ tự nhiên, mô phỏng ba chiều và xử lý ảnh vệ tinh đa mô thức là những định hướng được nêu trong mô tả dự án, cần được nghiên cứu và triển khai thêm. Dù mở rộng theo hướng nào, chất lượng dữ liệu đầu vào và việc đánh giá sai số vẫn là cơ sở để kết quả dự báo, mô phỏng có giá trị sử dụng.

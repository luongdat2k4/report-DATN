## 2. Lý do chọn đề tài

Đề tài được lựa chọn xuất phát từ bốn khía cạnh có quan hệ chặt chẽ với nhau: nhu cầu quan sát thời tiết theo không gian hành chính, nhu cầu dự báo gắn với từng vị trí cụ thể, nhu cầu mô phỏng giả định phục vụ nghiên cứu và nhu cầu quản trị dữ liệu – mô hình AI một cách có trách nhiệm. Mỗi khía cạnh dưới đây được trình bày theo ba phần: ý nghĩa, mục tiêu và tác động.

### 2.1. Quan sát thời tiết trên bản đồ theo đơn vị hành chính

- **Ý nghĩa:** Thời tiết có tính không gian rõ rệt, trong khi phần lớn người dùng lại suy nghĩ theo đơn vị hành chính mà mình đang sống. Một bản đồ thể hiện đồng thời nhiều lớp dữ liệu trên nền ranh giới tỉnh, xã, phường giúp chuyển số liệu khí tượng vốn trừu tượng thành thông tin gắn với địa bàn cụ thể. Giá trị của cách tiếp cận này càng cao khi Việt Nam vừa sắp xếp lại đơn vị hành chính, khiến nhu cầu tra cứu theo địa danh mới trở nên cấp thiết hơn.

- **Mục tiêu:** Xây dựng giao diện bản đồ toàn quốc hiển thị thời tiết thời gian thực theo dạng bản đồ nhiệt và bản đồ phân vùng, cho phép chuyển đổi giữa các lớp nhiệt độ, mây, gió, lượng mưa, độ ẩm, khí áp, tầm nhìn, tia cực tím, điểm sương, gió giật, dông và cảm nhận nhiệt. Bản đồ hỗ trợ thu nhỏ từ toàn quốc xuống cấp tỉnh và cấp xã, phường, đồng thời có thanh thời gian để xem diễn biến trong 24 giờ.

- **Tác động:** Người dùng phổ thông có thể trả lời nhanh câu hỏi "khu vực tôi ở đang thế nào và vài giờ tới sẽ ra sao" mà không cần đọc bảng số liệu. Cơ quan quản lý có thêm kênh quan sát trực quan phục vụ theo dõi diễn biến thời tiết trên địa bàn, còn nhà nghiên cứu có nền tảng chung để đối chiếu kết quả dự báo với thực tế theo cùng một hệ quy chiếu không gian.

### 2.2. Dự báo theo vị trí và đối chiếu với số liệu quan trắc

- **Ý nghĩa:** Dự báo chỉ có giá trị khi gắn với một vị trí và một mốc thời gian cụ thể. Người dùng cần biết nhiệt độ, khả năng mưa, hướng gió hay tia cực tím tại nơi mình đang đứng, tại nơi mình sẽ đến trong vài ngày tới, và quan trọng không kém là dự báo hôm qua có đúng với thực tế hay không. Việc đối chiếu dự báo với quan trắc giúp người dùng hình thành niềm tin có căn cứ vào thông tin nhận được, thay vì chỉ dựa vào cảm nhận.

- **Mục tiêu:** Cung cấp dự báo theo giờ cho ngày hiện tại, dự báo theo ngày cho 7 đến 10 ngày tiếp theo, dự báo cho vị trí do người dùng chia sẻ hoặc tự nhập, cùng chức năng tìm kiếm địa điểm và lưu các vị trí quan tâm. Hệ thống đồng thời lưu lại số liệu quan trắc của ngày trước để người dùng so sánh với dự báo đã phát hành.

- **Tác động:** Người dùng chủ động hơn trong việc lên kế hoạch đi lại, lao động ngoài trời hoặc bố trí công việc theo điều kiện thời tiết. Việc công khai đối chiếu dự báo và thực đo cũng tạo áp lực cải thiện chất lượng mô hình, đồng thời cung cấp dữ liệu đầu vào cho quá trình huấn luyện và hiệu chỉnh sai số về sau.

### 2.3. Mô phỏng kịch bản thời tiết bằng trí tuệ nhân tạo

- **Ý nghĩa:** Nghiên cứu khí tượng không chỉ dừng ở việc dự báo điều gì sẽ xảy ra, mà còn cần trả lời câu hỏi điều gì sẽ xảy ra nếu một điều kiện thay đổi. Năng lực mô phỏng giả định cho phép chuyển từ quan sát thụ động sang thử nghiệm chủ động, qua đó kiểm chứng giả thuyết về ảnh hưởng của nhiệt độ, độ ẩm, lượng mưa, tốc độ gió, khí áp và độ phủ mây đối với diễn biến thời tiết trong ngắn hạn.

- **Mục tiêu:** Xây dựng giao diện cho phép chọn phạm vi tác động theo tỉnh, theo vùng khí hậu hoặc bằng cách vẽ trực tiếp một vùng tùy chỉnh trên bản đồ; điều chỉnh sáu tham số khí tượng theo giá trị cộng thêm hoặc phần trăm; chạy mô phỏng tối đa 72 giờ và xem kết quả dưới dạng bản đồ, bảng số liệu theo tỉnh và biểu đồ theo giờ. Mỗi lần chạy được lưu thành một phiên có mã định danh, kèm khả năng đánh giá sai số so với số liệu quan trắc thực tế.

- **Tác động:** Nhà nghiên cứu rút ngắn đáng kể thời gian thử nghiệm vì không phải chuẩn bị môi trường tính toán phức tạp, đồng thời giữ được khả năng tái lập kết quả nhờ lịch sử kịch bản và phiên chạy. Kết quả mô phỏng còn là căn cứ để trao đổi giữa nhóm nghiên cứu và đơn vị vận hành khi cần đánh giá các phương án ứng phó với hiện tượng thời tiết cực đoan.

### 2.4. Quản lý dữ liệu khí tượng và phiên bản mô hình AI

- **Ý nghĩa:** Trong một hệ thống có sử dụng mô hình học sâu, kết quả chỉ thực sự có giá trị khi biết rõ dữ liệu nào đã được dùng, mô hình nào đã tạo ra kết quả và ai đã thực hiện thao tác. Việc quản lý tập trung nguồn dữ liệu, lượt thu thập, phiên bản mô hình và nhật ký thao tác là điều kiện để kết quả nghiên cứu có thể kiểm chứng và để hệ thống vận hành an toàn khi có nhiều vai trò người dùng.

- **Mục tiêu:** Cung cấp giao diện theo dõi các lượt thu thập dữ liệu theo nguồn và trạng thái, tra cứu số liệu quan trắc theo tỉnh và khoảng thời gian, xuất dữ liệu ra tệp Excel, quản lý danh sách nguồn dữ liệu kèm khả năng đồng bộ ngay, và quản lý vòng đời phiên bản mô hình AI từ bản nháp đến thử nghiệm, triển khai và ngừng sử dụng. Toàn bộ thao tác quản trị được ghi vào nhật ký.

- **Tác động:** Nhóm phát triển có thể thay thế một phiên bản mô hình mà không phải sửa mã nguồn dịch vụ, nhờ cơ chế nạp lại mô hình từ kho lưu trữ phiên bản. Nhà nghiên cứu có bằng chứng về nguồn gốc số liệu khi công bố kết quả, còn quản trị viên kiểm soát được ai đã thay đổi cấu hình, nguồn dữ liệu hoặc quyền truy cập.

### 2.5. Cảnh báo và thông báo gắn với vị trí, khung giờ sinh hoạt

- **Ý nghĩa:** Cảnh báo chỉ có ích khi đến đúng người, đúng nơi và đúng lúc. Một cảnh báo mưa lớn cho toàn quốc không hữu ích bằng một thông báo cho biết khung giờ đi làm của người dùng tại tỉnh đang sinh sống có khả năng gặp mưa. Việc đánh giá cảnh báo theo ngưỡng cụ thể của từng loại hiện tượng và theo vị trí quan tâm giúp giảm nhiễu thông tin, tăng khả năng phản ứng kịp thời.

- **Mục tiêu:** Xây dựng danh sách cảnh báo trong 48 giờ tới cho 34 đơn vị hành chính cấp tỉnh, phân loại theo mức và loại hiện tượng như nắng nóng, rét đậm, mưa lớn, gió mạnh, dông sét, sương mù, băng giá, biển động, bão và lũ sông. Hệ thống gửi thông báo theo các địa điểm yêu thích và vị trí mặc định, có cài đặt loại thông báo, mức tối thiểu và giờ yên lặng.

- **Tác động:** Người dùng giảm số thông báo không liên quan nhưng vẫn nhận được cảnh báo quan trọng đúng lúc, đặc biệt với các hiện tượng nguy hiểm. Về lâu dài, dữ liệu tương tác với thông báo là cơ sở để đánh giá hiệu quả của kênh cảnh báo và điều chỉnh ngưỡng cho phù hợp với từng địa phương.

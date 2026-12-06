## 4. Biểu đồ tuần tự

Phần này trình bày kịch bản tương tác và biểu đồ tuần tự của mười ba nhóm chức năng đã đặc tả tại mục 2. Biểu đồ thể hiện thứ tự gửi thông điệp giữa người dùng, giao diện và các đối tượng thực hiện chức năng. Các hình web mang hậu tố a, hình app mang hậu tố b; trợ lý thời tiết có thêm cặp hình cho đề xuất và xác nhận mô phỏng. Mỗi hình chọn một kịch bản tiêu biểu với điều kiện xác định, không thay thế toàn bộ luồng chính và luồng ngoại lệ của use case.

**Mức chi tiết và cách viết kịch bản**

Các sơ đồ được trình bày ở mức thiết kế tương tác giữa các đối tượng. Mỗi controller, service, repository hoặc client giữ vai trò chính có một đường sống riêng. Không gộp nhiều lớp có trách nhiệm khác nhau thành một đối tượng tên “Dịch vụ xử lý” hoặc “Kho dữ liệu”. Phương thức của interface service được thực thi bởi lớp tương ứng trong package service/impl/; tên interface trên hình biểu thị đối tượng được sử dụng qua interface đó.

Mũi tên gọi ghi một phương thức của đối tượng nhận, kèm tham số tiêu biểu. Ví dụ: AuthController → AuthService: `register(request)`; AuthService → UserRepository: `existsByEmail(email)`. Vì tên lớp đã được ghi ở đường sống, nhãn thông điệp không cần lặp tiền tố tên lớp. Không ghép nhiều lời gọi bằng dấu chấm phẩy. Dấu ba chấm chỉ lược bớt tham số, không đại diện cho một chuỗi lời gọi.

Kịch bản bằng lời ghi rõ đối tượng gửi, phương thức được gọi và đối tượng nhận. Trong báo cáo này, mỗi thông điệp được đánh số thành một bước, kể cả phản hồi và giao tác vụ nền, để đối chiếu với số tự động trên hình. Đây là quy ước trình bày của báo cáo. Ghi chú, khối điều khiển và thanh thực thi không được tính là thông điệp. Số thứ tự ở các nhánh song song chỉ thể hiện thứ tự trình bày, không ép các nhánh chạy nối tiếp.

Thông điệp trả về ghi kết quả, trạng thái hoặc dữ liệu được trả; không đặt thành một lời gọi phương thức mới. Phương thức trả void có thể có phản hồi “Hoàn tất” để thể hiện việc trả quyền điều khiển. Mũi tên tự gọi chỉ dùng khi đối tượng thực thi một phương thức của chính nó, kể cả phương thức nội bộ của lớp triển khai. Các phép gán, tính toán, kiểm tra và ánh xạ không cần triển khai thành tương tác riêng được diễn giải bằng ghi chú. Không bổ sung một phương thức giả chỉ để đặt tên cho thao tác.

Mỗi hình lược bỏ các chi tiết phụ như getter/setter, mapper, tiện ích mã hóa, truy vấn phụ để dựng DTO và một số kiểm tra đã nêu trong điều kiện. Việc lược bỏ không làm thay đổi đối tượng chịu trách nhiệm cho các lời gọi được vẽ. Đặc biệt, TokenService lưu refresh token trong issueTokens(...); AuthService và các service quản lý tài khoản gọi AuditLogService.record(...), dịch vụ nhật ký mới gọi AuditLogRepository.

**Giao tiếp HTTP và tác vụ nền**

Yêu cầu từ web hoặc từ service Flutter đến backend được ghi bằng phương thức controller nhận yêu cầu. Đây là biểu diễn lời gọi ở mức thiết kế sau khi định tuyến HTTP, không có nghĩa JavaScript hoặc Dart gọi trực tiếp đối tượng Java trong cùng tiến trình. API Gateway, thư viện HTTP và bộ lọc bảo mật được lược bỏ. JWT, vai trò và quyền sở hữu vẫn được kiểm tra trước nghiệp vụ được bảo vệ; chức năng công khai không bắt buộc có JWT.

Trong giao tiếp backend với ai-engine hoặc dịch vụ phối hợp, sơ đồ tách lớp client khỏi dịch vụ nhận. Service gọi phương thức của client; client gửi yêu cầu HTTP tới đường sống dịch vụ và trả dữ liệu về bên gọi. Đường sống dịch vụ từ xa có thể biểu diễn một dịch vụ hoàn chỉnh: các controller/service/repository bên trong dịch vụ đó nằm ngoài phạm vi hình. LlmClient là lớp giao tiếp mô hình ngôn ngữ; chi tiết HTTP và nhà cung cấp mô hình được lược bỏ.

Tác vụ mô phỏng và sinh Excel chạy nền được giao bằng mũi tên bất đồng bộ. Mã phiên hoặc mã công việc được trả về trước khi chờ kết quả hoàn tất. Các hình minh họa lượt theo dõi nhận trạng thái COMPLETED; tác vụ và các lượt theo dõi có thể xen kẽ trong thực tế. Luồng xác nhận mô phỏng qua trợ lý thể hiện vòng kiểm tra trạng thái và giả thiết phiên hoàn tất trong thời gian chờ. Lỗi, hết thời gian chờ hoặc chưa hoàn tất được xử lý theo use case, không mặc định mọi phiên đều hoàn thành ngay.

**Đối tượng tham gia và cách chọn ký hiệu**

| Đối tượng | Loại UML / ký hiệu khi vẽ | Cách hiểu |
|---|---|---|
| Người dùng | Actor | Tác nhân bên ngoài hệ thống, khác model User lưu trong MongoDB. |
| Giao diện web hoặc Flutter | Boundary | Nhận thao tác và hiển thị phản hồi. |
| Controller, service, agent, trạng thái màn hình hoặc repository phía app | Control theo quy ước báo cáo | Điều phối xử lý; bảng riêng của mỗi hình chỉ rõ đối tượng và tầng. |
| Repository backend | Lifeline, ghi «repository» | Đối tượng truy cập dữ liệu cụ thể, không đồng nhất với model hoặc MongoDB. |
| Client HTTP | Lifeline, ghi «client» | Đối tượng cung cấp phương thức gọi dịch vụ từ xa. Service Flutter được đánh dấu riêng là thành phần phía thiết bị. |
| GeoCache | Lifeline, ghi «cache» | Lớp truy cập bộ nhớ đệm Hazelcast; getJson(...) là phương thức của GeoCache. |
| Dịch vụ phối hợp, ai-engine | Lifeline, ghi «service» | Đầu nhận HTTP, có thể lược bỏ thiết kế bên trong dịch vụ ở hình đang xét. |
| Model miền nghiệp vụ | Entity khi tham gia trực tiếp | Ví dụ user:User hoặc session:SimulationSession; không bắt buộc thêm đường sống cho mọi model được truyền làm tham số. |
| Lưu trữ cục bộ, tệp, định vị hoặc chia sẻ | Lifeline / Boundary tùy vai trò | Dùng tên lớp hoặc đối tượng thực tế tiếp nhận phương thức, không đặt tên hàm thư viện lên một kho dữ liệu trừu tượng. |

Khi vẽ bằng Visual Paradigm, có thể đặt tên đối tượng dạng authController:AuthController, authService:AuthServiceImpl hoặc userRepository:UserRepository. Tên lớp/interface viết gọn trên các hình dùng để nhận biết kiểu của đối tượng, không hàm ý lời gọi phương thức tĩnh. Các nhãn «repository», «client», «cache» và «service» là quy ước nhận biết vai trò, không phải những loại phần tử UML mới bắt buộc.

Trong Mermaid, actor tạo tác nhân; các đường sống khác dùng participant có nhãn vai trò. Mũi tên liền biểu thị lời gọi, nét đứt biểu thị phản hồi và mũi tên bất đồng bộ biểu thị giao tác vụ nền. Khối par mô tả các lời gọi đồng thời đã được xác định trong code; opt là nhánh tùy chọn và loop là tương tác lặp. Mỗi mã PlantUML tương ứng giữ cùng đối tượng, thông điệp và thứ tự với Mermaid.

**Phạm vi dữ liệu và đối chiếu thiết kế**

Các repository backend truy cập MongoDB bên trong lớp triển khai; sơ đồ không vẽ thêm một mũi tên MongoDB cho mỗi thao tác repository. authen-service sử dụng weather_auth_db; service1, service2, simulation-service và chatbot-service sử dụng weather_db theo cấu hình mặc định. Cùng database không đồng nghĩa cùng trách nhiệm ghi mọi collection. Các repository Flutter giữ trạng thái/gọi service HTTP, không phải repository Spring truy cập MongoDB.

Biểu đồ lớp tại mục 1.3 mô tả các model dữ liệu miền nghiệp vụ và quan hệ giữa chúng; không phải biểu đồ lớp thiết kế đầy đủ của controller/service/repository. Các bảng đối tượng ở mục 4.1–4.13 bổ sung ánh xạ lớp tham gia tương tác. Tên phương thức được đối chiếu với mã nguồn và interface tương ứng; không gán phương thức service vào model dữ liệu chỉ để xuất hiện trong mục 1.3. Phạm vi, quyền, điều kiện và kết quả vẫn phải thống nhất với use case và biểu đồ hoạt động.

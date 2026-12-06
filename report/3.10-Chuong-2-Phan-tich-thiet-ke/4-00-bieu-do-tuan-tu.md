## 4. Biểu đồ tuần tự

Phần này trình bày kịch bản tương tác và biểu đồ tuần tự cho mười ba nhóm chức năng đã đặc tả tại mục 2. Nếu biểu đồ hoạt động ở mục 3 nhấn mạnh các nhánh xử lý nghiệp vụ, biểu đồ tuần tự thể hiện thứ tự gửi yêu cầu và nhận phản hồi giữa người dùng, giao diện, bộ điều khiển, dịch vụ xử lý và kho dữ liệu. Mỗi mục xác định mục tiêu, điều kiện, kịch bản chính, luồng thay thế và kết quả của một tình huống tiêu biểu. Các tương tác giữa thành phần được trình bày theo lời gọi hàm trong mã nguồn.

Mục 2 đặc tả cùng module với các kịch bản web và app riêng; mục 4 tiếp tục tách hai nền tảng để diễn giải thứ tự tương tác. Mỗi hình web mang hậu tố a, hình app tương ứng mang hậu tố b; riêng trợ lý có hai cặp hình cho hỏi đáp và xác nhận mô phỏng. Mỗi module dưới đây nêu rõ phạm vi đối chiếu, nhánh được vẽ và nhánh chỉ dẫn chiếu; việc không vẽ riêng một thao tác không có nghĩa thao tác bị loại khỏi use case. Điều kiện, quyền truy cập, dữ liệu và kết quả ở hai mục phải thống nhất.

Kịch bản trên web và app được viết theo đúng thứ tự thông điệp của biểu đồ: mỗi mũi tên là một bước, kể cả lời gọi nội bộ, phản hồi và giao tác vụ nền; số bước tương ứng với số tự động trong hình. Các ký hiệu nguồn và đích được giải thích trong bảng đối tượng. Nhánh điều kiện, nhánh tùy chọn, vòng lặp và luồng song song được chú thích tại bước tương ứng; các dòng điều khiển và ghi chú không được tính thành thông điệp. Số thứ tự trong khối song song thể hiện thứ tự trình bày, không buộc hai nhánh thực thi nối tiếp.

Thông điệp giữa các thành phần ghi tên hàm và tham số tiêu biểu, chẳng hạn `AuthController.register(request)`, `AuthService.register(request)` hoặc `UserRepository.insert(user)`. Tên lớp đứng trước tên hàm dùng để xác định thành phần chịu trách nhiệm, không hàm ý phương thức tĩnh. Dấu `...` lược bớt tham số để sơ đồ dễ đọc; dấu chấm phẩy nhóm các lời gọi nối tiếp, còn dấu `/` giữa các lời gọi biểu thị lựa chọn theo thao tác hoặc loại dữ liệu. Khi nhiều lớp được gộp trên một đường sống, các tên hàm được ghi kèm tên lớp để phân biệt. Các lời gọi tới dịch vụ phối hợp có thể dùng tên hàm của lớp client đang thực hiện giao tiếp. Đường dẫn và phương thức HTTP được triển khai bên trong các hàm giao tiếp nên không ghi lại trên mũi tên. Thao tác của người dùng, dữ liệu trả về và điều kiện rẽ nhánh vẫn diễn đạt bằng tiếng Việt; các bước cập nhật trạng thái không có hàm riêng được ghi bằng phép gán tương ứng trong code.

Các sơ đồ sử dụng ký pháp Mermaid `sequenceDiagram`. Mũi tên liền biểu thị lời gọi, mũi tên nét đứt biểu thị phản hồi; lời gọi tới tác vụ nền dùng mũi tên bất đồng bộ. Khối `alt` mô tả các trường hợp loại trừ nhau, `opt` là nhánh tùy chọn, `loop` là tương tác lặp và `par` thể hiện các luồng có thể diễn ra đồng thời. Dòng thông điệp được đánh số tự động để thuận tiện đối chiếu khi thuyết minh.

Trong các sơ đồ, yêu cầu HTTP từ web hoặc từ service phía app đến bộ điều khiển đi qua API Gateway. Để hạn chế số đường sống, Gateway và các bộ lọc bảo mật không được vẽ lặp lại trong từng hình. Với chức năng yêu cầu đăng nhập, JWT được kiểm tra tại cổng và dịch vụ đích; vai trò và quyền sở hữu được kiểm tra ở lớp xử lý tương ứng. Yêu cầu không hợp lệ kết thúc trước các thao tác nghiệp vụ được bảo vệ. Các chức năng công khai không bắt buộc có JWT.

Đường sống “Kho dữ liệu” gộp các repository của module và dữ liệu MongoDB mà chúng quản lý; thông điệp tới đường sống này biểu thị truy vấn hoặc cập nhật qua repository. Riêng luồng cảnh báo ghi rõ việc gộp cả bộ nhớ đệm Hazelcast, vì snapshot cảnh báo không phải một collection MongoDB riêng. Một đường sống dịch vụ có thể đại diện cho nhiều dịch vụ phối hợp trong cùng module, được xác định trong bảng đối tượng của từng sơ đồ. Mô hình AI, dịch vụ gửi thông báo và kho tệp được tách riêng khi tham gia trực tiếp vào kịch bản. Bộ nhớ đệm và các tác vụ thu thập định kỳ được lược giản nếu không làm thay đổi luồng tương tác đang phân tích.

Trong biểu đồ app, UI là màn hình Flutter, còn M là nhóm xử lý phía thiết bị: repository/trạng thái màn hình và service gọi HTTP. Repository của app giữ trạng thái và gọi API, khác repository Spring truy cập MongoDB tại đường sống D. Khi cần, L thể hiện lưu trữ cục bộ, G thể hiện định vị hoặc xác thực Google trên thiết bị, H là bảng chia sẻ hệ điều hành. Tên viết tắt được giải thích riêng trong bảng đối tượng của mỗi module. Việc cùng gọi một API không làm cho trình tự giao diện web và app trở thành một luồng chung.

**Phân loại các đối tượng tham gia**

Mỗi đối tượng tham gia có một đường sống, biểu thị sự hiện diện của đối tượng hoặc thành phần trong quá trình tương tác. Các ký hiệu `U`, `UI`, `C`, `S`, `D` chỉ là tên rút gọn để viết sơ đồ, không phải tên lớp có sẵn trong mã nguồn. Tên hiển thị có thể đại diện cho một đối tượng cụ thể hoặc một nhóm thành phần cùng trách nhiệm; các bảng ở mục 4.1–4.13 chỉ rõ loại UML cần chọn và cách ánh xạ về code. Trong phạm vi các hình này, Controller và Service được quy ước là Control; giao diện người dùng là Boundary. Đây là quy ước phân tích của báo cáo, không phải kiểu do Spring tự gán cho lớp.

| Ký hiệu / đối tượng | Loại UML cần chọn khi vẽ | Thuộc thành phần hoặc tầng nào? | Vai trò trong tương tác |
|---|---|---|---|
| `U` — Người dùng | **Actor** | Tác nhân ở ngoài hệ thống | Khởi tạo yêu cầu và nhận kết quả; không phải lớp Java hay bản ghi `User` trong cơ sở dữ liệu. |
| `UI` — Giao diện | **Boundary** | Tầng trình bày của web hoặc ứng dụng di động; vai trò boundary | Nhận thao tác, gửi yêu cầu HTTP và hiển thị phản hồi. Không truy cập MongoDB trực tiếp. |
| `C` — Bộ điều khiển / API | **Control** | Package `controller/` của dịch vụ backend; đầu mối giao tiếp API | Tiếp nhận yêu cầu, kiểm tra dữ liệu đầu vào và chuyển tới service. Nhãn “API” ở đây biểu thị bộ điều khiển phía máy chủ. |
| `S` — Dịch vụ xử lý | **Control** | Tầng nghiệp vụ, gồm interface ở `service/` và lớp thực thi tại `service/impl/`; vai trò control | Kiểm tra quy tắc, điều phối repository, client và các dịch vụ phối hợp; dựng kết quả nghiệp vụ. |
| `D` — Kho dữ liệu / kho hội thoại | **Lifeline thường** — nhóm Repository/Database | Nhóm tầng truy cập dữ liệu `repository/` và hạ tầng lưu trữ MongoDB | Biểu diễn gộp thao tác đọc/ghi qua repository. Trong luồng cảnh báo, nhãn có thêm Hazelcast để thể hiện bộ nhớ đệm được gộp. |
| `W` — Tác vụ nền | **Control** | Thành phần xử lý bất đồng bộ trong `simulation-service` | Thực thi mô phỏng hoặc sinh Excel bằng executor; tách khỏi thời gian chờ của yêu cầu khởi chạy. |
| `AI` — ai-engine | **Lifeline thường**, ghi `«service»` | Dịch vụ suy luận Python FastAPI do dự án triển khai | Nhận yêu cầu mô phỏng và trả kết quả; được Java backend gọi qua client HTTP. |
| `LLM` — Dịch vụ mô hình ngôn ngữ | **Lifeline thường**, ghi `«service»` | Được nhóm agent hoặc luồng dự phòng của `chatbot-service` gọi | Hỗ trợ hiểu câu hỏi, chọn công cụ hoặc diễn đạt; không phải nguồn số liệu thời tiết. |
| `SIM` / `API` — Dịch vụ phối hợp | **Lifeline thường**, ghi `«service»` | Các dịch vụ backend khác của chính hệ thống | `SIM` là `simulation-service`; `API` trong sơ đồ hỏi đáp là `service1` và `service2`. Chúng có controller, service và repository riêng. |
| `F` — Kho tệp Excel | **Lifeline thường** — kho tệp | Hệ thống tệp tại thư mục được cấu hình cho xuất dữ liệu | Lưu nội dung `.xlsx`; MongoDB chỉ lưu thông tin yêu cầu xuất, đường dẫn và trạng thái. |
| `J` — Nghiệp vụ phát sinh thông báo | **Control** — đối tượng nghiệp vụ gộp | Nhóm tác vụ hoặc dịch vụ bên trong backend | Tạo sự kiện để phân phối thông báo; là tên gộp theo vai trò, không phải tên một lớp cụ thể. |
| `FCM` — Firebase Cloud Messaging | **Lifeline thường**, ghi `«service»` | Dịch vụ bên ngoài hệ thống | Chuyển thông báo đẩy tới thiết bị; backend giao tiếp qua `FcmClient`. |

**Hướng dẫn chọn đối tượng trong Visual Paradigm**

- **Actor:** dùng cho người dùng khởi tạo tương tác.
- **Boundary:** dùng cho form, trang hoặc màn hình; ví dụ `formDangKy` hay `khungChat`.
- **Control:** dùng cho controller, service và tác vụ điều phối; ví dụ `authController:AuthController`, `authService:AuthServiceImpl`.
- **Entity:** dùng khi cần biểu diễn một đối tượng dữ liệu miền nghiệp vụ tham gia trực tiếp; ví dụ `user:User` hoặc `session:SimulationSession`. Entity không đồng nghĩa với repository hoặc toàn bộ MongoDB. Các sơ đồ hiện tại chủ yếu biểu diễn truy cập dữ liệu qua repository nên không vẽ riêng mọi model.
- **Lifeline thông thường:** dùng cho repository, database, kho tệp và dịch vụ phối hợp. Có thể ghi thêm `«repository»`, `«database»` hoặc `«service»` để chỉ vai trò. Các nhãn này là chú thích stereotype theo quy ước, không phải loại phần tử mới bắt buộc của UML. Nếu công cụ có biểu tượng Database thì có thể dùng cho MongoDB.

Ví dụ khi dựng sơ đồ đăng ký chi tiết: **Người dùng (Actor) → Form đăng ký (Boundary) → AuthController (Control) → AuthService (Control) → UserRepository (Lifeline, `«repository»`) → MongoDB (Lifeline, `«database»`)**. Đây là minh họa cách chọn đối tượng; một đăng ký đầy đủ còn tương tác với các repository mật khẩu, token và nhật ký.

Trong mã Mermaid, `actor` tạo ký hiệu tác nhân; các đối tượng còn lại vẫn được khai báo bằng `participant`. Nhãn `«boundary»`, `«control»` và `«service»` được thêm vào tên hiển thị để nhận biết khi vẽ lại. Nhãn này không làm Mermaid tự chuyển participant sang biểu tượng Boundary hoặc Control như trong công cụ UML chuyên dụng.

**Cách hiểu đối tượng “Kho dữ liệu”**

Ví dụ ở module đăng ký tài khoản, đường sống `D` đại diện cho `UserRepository`, `UserCredentialRepository`, `RefreshTokenRepository` và `AuditLogRepository` trong `authen-service`, cùng các collection `users`, `user_credentials`, `refresh_tokens`, `audit_logs` trong cơ sở dữ liệu `weather_auth_db`. Thông điệp `UserRepository.insert(user); UserCredentialRepository.insert(credential)` từ `S` tới `D` thể hiện dịch vụ gọi lần lượt các repository để ghi dữ liệu. `D` không phải một lớp Java tên `KhoDuLieu`, cũng không phải một collection duy nhất.

Trong phân loại boundary–control–entity, các model như `User`, `SimulationSession` hoặc `ChatMessage` là đối tượng dữ liệu miền nghiệp vụ (entity theo vai trò phân tích). Trong code MongoDB của dự án, chúng được tổ chức trong package `model/` và có thể ánh xạ bằng `@Document`. Repository là thành phần truy cập các model đã lưu; cơ sở dữ liệu là hạ tầng lưu trữ. Vì vậy không đồng nhất cả đường sống `D` với riêng một entity. Nếu cần sơ đồ ở mức chi tiết triển khai, có thể tách `D` thành các đường sống repository và MongoDB; các hình trong chương này dùng cách gộp để giữ khả năng đọc.

Các tên cơ sở dữ liệu trong bảng đối tượng là cấu hình mặc định của dự án: `authen-service` dùng `weather_auth_db`; `service1`, `service2`, `simulation-service` và `chatbot-service` dùng `weather_db`. Việc cùng dùng một database không có nghĩa các dịch vụ có cùng trách nhiệm ghi mọi collection. Các bảng chỉ liệt kê thành phần tiêu biểu phục vụ kịch bản đang xét, không phải toàn bộ phụ thuộc của module. Một số đường sống API hoặc dịch vụ gộp nhiều lớp; trên thực tế, từng thao tác được chuyển tới đúng lớp và dịch vụ chịu trách nhiệm.

### 4.13. Module trao đổi với trợ lý thời tiết

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.13 và biểu đồ hoạt động tại mục 3.13.

**Luồng trên web**

Chức năng tại mục 2.13 được trình bày bằng hai kịch bản: hỏi đáp dữ liệu thời tiết và đề xuất, xác nhận mô phỏng. Hai kịch bản dùng chung hội thoại của tài khoản nhưng có điều kiện phân quyền và tác động dữ liệu khác nhau.

**Phạm vi biểu đồ:** Người dùng hỏi dự báo thời tiết của một địa điểm xác định trong hội thoại đang mở và nhận câu trả lời có dữ liệu thực tế. Người dùng yêu cầu một mô phỏng hợp lệ, xem thẻ đề xuất và xác nhận để nhận kết quả mô phỏng trong hội thoại.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Khung hội thoại trợ lý thời tiết trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API của `chatbot-service` | `ChatController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Nghiệp vụ chatbot-service | `ChatServiceImpl / ChatAgent / AgentToolExecutor / ChatService / SimulationProposer / SimulationActionRunner`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `chatbot-service` và MongoDB `weather_db` | `ChatConversationRepository`, `ChatMessageRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |
| LLM | **Lifeline thường, «service»** | Dịch vụ mô hình ngôn ngữ | Chọn công cụ dự báo và diễn đạt câu trả lời từ dữ liệu công cụ. |
| API | **Lifeline thường**, ghi `«service»` | Các dịch vụ `service1` và `service2` của hệ thống | `WeatherPlatformClient` lấy dữ liệu dự báo theo ngày và theo giờ từ service2. |
| SIM | **Lifeline thường**, ghi `«service»` | Dịch vụ `simulation-service` của hệ thống | `WeatherPlatformClient` gọi danh mục tham số/giới hạn, tạo kịch bản, chạy, lấy trạng thái và kết quả bằng token người dùng. Việc suy luận trong ai-engine nằm sau dịch vụ này, không do chatbot truy cập repository mô phỏng trực tiếp. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Kịch bản A trên web — hỏi đáp dự báo thời tiết thành công**

**Mục tiêu và điều kiện:** Người dùng hỏi dự báo thời tiết của một địa điểm xác định trong hội thoại đang mở và nhận câu trả lời có dữ liệu thực tế. Người dùng đã đăng nhập, hội thoại thuộc tài khoản, câu hỏi đủ địa điểm và thời gian; agent và mô hình ngôn ngữ khả dụng, dịch vụ dự báo có dữ liệu đầy đủ.

**Kịch bản trên web:**

1. Người dùng chọn hội thoại và hỏi dự báo của một địa điểm trên giao diện.
2. Giao diện gọi hàm "`ChatController.sendMessage(...)`" để gửi tin nhắn kèm JWT.
3. Bộ điều khiển gọi hàm "`ChatService.sendMessage(...)`" để xử lý câu hỏi.
4. Dịch vụ xử lý gọi hàm "`ChatConversationRepository.findByIdAndUserId(conversationId, userId)`" để đọc hội thoại theo mã và chủ sở hữu.
5. Kho dữ liệu trả hội thoại thuộc tài khoản cho dịch vụ xử lý.
6. Dịch vụ xử lý gọi hàm "`ChatMessageRepository.save(userMessage)`" để lưu tin nhắn USER.
7. Dịch vụ xử lý thực hiện lời gọi "`ChatServiceImpl.answer(...)`" để điều phối agent, dùng luồng luật khi agent không khả dụng.
8. Dịch vụ xử lý gọi hàm "`LlmClient.chat(...)`" để chọn công cụ lấy dự báo phù hợp với câu hỏi.
9. Dịch vụ mô hình ngôn ngữ trả lời gọi công cụ dự báo cho dịch vụ xử lý.
10. Dịch vụ xử lý thực hiện lời gọi "`AgentToolExecutor.execute(...)`" để thực thi công cụ dự báo cho địa điểm đã xác định.
11. Dịch vụ xử lý gọi các hàm "`WeatherPlatformClient.getDailyForecast(...)`", "`WeatherPlatformClient.getHourlyForecast(...)`" để lấy dữ liệu dự báo ngày và giờ của địa điểm.
12. Dịch vụ dự báo trả dữ liệu dự báo ngày và giờ cho dịch vụ xử lý.
13. Dịch vụ xử lý gọi hàm "`LlmClient.complete(...)`" để diễn đạt câu trả lời từ dữ liệu dự báo đã truy vấn.
14. Dịch vụ mô hình ngôn ngữ trả câu trả lời dựa trên dữ liệu dự báo cho dịch vụ xử lý.
15. Dịch vụ xử lý thực hiện lời gọi "`ChatAgent.finish(...)`" để kiểm tra câu trả lời dựa trên dữ liệu công cụ.
16. Dịch vụ xử lý gọi các hàm "`ChatMessageRepository.save(assistantMessage)`", "`ChatConversationRepository.save(conversation)`" để lưu ASSISTANT và cập nhật ngữ cảnh hội thoại.
17. Kho dữ liệu trả hội thoại và tin nhắn sau cập nhật cho dịch vụ xử lý.
18. Dịch vụ xử lý trả cặp tin nhắn và hội thoại mới nhất cho bộ điều khiển.
19. Bộ điều khiển trả phản hồi của trợ lý cho giao diện.
20. Giao diện hiển thị câu trả lời dự báo cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Khung hội thoại trợ lý thời tiết trên web
    participant C as «control» ChatController
    participant S as «control» ChatServiceImpl / ChatAgent / AgentToolExecutor
    participant D as Repository hội thoại / weather_db (Lifeline gộp)
    participant LLM as «service» Dịch vụ mô hình ngôn ngữ
    participant API as «service» Dịch vụ dự báo service2
    U->>UI: Chọn hội thoại và hỏi dự báo của một địa điểm
    UI->>C: ChatController.sendMessage(...)
    C->>S: ChatService.sendMessage(...)
    S->>D: ChatConversationRepository.findByIdAndUserId(conversationId, userId)
    D-->>S: Hội thoại thuộc tài khoản
    S->>D: ChatMessageRepository.save(userMessage)
    S->>S: ChatServiceImpl.answer(...)
    S->>LLM: LlmClient.chat(...)
    LLM-->>S: Lời gọi công cụ dự báo
    S->>S: AgentToolExecutor.execute(...)
    S->>API: WeatherPlatformClient.getDailyForecast(...)#59; WeatherPlatformClient.getHourlyForecast(...)
    API-->>S: Dữ liệu dự báo ngày và giờ
    S->>LLM: LlmClient.complete(...)
    LLM-->>S: Câu trả lời dựa trên dữ liệu dự báo
    S->>S: ChatAgent.finish(...)
    S->>D: ChatMessageRepository.save(assistantMessage)#59; ChatConversationRepository.save(conversation)
    D-->>S: Hội thoại và tin nhắn sau cập nhật
    S-->>C: Cặp tin nhắn và hội thoại mới nhất
    C-->>UI: Phản hồi của trợ lý
    UI-->>U: Hiển thị câu trả lời dự báo
```

**Hình 32a: Biểu đồ tuần tự hỏi đáp dự báo thời tiết trên web**

**Mã PlantUML tương ứng:**

```plantuml
@startuml
skinparam dpi 100
skinparam backgroundColor White
skinparam shadowing false
skinparam defaultFontName Arial
skinparam defaultFontSize 14
skinparam BoxPadding 5
skinparam MaxMessageSize 150
skinparam RoundCorner 12
skinparam responseMessageBelowArrow true

skinparam sequence {
    ArrowColor Black
    ArrowThickness 1
    ArrowFontSize 13
    ArrowFontColor Black
    ActorBackgroundColor #87CEEB
    ActorBorderColor #407B91
    ActorFontSize 14
    ParticipantBackgroundColor #87CEEB
    ParticipantBorderColor #407B91
    ParticipantFontColor Black
    ParticipantFontSize 14
    ParticipantBorderThickness 1
    LifeLineBorderColor Black
    LifeLineBackgroundColor #E8F5FC
    LifeLineBorderThickness 1
    GroupBackgroundColor White
    GroupBorderColor Black
    GroupBorderThickness 1
    GroupHeaderFontSize 13
    GroupFontSize 13
    GroupFontColor Black
    GroupHeaderFontColor Black
    DividerBackgroundColor White
    DividerBorderColor Black
    MessageAlign center
}

hide footbox
autonumber
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng" as U
participant "«boundary»\nKhung hội thoại trợ lý thời\ntiết trên web" as UI
participant "«control»\nChatController" as C
participant "«control»\nChatServiceImpl / ChatAgent\n/ AgentToolExecutor" as S
participant "Repository hội thoại /\nweather_db (Lifeline gộp)" as D
participant "«service»\nDịch vụ mô hình ngôn ngữ" as LLM
participant "«service»\nDịch vụ dự báo service2" as API
U -> UI : Chọn hội thoại và hỏi dự báo của một địa\nđiểm
UI -> C : ChatController.sendMessage(...)
C -> S : ChatService.sendMessage(...)
S -> D : ChatConversationRepository.findByIdAndUserId(conversationId, userId)
activate D
D --> S : Hội thoại thuộc tài khoản
deactivate D
S -> D : ChatMessageRepository.save(userMessage)
activate S
S -> S : ChatServiceImpl.answer(...)
deactivate S
S -> LLM : LlmClient.chat(...)
activate LLM
LLM --> S : Lời gọi công cụ dự báo
deactivate LLM
activate S
S -> S : AgentToolExecutor.execute(...)
deactivate S
S -> API : WeatherPlatformClient.getDailyForecast(...);\nWeatherPlatformClient.getHourlyForecast(...)
activate API
API --> S : Dữ liệu dự báo ngày và giờ
deactivate API
S -> LLM : LlmClient.complete(...)
activate LLM
LLM --> S : Câu trả lời dựa trên dữ liệu dự báo
deactivate LLM
activate S
S -> S : ChatAgent.finish(...)
deactivate S
S -> D : ChatMessageRepository.save(assistantMessage);\nChatConversationRepository.save(conversation)
activate D
D --> S : Hội thoại và tin nhắn sau cập nhật
deactivate D
S --> C : Cặp tin nhắn và hội thoại mới nhất
C --> UI : Phản hồi của trợ lý
UI --> U : Hiển thị câu trả lời dự báo
@enduml
```

**Kịch bản B trên web — đề xuất và xác nhận mô phỏng**

**Mục tiêu và điều kiện:** Người dùng yêu cầu một mô phỏng hợp lệ, xem thẻ đề xuất và xác nhận để nhận kết quả mô phỏng trong hội thoại. Tài khoản có quyền RESEARCHER hoặc ADMIN, hội thoại thuộc tài khoản; thông số đề xuất hợp lệ, thẻ ở trạng thái PENDING và việc tạo, chạy mô phỏng hoàn tất trong thời gian chờ của chatbot.

**Kịch bản trên web:**

1. Người dùng nhập yêu cầu mô phỏng trên giao diện.
2. Giao diện gọi hàm "`ChatController.sendMessage(...)`" để gửi tin nhắn kèm JWT.
3. Bộ điều khiển gọi hàm "`ChatService.sendMessage(...)`" để hiểu đề xuất và kiểm tra vai trò.
4. Dịch vụ xử lý gọi các hàm "`WeatherPlatformClient.getSimulationParams(bearerToken)`", "`WeatherPlatformClient.getSimulationLimits(bearerToken)`" để lấy tham số và giới hạn bằng token người dùng.
5. Dịch vụ mô phỏng trả danh mục và giới hạn cho dịch vụ xử lý.
6. Dịch vụ xử lý thực hiện lời gọi "`SimulationProposer.propose(...)`" để kiểm tra tỉnh, thời lượng và điều chỉnh.
7. Dịch vụ xử lý gọi hàm "`ChatMessageRepository.save(assistantMessage)`" để lưu tin nhắn với pendingAction PENDING.
8. Dịch vụ xử lý trả thẻ thông số chờ xác nhận cho bộ điều khiển.
9. Bộ điều khiển trả hiển thị thẻ cho giao diện.
10. Giao diện hiển thị thẻ đề xuất PENDING và nút Xác nhận cho người dùng.
11. Người dùng chọn Xác nhận trên giao diện.
12. Giao diện gọi hàm "`ChatController.confirmAction(...)`" để yêu cầu xác nhận thẻ.
13. Bộ điều khiển gọi hàm "`ChatService.confirmAction(...)`" để kiểm tra lại chủ sở hữu, PENDING và vai trò.
14. Dịch vụ xử lý thực hiện lời gọi "`SimulationActionRunner.run(action, message, bearerToken)`" để thực thi đề xuất mô phỏng đã được xác nhận.
15. Dịch vụ xử lý gọi hàm "`WeatherPlatformClient.createScenario(payload, bearerToken)`" để tạo kịch bản bằng token người dùng.
16. Dịch vụ mô phỏng trả mã kịch bản đã tạo cho dịch vụ xử lý.
17. Dịch vụ xử lý gọi hàm "`WeatherPlatformClient.runScenario(scenarioId, note, bearerToken)`" để yêu cầu chạy kịch bản.
18. Dịch vụ mô phỏng trả mã phiên đã tiếp nhận cho dịch vụ xử lý.
19. Dịch vụ xử lý gọi hàm "`WeatherPlatformClient.getSession(sessionId, bearerToken)`" để lấy trạng thái phiên.
20. Dịch vụ mô phỏng trả phiên COMPLETED cho dịch vụ xử lý.
21. Dịch vụ xử lý gọi hàm "`WeatherPlatformClient.getSessionRegionResults(sessionId, regionCode, bearerToken)`" để lấy kết quả theo tỉnh.
22. Dịch vụ mô phỏng trả đường nền và chuỗi kết quả cho dịch vụ xử lý.
23. Dịch vụ xử lý thực hiện các lời gọi "`message.setContent(content)`", "`action.setStatus(ChatRoles.ACTION_CONFIRMED)`" để cập nhật phần giải thích kết quả và trạng thái CONFIRMED của thẻ.
24. Dịch vụ xử lý gọi các hàm "`ChatMessageRepository.save(message)`", "`ChatConversationRepository.save(conversation)`" để lưu thẻ CONFIRMED, mã kịch bản và mã phiên đã tạo.
25. Dịch vụ xử lý trả tin nhắn đã cập nhật cho bộ điều khiển.
26. Bộ điều khiển trả kết quả xử lý xác nhận cho giao diện.
27. Giao diện hiển thị kết quả mô phỏng và thẻ CONFIRMED cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền mô phỏng
    participant UI as «boundary» Khung hội thoại trợ lý thời tiết trên web
    participant C as «control» ChatController
    participant S as «control» ChatService / SimulationProposer / SimulationActionRunner
    participant D as Repository hội thoại / weather_db (Lifeline gộp)
    participant SIM as «service» simulation-service
    U->>UI: Nhập yêu cầu mô phỏng
    UI->>C: ChatController.sendMessage(...)
    C->>S: ChatService.sendMessage(...)
    S->>SIM: WeatherPlatformClient.getSimulationParams(bearerToken)#59; WeatherPlatformClient.getSimulationLimits(bearerToken)
    SIM-->>S: Danh mục và giới hạn
    S->>S: SimulationProposer.propose(...)
    S->>D: ChatMessageRepository.save(assistantMessage)
    S-->>C: Thẻ thông số chờ xác nhận
    C-->>UI: Hiển thị thẻ
    UI-->>U: Hiển thị thẻ đề xuất PENDING và nút Xác nhận
    U->>UI: Chọn Xác nhận
    UI->>C: ChatController.confirmAction(...)
    C->>S: ChatService.confirmAction(...)
    S->>S: SimulationActionRunner.run(action, message, bearerToken)
    S->>SIM: WeatherPlatformClient.createScenario(payload, bearerToken)
    SIM-->>S: Mã kịch bản đã tạo
    S->>SIM: WeatherPlatformClient.runScenario(scenarioId, note, bearerToken)
    SIM-->>S: Mã phiên đã tiếp nhận
    S->>SIM: WeatherPlatformClient.getSession(sessionId, bearerToken)
    SIM-->>S: Phiên COMPLETED
    S->>SIM: WeatherPlatformClient.getSessionRegionResults(sessionId, regionCode, bearerToken)
    SIM-->>S: Đường nền và chuỗi kết quả
    S->>S: message.setContent(content)#59; action.setStatus(ChatRoles.ACTION_CONFIRMED)
    S->>D: ChatMessageRepository.save(message)#59; ChatConversationRepository.save(conversation)
    S-->>C: Tin nhắn đã cập nhật
    C-->>UI: Kết quả xử lý xác nhận
    UI-->>U: Hiển thị kết quả mô phỏng và thẻ CONFIRMED
    Note over UI,C: Sơ đồ thể hiện lượt kiểm tra mà phiên đã COMPLETED trong thời gian chờ xử lý xác nhận.
```

**Hình 33a: Biểu đồ tuần tự đề xuất và xác nhận mô phỏng trên web**

**Mã PlantUML tương ứng:**

```plantuml
@startuml
skinparam dpi 100
skinparam backgroundColor White
skinparam shadowing false
skinparam defaultFontName Arial
skinparam defaultFontSize 14
skinparam BoxPadding 5
skinparam MaxMessageSize 150
skinparam RoundCorner 12
skinparam responseMessageBelowArrow true

skinparam sequence {
    ArrowColor Black
    ArrowThickness 1
    ArrowFontSize 13
    ArrowFontColor Black
    ActorBackgroundColor #87CEEB
    ActorBorderColor #407B91
    ActorFontSize 14
    ParticipantBackgroundColor #87CEEB
    ParticipantBorderColor #407B91
    ParticipantFontColor Black
    ParticipantFontSize 14
    ParticipantBorderThickness 1
    LifeLineBorderColor Black
    LifeLineBackgroundColor #E8F5FC
    LifeLineBorderThickness 1
    GroupBackgroundColor White
    GroupBorderColor Black
    GroupBorderThickness 1
    GroupHeaderFontSize 13
    GroupFontSize 13
    GroupFontColor Black
    GroupHeaderFontColor Black
    DividerBackgroundColor White
    DividerBorderColor Black
    MessageAlign center
}

hide footbox
autonumber
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng có quyền mô\nphỏng" as U
participant "«boundary»\nKhung hội thoại trợ lý thời\ntiết trên web" as UI
participant "«control»\nChatController" as C
participant "«control»\nChatService /\nSimulationProposer /\nSimulationActionRunner" as S
participant "Repository hội thoại /\nweather_db (Lifeline gộp)" as D
participant "«service»\nsimulation-service" as SIM
U -> UI : Nhập yêu cầu mô phỏng
UI -> C : ChatController.sendMessage(...)
C -> S : ChatService.sendMessage(...)
S -> SIM : WeatherPlatformClient.getSimulationParams(bearerToken);\nWeatherPlatformClient.getSimulationLimits(bearerToken)
activate SIM
SIM --> S : Danh mục và giới hạn
deactivate SIM
activate S
S -> S : SimulationProposer.propose(...)
deactivate S
S -> D : ChatMessageRepository.save(assistantMessage)
S --> C : Thẻ thông số chờ xác nhận
C --> UI : Hiển thị thẻ
UI --> U : Hiển thị thẻ đề xuất PENDING và nút Xác\nnhận
U -> UI : Chọn Xác nhận
UI -> C : ChatController.confirmAction(...)
C -> S : ChatService.confirmAction(...)
activate S
S -> S : SimulationActionRunner.run(action, message, bearerToken)
deactivate S
S -> SIM : WeatherPlatformClient.createScenario(payload, bearerToken)
activate SIM
SIM --> S : Mã kịch bản đã tạo
deactivate SIM
S -> SIM : WeatherPlatformClient.runScenario(scenarioId, note, bearerToken)
activate SIM
SIM --> S : Mã phiên đã tiếp nhận
deactivate SIM
S -> SIM : WeatherPlatformClient.getSession(sessionId, bearerToken)
activate SIM
SIM --> S : Phiên COMPLETED
deactivate SIM
S -> SIM : WeatherPlatformClient.getSessionRegionResults(sessionId, regionCode, bearerToken)
activate SIM
SIM --> S : Đường nền và chuỗi kết quả
deactivate SIM
activate S
S -> S : message.setContent(content);\naction.setStatus(ChatRoles.ACTION_CONFIRMED)
deactivate S
S -> D : ChatMessageRepository.save(message);\nChatConversationRepository.save(conversation)
S --> C : Tin nhắn đã cập nhật
C --> UI : Kết quả xử lý xác nhận
UI --> U : Hiển thị kết quả mô phỏng và thẻ CONFIRMED
note over UI,C : Sơ đồ thể hiện lượt kiểm tra mà phiên đã COMPLETED trong thời\ngian chờ xử lý xác nhận.
@enduml
```

**Kết quả:** Hội thoại lưu câu hỏi và câu trả lời dựa trên dữ liệu dự báo; kịch bản xác nhận lưu thẻ CONFIRMED cùng kết quả mô phỏng.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Trợ lý trên app / Thẻ đề xuất trong màn hình chat: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `ChatRepositories / ChatService Flutter`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | API chatbot-service | `ChatController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Nghiệp vụ chatbot-service | `ChatServiceImpl / ChatAgent / ChatService / SimulationActionRunner`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** | Repository và MongoDB weather_db | `ChatConversationRepository`, `ChatMessageRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |
| API | **Lifeline thường, «service»** | Dịch vụ phối hợp | `WeatherPlatformClient` lấy dữ liệu dự báo theo ngày và theo giờ từ service2. |
| SIM | **Lifeline thường, «service»** | simulation-service | Tạo và chạy kịch bản, lấy trạng thái và kết quả; app gọi qua chatbot-service trong luồng chat. |

**Mục tiêu và điều kiện trên app:** Người dùng đã đăng nhập vào trợ lý trên app. Kịch bản hỏi đáp xét người dùng chưa có hội thoại và có câu hỏi đủ địa điểm, thời gian; agent và dữ liệu dự báo sẵn sàng. Kịch bản xác nhận xét thẻ PENDING thuộc tài khoản có quyền mô phỏng, thông số hợp lệ và phiên hoàn tất trong thời gian chờ.

**Kịch bản A trên app — tạo hội thoại và hỏi dự báo**

1. Người dùng mở trợ lý từ Tài khoản trên giao diện.
2. Giao diện gọi hàm "`ChatRepositories.init()`" để tải hội thoại.
3. Bộ xử lý trên app gọi hàm "`ChatController.listConversations(authentication)`" để lấy danh sách hội thoại.
4. Bộ điều khiển gọi hàm "`ChatService.listConversations(userId)`" để liệt kê hội thoại của tài khoản.
5. Dịch vụ xử lý gọi hàm "`ChatConversationRepository.findByUserIdOrderByUpdatedAtDesc(userId)`" để đọc hội thoại theo người dùng.
6. Dịch vụ xử lý trả danh sách hội thoại rỗng cho bộ điều khiển.
7. Bộ điều khiển trả chưa có hội thoại cho bộ xử lý trên app.
8. Bộ xử lý trên app trả lời chào và khung nhập câu hỏi cho giao diện.
9. Người dùng nhập câu hỏi dự báo đầy đủ địa điểm và thời gian trên giao diện.
10. Giao diện gọi hàm "`ChatRepositories.send(text)`" để gửi nội dung không rỗng.
11. Bộ xử lý trên app trả tin nhắn tạm và trạng thái đang trả lời cho giao diện.
12. Bộ xử lý trên app gọi hàm "`ChatController.createConversation(...)`" để tạo hội thoại theo tài khoản.
13. Bộ điều khiển gọi hàm "`ChatService.createConversation(userId, request)`" để tạo hội thoại theo tài khoản.
14. Dịch vụ xử lý gọi hàm "`ChatConversationRepository.save(conversation)`" để lưu hội thoại mới.
15. Dịch vụ xử lý trả hội thoại cho bộ điều khiển.
16. Bộ điều khiển trả mã hội thoại mới cho bộ xử lý trên app.
17. Bộ xử lý trên app gọi hàm "`ChatController.sendMessage(...)`" để gửi câu hỏi và ngôn ngữ.
18. Bộ điều khiển gọi hàm "`ChatService.sendMessage(...)`" để xử lý tin nhắn.
19. Dịch vụ xử lý gọi các hàm "`ChatConversationRepository.findByIdAndUserId(conversationId, userId)`", "`ChatMessageRepository.save(userMessage)`" để kiểm tra hội thoại thuộc tài khoản và lưu câu hỏi.
20. Dịch vụ xử lý thực hiện lời gọi "`ChatServiceImpl.answer(...)`" để điều phối agent, dùng luồng luật khi agent không khả dụng.
21. Dịch vụ xử lý gọi các hàm "`WeatherPlatformClient.getDailyForecast(...)`", "`WeatherPlatformClient.getHourlyForecast(...)`" để lấy dữ liệu dự báo ngày và giờ của địa điểm.
22. Dịch vụ dự báo trả dữ liệu dự báo ngày và giờ cho dịch vụ xử lý.
23. Dịch vụ xử lý gọi các hàm "`ChatMessageRepository.save(assistantMessage)`", "`ChatConversationRepository.save(conversation)`" để lưu phản hồi dự báo và cập nhật hội thoại.
24. Dịch vụ xử lý trả cặp tin nhắn và hội thoại đã cập nhật cho bộ điều khiển.
25. Bộ điều khiển trả kết quả gửi cho bộ xử lý trên app.
26. Bộ xử lý trên app trả thay tin tạm bằng cặp tin nhắn đã lưu, cập nhật lịch sử cho giao diện.
27. Giao diện hiển thị câu trả lời dự báo cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Trợ lý trên app
    participant M as «control» ChatRepositories / ChatService Flutter
    participant C as «control» ChatController
    participant S as «control» ChatServiceImpl / ChatAgent
    participant D as Repository hội thoại / weather_db
    participant API as «service» Dịch vụ dự báo service2
    U->>UI: Mở trợ lý từ Tài khoản
    UI->>M: ChatRepositories.init()
    M->>C: ChatController.listConversations(authentication)
    C->>S: ChatService.listConversations(userId)
    S->>D: ChatConversationRepository.findByUserIdOrderByUpdatedAtDesc(userId)
    S-->>C: Danh sách hội thoại rỗng
    C-->>M: Chưa có hội thoại
    M-->>UI: Lời chào và khung nhập câu hỏi
    U->>UI: Nhập câu hỏi dự báo đầy đủ địa điểm và thời gian
    UI->>M: ChatRepositories.send(text)
    M-->>UI: Tin nhắn tạm và trạng thái đang trả lời
    M->>C: ChatController.createConversation(...)
    C->>S: ChatService.createConversation(userId, request)
    S->>D: ChatConversationRepository.save(conversation)
    S-->>C: Hội thoại
    C-->>M: Mã hội thoại mới
    M->>C: ChatController.sendMessage(...)
    C->>S: ChatService.sendMessage(...)
    S->>D: ChatConversationRepository.findByIdAndUserId(conversationId, userId)#59; ChatMessageRepository.save(userMessage)
    S->>S: ChatServiceImpl.answer(...)
    S->>API: WeatherPlatformClient.getDailyForecast(...)#59; WeatherPlatformClient.getHourlyForecast(...)
    API-->>S: Dữ liệu dự báo ngày và giờ
    S->>D: ChatMessageRepository.save(assistantMessage)#59; ChatConversationRepository.save(conversation)
    S-->>C: Cặp tin nhắn và hội thoại đã cập nhật
    C-->>M: Kết quả gửi
    M-->>UI: Thay tin tạm bằng cặp tin nhắn đã lưu, cập nhật lịch sử
    UI-->>U: Hiển thị câu trả lời dự báo
```

**Hình 32b: Biểu đồ tuần tự tạo hội thoại và hỏi dự báo trên ứng dụng di động**

**Mã PlantUML tương ứng:**

```plantuml
@startuml
skinparam dpi 100
skinparam backgroundColor White
skinparam shadowing false
skinparam defaultFontName Arial
skinparam defaultFontSize 14
skinparam BoxPadding 5
skinparam MaxMessageSize 150
skinparam RoundCorner 12
skinparam responseMessageBelowArrow true

skinparam sequence {
    ArrowColor Black
    ArrowThickness 1
    ArrowFontSize 13
    ArrowFontColor Black
    ActorBackgroundColor #87CEEB
    ActorBorderColor #407B91
    ActorFontSize 14
    ParticipantBackgroundColor #87CEEB
    ParticipantBorderColor #407B91
    ParticipantFontColor Black
    ParticipantFontSize 14
    ParticipantBorderThickness 1
    LifeLineBorderColor Black
    LifeLineBackgroundColor #E8F5FC
    LifeLineBorderThickness 1
    GroupBackgroundColor White
    GroupBorderColor Black
    GroupBorderThickness 1
    GroupHeaderFontSize 13
    GroupFontSize 13
    GroupFontColor Black
    GroupHeaderFontColor Black
    DividerBackgroundColor White
    DividerBorderColor Black
    MessageAlign center
}

hide footbox
autonumber
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng trên app" as U
participant "«boundary»\nTrợ lý trên app" as UI
participant "«control»\nChatRepositories /\nChatService Flutter" as M
participant "«control»\nChatController" as C
participant "«control»\nChatServiceImpl / ChatAgent" as S
participant "Repository hội thoại /\nweather_db" as D
participant "«service»\nDịch vụ dự báo service2" as API
U -> UI : Mở trợ lý từ Tài khoản
UI -> M : ChatRepositories.init()
M -> C : ChatController.listConversations(authentication)
C -> S : ChatService.listConversations(userId)
S -> D : ChatConversationRepository.findByUserIdOrderByUpdatedAtDesc(userId)
S --> C : Danh sách hội thoại rỗng
C --> M : Chưa có hội thoại
M --> UI : Lời chào và khung nhập câu hỏi
U -> UI : Nhập câu hỏi dự báo đầy đủ địa điểm và thời\ngian
UI -> M : ChatRepositories.send(text)
activate M
M --> UI : Tin nhắn tạm và trạng thái đang trả lời
deactivate M
M -> C : ChatController.createConversation(...)
C -> S : ChatService.createConversation(userId, request)
S -> D : ChatConversationRepository.save(conversation)
S --> C : Hội thoại
C --> M : Mã hội thoại mới
M -> C : ChatController.sendMessage(...)
C -> S : ChatService.sendMessage(...)
S -> D : ChatConversationRepository.findByIdAndUserId(conversationId, userId);\nChatMessageRepository.save(userMessage)
activate S
S -> S : ChatServiceImpl.answer(...)
deactivate S
S -> API : WeatherPlatformClient.getDailyForecast(...);\nWeatherPlatformClient.getHourlyForecast(...)
activate API
API --> S : Dữ liệu dự báo ngày và giờ
deactivate API
S -> D : ChatMessageRepository.save(assistantMessage);\nChatConversationRepository.save(conversation)
S --> C : Cặp tin nhắn và hội thoại đã cập nhật
C --> M : Kết quả gửi
M --> UI : Thay tin tạm bằng cặp tin nhắn đã lưu, cập\nnhật lịch sử
UI --> U : Hiển thị câu trả lời dự báo
@enduml
```

**Kịch bản B trên app — xác nhận mô phỏng thành công**

1. Người dùng chọn Xác nhận trên thẻ mô phỏng trên giao diện.
2. Giao diện gọi hàm "`ChatRepositories.confirm(messageId)`" để gửi xác nhận cho thẻ mô phỏng được chọn.
3. Bộ xử lý trên app trả khóa thao tác của thẻ khi đang gửi cho giao diện.
4. Bộ xử lý trên app gọi hàm "`ChatController.confirmAction(...)`" để yêu cầu xác nhận đề xuất.
5. Bộ điều khiển gọi hàm "`ChatService.confirmAction(...)`" để kiểm tra chủ sở hữu, trạng thái và quyền.
6. Dịch vụ xử lý thực hiện lời gọi "`SimulationActionRunner.run(action, message, bearerToken)`" để thực thi đề xuất mô phỏng đã được xác nhận.
7. Dịch vụ xử lý gọi hàm "`WeatherPlatformClient.createScenario(payload, bearerToken)`" để tạo kịch bản bằng token người dùng.
8. Dịch vụ mô phỏng trả mã kịch bản đã tạo cho dịch vụ xử lý.
9. Dịch vụ xử lý gọi hàm "`WeatherPlatformClient.runScenario(scenarioId, note, bearerToken)`" để yêu cầu chạy.
10. Dịch vụ mô phỏng trả mã phiên đã tiếp nhận cho dịch vụ xử lý.
11. Dịch vụ xử lý gọi hàm "`WeatherPlatformClient.getSession(sessionId, bearerToken)`" để lấy trạng thái phiên.
12. Dịch vụ mô phỏng trả phiên COMPLETED cho dịch vụ xử lý.
13. Dịch vụ xử lý gọi hàm "`WeatherPlatformClient.getSessionRegionResults(sessionId, regionCode, bearerToken)`" để lấy kết quả theo tỉnh.
14. Dịch vụ mô phỏng trả kết quả và dữ liệu nền cho dịch vụ xử lý.
15. Dịch vụ xử lý gọi các hàm "`ChatMessageRepository.save(message)`", "`ChatConversationRepository.save(conversation)`" để lưu tin nhắn chứa kết quả mô phỏng và thẻ CONFIRMED.
16. Dịch vụ xử lý trả tin nhắn chứa thẻ đã cập nhật cho bộ điều khiển.
17. Bộ điều khiển trả kết quả xác nhận cho bộ xử lý trên app.
18. Bộ xử lý trên app trả thay tin nhắn cũ và mở khóa trạng thái gửi cho giao diện.
19. Giao diện hiển thị kết quả mô phỏng và thẻ CONFIRMED cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền mô phỏng trên app
    participant UI as «boundary» Thẻ đề xuất trong màn hình chat
    participant M as «control» ChatRepositories / ChatService Flutter
    participant C as «control» ChatController
    participant S as «control» ChatService / SimulationActionRunner
    participant D as Repository hội thoại / weather_db
    participant SIM as «service» simulation-service
    U->>UI: Chọn Xác nhận trên thẻ mô phỏng
    UI->>M: ChatRepositories.confirm(messageId)
    M-->>UI: Khóa thao tác của thẻ khi đang gửi
    M->>C: ChatController.confirmAction(...)
    C->>S: ChatService.confirmAction(...)
    S->>S: SimulationActionRunner.run(action, message, bearerToken)
    S->>SIM: WeatherPlatformClient.createScenario(payload, bearerToken)
    SIM-->>S: Mã kịch bản đã tạo
    S->>SIM: WeatherPlatformClient.runScenario(scenarioId, note, bearerToken)
    SIM-->>S: Mã phiên đã tiếp nhận
    S->>SIM: WeatherPlatformClient.getSession(sessionId, bearerToken)
    SIM-->>S: Phiên COMPLETED
    S->>SIM: WeatherPlatformClient.getSessionRegionResults(sessionId, regionCode, bearerToken)
    SIM-->>S: Kết quả và dữ liệu nền
    S->>D: ChatMessageRepository.save(message)#59; ChatConversationRepository.save(conversation)
    S-->>C: Tin nhắn chứa thẻ đã cập nhật
    C-->>M: Kết quả xác nhận
    M-->>UI: Thay tin nhắn cũ và mở khóa trạng thái gửi
    UI-->>U: Hiển thị kết quả mô phỏng và thẻ CONFIRMED
    Note over M,C: Sơ đồ thể hiện lượt kiểm tra mà phiên đã COMPLETED trong thời gian chờ xử lý xác nhận.
```

**Hình 33b: Biểu đồ tuần tự xác nhận mô phỏng thành công trên ứng dụng di động**

**Mã PlantUML tương ứng:**

```plantuml
@startuml
skinparam dpi 100
skinparam backgroundColor White
skinparam shadowing false
skinparam defaultFontName Arial
skinparam defaultFontSize 14
skinparam BoxPadding 5
skinparam MaxMessageSize 150
skinparam RoundCorner 12
skinparam responseMessageBelowArrow true

skinparam sequence {
    ArrowColor Black
    ArrowThickness 1
    ArrowFontSize 13
    ArrowFontColor Black
    ActorBackgroundColor #87CEEB
    ActorBorderColor #407B91
    ActorFontSize 14
    ParticipantBackgroundColor #87CEEB
    ParticipantBorderColor #407B91
    ParticipantFontColor Black
    ParticipantFontSize 14
    ParticipantBorderThickness 1
    LifeLineBorderColor Black
    LifeLineBackgroundColor #E8F5FC
    LifeLineBorderThickness 1
    GroupBackgroundColor White
    GroupBorderColor Black
    GroupBorderThickness 1
    GroupHeaderFontSize 13
    GroupFontSize 13
    GroupFontColor Black
    GroupHeaderFontColor Black
    DividerBackgroundColor White
    DividerBorderColor Black
    MessageAlign center
}

hide footbox
autonumber
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng có quyền mô\nphỏng trên app" as U
participant "«boundary»\nThẻ đề xuất trong màn hình\nchat" as UI
participant "«control»\nChatRepositories /\nChatService Flutter" as M
participant "«control»\nChatController" as C
participant "«control»\nChatService /\nSimulationActionRunner" as S
participant "Repository hội thoại /\nweather_db" as D
participant "«service»\nsimulation-service" as SIM
U -> UI : Chọn Xác nhận trên thẻ mô phỏng
UI -> M : ChatRepositories.confirm(messageId)
activate M
M --> UI : Khóa thao tác của thẻ khi đang gửi
deactivate M
M -> C : ChatController.confirmAction(...)
C -> S : ChatService.confirmAction(...)
activate S
S -> S : SimulationActionRunner.run(action, message, bearerToken)
deactivate S
S -> SIM : WeatherPlatformClient.createScenario(payload, bearerToken)
activate SIM
SIM --> S : Mã kịch bản đã tạo
deactivate SIM
S -> SIM : WeatherPlatformClient.runScenario(scenarioId, note, bearerToken)
activate SIM
SIM --> S : Mã phiên đã tiếp nhận
deactivate SIM
S -> SIM : WeatherPlatformClient.getSession(sessionId, bearerToken)
activate SIM
SIM --> S : Phiên COMPLETED
deactivate SIM
S -> SIM : WeatherPlatformClient.getSessionRegionResults(sessionId, regionCode, bearerToken)
activate SIM
SIM --> S : Kết quả và dữ liệu nền
deactivate SIM
S -> D : ChatMessageRepository.save(message);\nChatConversationRepository.save(conversation)
S --> C : Tin nhắn chứa thẻ đã cập nhật
C --> M : Kết quả xác nhận
M --> UI : Thay tin nhắn cũ và mở khóa trạng thái gửi
UI --> U : Hiển thị kết quả mô phỏng và thẻ CONFIRMED
note over M,C : Sơ đồ thể hiện lượt kiểm tra mà phiên đã COMPLETED trong thời\ngian chờ xử lý xác nhận.
@enduml
```

**Kết quả trên app:** App hiển thị câu trả lời trong hội thoại mới; khi xác nhận mô phỏng thành công, thẻ được cập nhật thành CONFIRMED kèm kết quả.

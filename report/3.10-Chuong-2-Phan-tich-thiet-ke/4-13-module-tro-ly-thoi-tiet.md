### 4.13. Module trao đổi với trợ lý thời tiết

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.13 và biểu đồ hoạt động tại mục 3.13.

**Luồng trên web**

Chức năng tại mục 2.13 được trình bày bằng hai kịch bản: hỏi đáp dữ liệu thời tiết và đề xuất, xác nhận mô phỏng. Hai kịch bản dùng chung hội thoại của tài khoản nhưng có điều kiện phân quyền và tác động dữ liệu khác nhau.

**Phạm vi biểu đồ:** Người dùng hỏi dự báo thời tiết của một địa điểm xác định trong hội thoại đang mở và nhận câu trả lời có dữ liệu thực tế. Người dùng yêu cầu một mô phỏng hợp lệ, xem thẻ đề xuất và xác nhận để nhận kết quả mô phỏng trong hội thoại.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `ChatController` | **Control** | API backend — chatbot-service | Đối tượng ChatController; tiếp nhận `sendMessage(...)`. |
| `ChatService` | **Control** | Xử lý backend — chatbot-service | Đối tượng ChatService; tiếp nhận `sendMessage(...)`. |
| `ChatConversationRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — chatbot-service | Đối tượng ChatConversationRepository; tiếp nhận `findByIdAndUserId(conversationId, userId)`, `save(conversation)`. |
| `ChatMessageRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — chatbot-service | Đối tượng ChatMessageRepository; tiếp nhận `save(userMessage)`, `save(assistantMessage)`. |
| `ChatAgent` | **Control** | Xử lý backend — chatbot-service | Đối tượng ChatAgent; tiếp nhận `run(user, bearerToken, history, question, locale)`, `finish(...)`. |
| `LlmClient` | **Lifeline «client»** | Giao tiếp mô hình ngôn ngữ | Đối tượng LlmClient; tiếp nhận `chat(...)`, `complete(...)`. |
| `AgentToolExecutor` | **Control** | Xử lý backend — chatbot-service | Đối tượng AgentToolExecutor; tiếp nhận `execute(...)`. |
| `ForecastAPI` | **Lifeline «service»** | Dịch vụ backend phối hợp | Đối tượng service2 — API dự báo; tiếp nhận `GET /api/v1/forecast/daily`, `GET /api/v1/forecast/hourly`. |
| `WeatherPlatformClient` | **Lifeline «client»** | Xử lý backend | Đối tượng WeatherPlatformClient; tiếp nhận `getDailyForecast(...)`, `getHourlyForecast(...)`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Kịch bản A trên web — hỏi đáp dự báo thời tiết thành công**

**Mục tiêu và điều kiện:** Người dùng hỏi dự báo thời tiết của một địa điểm xác định trong hội thoại đang mở và nhận câu trả lời có dữ liệu thực tế. Người dùng đã đăng nhập, hội thoại thuộc tài khoản, câu hỏi đủ địa điểm và thời gian; agent và mô hình ngôn ngữ khả dụng, dịch vụ dự báo có dữ liệu đầy đủ.

**Giả thiết của hình:** Luồng hỏi đáp/đề xuất dùng agent đang khả dụng và đã xác định được địa điểm; không vẽ nhánh dự phòng. Luồng xác nhận minh họa phiên hoàn tất trong thời gian chờ.

**Kịch bản trên web:**

1. Người dùng thao tác trên Khung hội thoại trợ lý thời tiết trên web: Chọn hội thoại và hỏi dự báo của một địa điểm.
2. Khung hội thoại trợ lý thời tiết trên web gọi phương thức `sendMessage(...)` của ChatController.
3. ChatController gọi phương thức `sendMessage(...)` của ChatService.
4. ChatService gọi phương thức `findByIdAndUserId(conversationId, userId)` của ChatConversationRepository.
5. ChatConversationRepository trả về cho ChatService: Hội thoại thuộc người dùng.
6. ChatService gọi phương thức `save(userMessage)` của ChatMessageRepository.
7. ChatMessageRepository trả về cho ChatService: Tin nhắn USER đã lưu.
8. ChatService gọi phương thức `run(user, bearerToken, history, question, locale)` của ChatAgent.
9. ChatAgent gọi phương thức `chat(...)` của LlmClient.
10. LlmClient trả về cho ChatAgent: Lời gọi công cụ dự báo.
11. ChatAgent gọi phương thức `execute(...)` của AgentToolExecutor.
12. AgentToolExecutor gọi phương thức `getDailyForecast(...)` của WeatherPlatformClient.
13. WeatherPlatformClient gửi yêu cầu HTTP `GET /api/v1/forecast/daily` tới service2 — API dự báo.
14. service2 — API dự báo trả về cho WeatherPlatformClient: Dữ liệu dự báo ngày.
15. WeatherPlatformClient trả về cho AgentToolExecutor: Dữ liệu dự báo ngày.
16. AgentToolExecutor gọi phương thức `getHourlyForecast(...)` của WeatherPlatformClient.
17. WeatherPlatformClient gửi yêu cầu HTTP `GET /api/v1/forecast/hourly` tới service2 — API dự báo.
18. service2 — API dự báo trả về cho WeatherPlatformClient: Dữ liệu dự báo giờ.
19. WeatherPlatformClient trả về cho AgentToolExecutor: Dữ liệu dự báo giờ.
20. AgentToolExecutor trả về cho ChatAgent: Dữ kiện dự báo.
21. ChatAgent gọi phương thức `complete(...)` của LlmClient.
22. LlmClient trả về cho ChatAgent: Câu trả lời dựa trên dữ kiện.
23. ChatAgent gọi phương thức nội bộ `finish(...)`.
24. ChatAgent trả về cho ChatAgent: Câu trả lời đã kiểm tra.
25. ChatAgent trả về cho ChatService: Câu trả lời dự báo đã kiểm tra.
26. ChatService gọi phương thức `save(assistantMessage)` của ChatMessageRepository.
27. ChatMessageRepository trả về cho ChatService: Tin nhắn ASSISTANT.
28. ChatService gọi phương thức `save(conversation)` của ChatConversationRepository.
29. ChatConversationRepository trả về cho ChatService: Hội thoại sau cập nhật.
30. ChatService trả về cho ChatController: Cặp tin nhắn và hội thoại mới nhất.
31. ChatController trả về cho Khung hội thoại trợ lý thời tiết trên web: Cặp tin nhắn và hội thoại mới nhất.
32. Khung hội thoại trợ lý thời tiết trên web hiển thị cho người dùng: Câu trả lời dự báo dựa trên dữ liệu thật.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Khung hội thoại trợ lý thời tiết trên web
    participant ChatController as «control» ChatController
    participant ChatService as «control» ChatService
    participant ChatConversationRepository as «repository» ChatConversationRepository
    participant ChatMessageRepository as «repository» ChatMessageRepository
    participant ChatAgent as «control» ChatAgent
    participant LlmClient as «client» LlmClient
    participant AgentToolExecutor as «control» AgentToolExecutor
    participant ForecastAPI as «service» service2 — API dự báo
    participant WeatherPlatformClient as «client» WeatherPlatformClient
    U->>UI: Chọn hội thoại và hỏi dự báo của một địa điểm
    UI->>ChatController: sendMessage(...)
    ChatController->>ChatService: sendMessage(...)
    ChatService->>ChatConversationRepository: findByIdAndUserId(conversationId, userId)
    ChatConversationRepository-->>ChatService: Hội thoại thuộc người dùng
    ChatService->>ChatMessageRepository: save(userMessage)
    ChatMessageRepository-->>ChatService: Tin nhắn USER đã lưu
    ChatService->>ChatAgent: run(user, bearerToken, history, question, locale)
    ChatAgent->>LlmClient: chat(...)
    LlmClient-->>ChatAgent: Lời gọi công cụ dự báo
    ChatAgent->>AgentToolExecutor: execute(...)
    AgentToolExecutor->>WeatherPlatformClient: getDailyForecast(...)
    WeatherPlatformClient->>ForecastAPI: GET /api/v1/forecast/daily
    ForecastAPI-->>WeatherPlatformClient: Dữ liệu dự báo ngày
    WeatherPlatformClient-->>AgentToolExecutor: Dữ liệu dự báo ngày
    AgentToolExecutor->>WeatherPlatformClient: getHourlyForecast(...)
    WeatherPlatformClient->>ForecastAPI: GET /api/v1/forecast/hourly
    ForecastAPI-->>WeatherPlatformClient: Dữ liệu dự báo giờ
    WeatherPlatformClient-->>AgentToolExecutor: Dữ liệu dự báo giờ
    AgentToolExecutor-->>ChatAgent: Dữ kiện dự báo
    ChatAgent->>LlmClient: complete(...)
    LlmClient-->>ChatAgent: Câu trả lời dựa trên dữ kiện
    ChatAgent->>ChatAgent: finish(...)
    ChatAgent-->>ChatAgent: Câu trả lời đã kiểm tra
    ChatAgent-->>ChatService: Câu trả lời dự báo đã kiểm tra
    ChatService->>ChatMessageRepository: save(assistantMessage)
    ChatMessageRepository-->>ChatService: Tin nhắn ASSISTANT
    ChatService->>ChatConversationRepository: save(conversation)
    ChatConversationRepository-->>ChatService: Hội thoại sau cập nhật
    ChatService-->>ChatController: Cặp tin nhắn và hội thoại mới nhất
    ChatController-->>UI: Cặp tin nhắn và hội thoại mới nhất
    UI-->>U: Câu trả lời dự báo dựa trên dữ liệu thật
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
actor "Người dùng" as U
participant "«boundary»\nKhung hội thoại trợ lý thời tiết trên web" as UI
participant "«control»\nChatController" as ChatController
participant "«control»\nChatService" as ChatService
participant "«repository»\nChatConversationRepository" as ChatConversationRepository
participant "«repository»\nChatMessageRepository" as ChatMessageRepository
participant "«control»\nChatAgent" as ChatAgent
participant "«client»\nLlmClient" as LlmClient
participant "«control»\nAgentToolExecutor" as AgentToolExecutor
participant "«service»\nservice2 — API dự báo" as ForecastAPI
participant "«client»\nWeatherPlatformClient" as WeatherPlatformClient
U -> UI : Chọn hội thoại và hỏi dự báo của một địa điểm
UI -> ChatController : sendMessage(...)
ChatController -> ChatService : sendMessage(...)
ChatService -> ChatConversationRepository : findByIdAndUserId(conversationId, userId)
ChatConversationRepository --> ChatService : Hội thoại thuộc người dùng
ChatService -> ChatMessageRepository : save(userMessage)
ChatMessageRepository --> ChatService : Tin nhắn USER đã lưu
ChatService -> ChatAgent : run(user, bearerToken, history, question, locale)
ChatAgent -> LlmClient : chat(...)
LlmClient --> ChatAgent : Lời gọi công cụ dự báo
ChatAgent -> AgentToolExecutor : execute(...)
AgentToolExecutor -> WeatherPlatformClient : getDailyForecast(...)
WeatherPlatformClient -> ForecastAPI : GET /api/v1/forecast/daily
ForecastAPI --> WeatherPlatformClient : Dữ liệu dự báo ngày
WeatherPlatformClient --> AgentToolExecutor : Dữ liệu dự báo ngày
AgentToolExecutor -> WeatherPlatformClient : getHourlyForecast(...)
WeatherPlatformClient -> ForecastAPI : GET /api/v1/forecast/hourly
ForecastAPI --> WeatherPlatformClient : Dữ liệu dự báo giờ
WeatherPlatformClient --> AgentToolExecutor : Dữ liệu dự báo giờ
AgentToolExecutor --> ChatAgent : Dữ kiện dự báo
ChatAgent -> LlmClient : complete(...)
LlmClient --> ChatAgent : Câu trả lời dựa trên dữ kiện
ChatAgent -> ChatAgent : finish(...)
ChatAgent --> ChatAgent : Câu trả lời đã kiểm tra
ChatAgent --> ChatService : Câu trả lời dự báo đã kiểm tra
ChatService -> ChatMessageRepository : save(assistantMessage)
ChatMessageRepository --> ChatService : Tin nhắn ASSISTANT
ChatService -> ChatConversationRepository : save(conversation)
ChatConversationRepository --> ChatService : Hội thoại sau cập nhật
ChatService --> ChatController : Cặp tin nhắn và hội thoại mới nhất
ChatController --> UI : Cặp tin nhắn và hội thoại mới nhất
UI --> U : Câu trả lời dự báo dựa trên dữ liệu thật
@enduml
```

**Kịch bản B trên web — đề xuất và xác nhận mô phỏng**

**Các đối tượng của kịch bản:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `ChatController` | **Control** | API backend — chatbot-service | Đối tượng ChatController; tiếp nhận `sendMessage(...)`, `confirmAction(...)`. |
| `ChatService` | **Control** | Xử lý backend — chatbot-service | Đối tượng ChatService; tiếp nhận `sendMessage(...)`, `confirmAction(...)`. |
| `ChatConversationRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — chatbot-service | Đối tượng ChatConversationRepository; tiếp nhận `findByIdAndUserId(conversationId, userId)`, `save(conversation)`. |
| `ChatMessageRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — chatbot-service | Đối tượng ChatMessageRepository; tiếp nhận `save(userMessage)`, `save(assistantMessage)`, `findByIdAndConversationId(...)`, `save(message)`. |
| `ChatAgent` | **Control** | Xử lý backend — chatbot-service | Đối tượng ChatAgent; tiếp nhận `run(...)`. |
| `LlmClient` | **Lifeline «client»** | Xử lý backend | Đối tượng LlmClient; tiếp nhận `chat(...)`. |
| `AgentToolExecutor` | **Control** | Xử lý backend — chatbot-service | Đối tượng AgentToolExecutor; tiếp nhận `execute(...)`. |
| `SimulationProposer` | **Control** | Xử lý backend — chatbot-service | Đối tượng SimulationProposer; tiếp nhận `propose(...)`. |
| `SimulationAPI` | **Lifeline «service»** | Dịch vụ backend phối hợp | Đối tượng simulation-service; tiếp nhận `GET /api/v1/simulation/params`, `GET /api/v1/simulation/limits`, `POST /api/v1/simulation/scenarios`, `POST /api/v1/simulation/scenarios/{id}/runs`, `GET /api/v1/simulation/sessions/{id}`, `GET /api/v1/simulation/sessions/{id}/results/{regionCode}`. |
| `WeatherPlatformClient` | **Lifeline «client»** | Xử lý backend | Đối tượng WeatherPlatformClient; tiếp nhận `getSimulationParams(bearerToken)`, `getSimulationLimits(bearerToken)`, `createScenario(payload, bearerToken)`, `runScenario(scenarioId, note, bearerToken)`, `getSession(sessionId, bearerToken)`, `getSessionRegionResults(sessionId, regionCode, bearerToken)`. |
| `SimulationActionRunner` | **Control** | Xử lý backend — chatbot-service | Đối tượng SimulationActionRunner; tiếp nhận `run(action, message, bearerToken)`. |
| `AnswerWriter` | **Control** | Xử lý backend — chatbot-service | Đối tượng AnswerWriter; tiếp nhận `write(...)`. |

**Mục tiêu và điều kiện:** Người dùng yêu cầu một mô phỏng hợp lệ, xem thẻ đề xuất và xác nhận để nhận kết quả mô phỏng trong hội thoại. Tài khoản có quyền RESEARCHER hoặc ADMIN, hội thoại thuộc tài khoản; thông số đề xuất hợp lệ, thẻ ở trạng thái PENDING và việc tạo, chạy mô phỏng hoàn tất trong thời gian chờ của chatbot.

**Giả thiết của hình:** Luồng hỏi đáp/đề xuất dùng agent đang khả dụng và đã xác định được địa điểm; không vẽ nhánh dự phòng. Luồng xác nhận minh họa phiên hoàn tất trong thời gian chờ.

**Kịch bản trên web:**

1. Người dùng thao tác trên Khung hội thoại trợ lý thời tiết trên web: Nhập yêu cầu mô phỏng.
2. Khung hội thoại trợ lý thời tiết trên web gọi phương thức `sendMessage(...)` của ChatController.
3. ChatController gọi phương thức `sendMessage(...)` của ChatService.
4. ChatService gọi phương thức `findByIdAndUserId(conversationId, userId)` của ChatConversationRepository.
5. ChatConversationRepository trả về cho ChatService: Hội thoại thuộc người dùng.
6. ChatService gọi phương thức `save(userMessage)` của ChatMessageRepository.
7. ChatMessageRepository trả về cho ChatService: Tin nhắn USER đã lưu.
8. ChatService gọi phương thức `run(...)` của ChatAgent.
9. ChatAgent gọi phương thức `chat(...)` của LlmClient.
10. LlmClient trả về cho ChatAgent: Lời gọi công cụ đề xuất mô phỏng.
11. ChatAgent gọi phương thức `execute(...)` của AgentToolExecutor.
12. AgentToolExecutor gọi phương thức `propose(...)` của SimulationProposer.
13. SimulationProposer gọi phương thức `getSimulationParams(bearerToken)` của WeatherPlatformClient.
14. WeatherPlatformClient gửi yêu cầu HTTP `GET /api/v1/simulation/params` tới simulation-service.
15. simulation-service trả về cho WeatherPlatformClient: Danh mục tham số.
16. WeatherPlatformClient trả về cho SimulationProposer: Danh mục tham số.
17. SimulationProposer gọi phương thức `getSimulationLimits(bearerToken)` của WeatherPlatformClient.
18. WeatherPlatformClient gửi yêu cầu HTTP `GET /api/v1/simulation/limits` tới simulation-service.
19. simulation-service trả về cho WeatherPlatformClient: Giới hạn mô phỏng.
20. WeatherPlatformClient trả về cho SimulationProposer: Giới hạn mô phỏng.
21. SimulationProposer trả về cho AgentToolExecutor: Thông số đã kiểm tra và trạng thái PENDING.
22. AgentToolExecutor trả về cho ChatAgent: Thẻ đề xuất PENDING.
23. ChatAgent trả về cho ChatService: Đề xuất mô phỏng chờ xác nhận.
24. ChatService gọi phương thức `save(assistantMessage)` của ChatMessageRepository.
25. ChatMessageRepository trả về cho ChatService: Tin nhắn ASSISTANT.
26. ChatService gọi phương thức `save(conversation)` của ChatConversationRepository.
27. ChatConversationRepository trả về cho ChatService: Hội thoại sau cập nhật.
28. ChatService trả về cho ChatController: Tin nhắn chứa thẻ đề xuất PENDING.
29. ChatController trả về cho Khung hội thoại trợ lý thời tiết trên web: Tin nhắn chứa thẻ đề xuất PENDING.
30. Khung hội thoại trợ lý thời tiết trên web hiển thị cho người dùng: Thẻ đề xuất PENDING và nút Xác nhận.
31. Người dùng thao tác trên Khung hội thoại trợ lý thời tiết trên web: Chọn Xác nhận.
32. Khung hội thoại trợ lý thời tiết trên web gọi phương thức `confirmAction(...)` của ChatController.
33. ChatController gọi phương thức `confirmAction(...)` của ChatService.
34. ChatService gọi phương thức `findByIdAndUserId(conversationId, userId)` của ChatConversationRepository.
35. ChatConversationRepository trả về cho ChatService: Hội thoại thuộc người dùng.
36. ChatService gọi phương thức `findByIdAndConversationId(...)` của ChatMessageRepository.
37. ChatMessageRepository trả về cho ChatService: Tin nhắn chứa đề xuất PENDING.
38. ChatService gọi phương thức `run(action, message, bearerToken)` của SimulationActionRunner.
39. SimulationActionRunner gọi phương thức `createScenario(payload, bearerToken)` của WeatherPlatformClient.
40. WeatherPlatformClient gửi yêu cầu HTTP `POST /api/v1/simulation/scenarios` tới simulation-service.
41. simulation-service trả về cho WeatherPlatformClient: Mã kịch bản.
42. WeatherPlatformClient trả về cho SimulationActionRunner: Mã kịch bản.
43. SimulationActionRunner gọi phương thức `runScenario(scenarioId, note, bearerToken)` của WeatherPlatformClient.
44. WeatherPlatformClient gửi yêu cầu HTTP `POST /api/v1/simulation/scenarios/{id}/runs` tới simulation-service.
45. simulation-service trả về cho WeatherPlatformClient: Mã phiên QUEUED.
46. WeatherPlatformClient trả về cho SimulationActionRunner: Mã phiên QUEUED.
47. SimulationActionRunner gọi phương thức `getSession(sessionId, bearerToken)` của WeatherPlatformClient.
48. WeatherPlatformClient gửi yêu cầu HTTP `GET /api/v1/simulation/sessions/{id}` tới simulation-service.
49. simulation-service trả về cho WeatherPlatformClient: Trạng thái phiên.
50. WeatherPlatformClient trả về cho SimulationActionRunner: Trạng thái phiên.
51. SimulationActionRunner gọi phương thức `getSessionRegionResults(sessionId, regionCode, bearerToken)` của WeatherPlatformClient.
52. WeatherPlatformClient gửi yêu cầu HTTP `GET /api/v1/simulation/sessions/{id}/results/{regionCode}` tới simulation-service.
53. simulation-service trả về cho WeatherPlatformClient: Kết quả và đường nền.
54. WeatherPlatformClient trả về cho SimulationActionRunner: Kết quả và đường nền.
55. SimulationActionRunner gọi phương thức `write(...)` của AnswerWriter.
56. AnswerWriter trả về cho SimulationActionRunner: Giải thích kết quả từ dữ kiện.
57. SimulationActionRunner trả về cho ChatService: Đã cập nhật nội dung và trạng thái thẻ.
58. ChatService gọi phương thức `save(message)` của ChatMessageRepository.
59. ChatMessageRepository trả về cho ChatService: Tin nhắn sau xác nhận.
60. ChatService gọi phương thức `save(conversation)` của ChatConversationRepository.
61. ChatConversationRepository trả về cho ChatService: Hội thoại sau cập nhật.
62. ChatService trả về cho ChatController: Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng.
63. ChatController trả về cho Khung hội thoại trợ lý thời tiết trên web: Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng.
64. Khung hội thoại trợ lý thời tiết trên web hiển thị cho người dùng: Kết quả mô phỏng và thẻ CONFIRMED.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền mô phỏng
    participant UI as «boundary» Khung hội thoại trợ lý thời tiết trên web
    participant ChatController as «control» ChatController
    participant ChatService as «control» ChatService
    participant ChatConversationRepository as «repository» ChatConversationRepository
    participant ChatMessageRepository as «repository» ChatMessageRepository
    participant ChatAgent as «control» ChatAgent
    participant LlmClient as «client» LlmClient
    participant AgentToolExecutor as «control» AgentToolExecutor
    participant SimulationProposer as «control» SimulationProposer
    participant SimulationAPI as «service» simulation-service
    participant WeatherPlatformClient as «client» WeatherPlatformClient
    participant SimulationActionRunner as «control» SimulationActionRunner
    participant AnswerWriter as «control» AnswerWriter
    U->>UI: Nhập yêu cầu mô phỏng
    UI->>ChatController: sendMessage(...)
    ChatController->>ChatService: sendMessage(...)
    ChatService->>ChatConversationRepository: findByIdAndUserId(conversationId, userId)
    ChatConversationRepository-->>ChatService: Hội thoại thuộc người dùng
    ChatService->>ChatMessageRepository: save(userMessage)
    ChatMessageRepository-->>ChatService: Tin nhắn USER đã lưu
    ChatService->>ChatAgent: run(...)
    ChatAgent->>LlmClient: chat(...)
    LlmClient-->>ChatAgent: Lời gọi công cụ đề xuất mô phỏng
    ChatAgent->>AgentToolExecutor: execute(...)
    AgentToolExecutor->>SimulationProposer: propose(...)
    SimulationProposer->>WeatherPlatformClient: getSimulationParams(bearerToken)
    WeatherPlatformClient->>SimulationAPI: GET /api/v1/simulation/params
    SimulationAPI-->>WeatherPlatformClient: Danh mục tham số
    WeatherPlatformClient-->>SimulationProposer: Danh mục tham số
    SimulationProposer->>WeatherPlatformClient: getSimulationLimits(bearerToken)
    WeatherPlatformClient->>SimulationAPI: GET /api/v1/simulation/limits
    SimulationAPI-->>WeatherPlatformClient: Giới hạn mô phỏng
    WeatherPlatformClient-->>SimulationProposer: Giới hạn mô phỏng
    Note over SimulationProposer: Kiểm tra vai trò, địa điểm, khoảng tham số và thời lượng, chưa khởi chạy mô phỏng.
    SimulationProposer-->>AgentToolExecutor: Thông số đã kiểm tra và trạng thái PENDING
    AgentToolExecutor-->>ChatAgent: Thẻ đề xuất PENDING
    ChatAgent-->>ChatService: Đề xuất mô phỏng chờ xác nhận
    ChatService->>ChatMessageRepository: save(assistantMessage)
    ChatMessageRepository-->>ChatService: Tin nhắn ASSISTANT
    ChatService->>ChatConversationRepository: save(conversation)
    ChatConversationRepository-->>ChatService: Hội thoại sau cập nhật
    ChatService-->>ChatController: Tin nhắn chứa thẻ đề xuất PENDING
    ChatController-->>UI: Tin nhắn chứa thẻ đề xuất PENDING
    UI-->>U: Thẻ đề xuất PENDING và nút Xác nhận
    U->>UI: Chọn Xác nhận
    UI->>ChatController: confirmAction(...)
    ChatController->>ChatService: confirmAction(...)
    ChatService->>ChatConversationRepository: findByIdAndUserId(conversationId, userId)
    ChatConversationRepository-->>ChatService: Hội thoại thuộc người dùng
    ChatService->>ChatMessageRepository: findByIdAndConversationId(...)
    ChatMessageRepository-->>ChatService: Tin nhắn chứa đề xuất PENDING
    Note over ChatService: Kiểm tra thẻ còn PENDING và người dùng có quyền mô phỏng.
    ChatService->>SimulationActionRunner: run(action, message, bearerToken)
    SimulationActionRunner->>WeatherPlatformClient: createScenario(payload, bearerToken)
    WeatherPlatformClient->>SimulationAPI: POST /api/v1/simulation/scenarios
    SimulationAPI-->>WeatherPlatformClient: Mã kịch bản
    WeatherPlatformClient-->>SimulationActionRunner: Mã kịch bản
    SimulationActionRunner->>WeatherPlatformClient: runScenario(scenarioId, note, bearerToken)
    WeatherPlatformClient->>SimulationAPI: POST /api/v1/simulation/scenarios/{id}/runs
    SimulationAPI-->>WeatherPlatformClient: Mã phiên QUEUED
    WeatherPlatformClient-->>SimulationActionRunner: Mã phiên QUEUED
    loop Kiểm tra đến khi COMPLETED, FAILED hoặc hết thời gian chờ
    SimulationActionRunner->>WeatherPlatformClient: getSession(sessionId, bearerToken)
    WeatherPlatformClient->>SimulationAPI: GET /api/v1/simulation/sessions/{id}
    SimulationAPI-->>WeatherPlatformClient: Trạng thái phiên
    WeatherPlatformClient-->>SimulationActionRunner: Trạng thái phiên
    end
    Note over SimulationActionRunner: Kịch bản đang xét nhận COMPLETED trong thời gian chờ.
    SimulationActionRunner->>WeatherPlatformClient: getSessionRegionResults(sessionId, regionCode, bearerToken)
    WeatherPlatformClient->>SimulationAPI: GET /api/v1/simulation/sessions/{id}/results/{regionCode}
    SimulationAPI-->>WeatherPlatformClient: Kết quả và đường nền
    WeatherPlatformClient-->>SimulationActionRunner: Kết quả và đường nền
    SimulationActionRunner->>AnswerWriter: write(...)
    AnswerWriter-->>SimulationActionRunner: Giải thích kết quả từ dữ kiện
    Note over SimulationActionRunner: Cập nhật nội dung tin nhắn và trạng thái thẻ CONFIRMED.
    SimulationActionRunner-->>ChatService: Đã cập nhật nội dung và trạng thái thẻ
    ChatService->>ChatMessageRepository: save(message)
    ChatMessageRepository-->>ChatService: Tin nhắn sau xác nhận
    ChatService->>ChatConversationRepository: save(conversation)
    ChatConversationRepository-->>ChatService: Hội thoại sau cập nhật
    ChatService-->>ChatController: Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng
    ChatController-->>UI: Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng
    UI-->>U: Kết quả mô phỏng và thẻ CONFIRMED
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
actor "Người dùng có quyền mô phỏng" as U
participant "«boundary»\nKhung hội thoại trợ lý thời tiết trên web" as UI
participant "«control»\nChatController" as ChatController
participant "«control»\nChatService" as ChatService
participant "«repository»\nChatConversationRepository" as ChatConversationRepository
participant "«repository»\nChatMessageRepository" as ChatMessageRepository
participant "«control»\nChatAgent" as ChatAgent
participant "«client»\nLlmClient" as LlmClient
participant "«control»\nAgentToolExecutor" as AgentToolExecutor
participant "«control»\nSimulationProposer" as SimulationProposer
participant "«service»\nsimulation-service" as SimulationAPI
participant "«client»\nWeatherPlatformClient" as WeatherPlatformClient
participant "«control»\nSimulationActionRunner" as SimulationActionRunner
participant "«control»\nAnswerWriter" as AnswerWriter
U -> UI : Nhập yêu cầu mô phỏng
UI -> ChatController : sendMessage(...)
ChatController -> ChatService : sendMessage(...)
ChatService -> ChatConversationRepository : findByIdAndUserId(conversationId, userId)
ChatConversationRepository --> ChatService : Hội thoại thuộc người dùng
ChatService -> ChatMessageRepository : save(userMessage)
ChatMessageRepository --> ChatService : Tin nhắn USER đã lưu
ChatService -> ChatAgent : run(...)
ChatAgent -> LlmClient : chat(...)
LlmClient --> ChatAgent : Lời gọi công cụ đề xuất mô phỏng
ChatAgent -> AgentToolExecutor : execute(...)
AgentToolExecutor -> SimulationProposer : propose(...)
SimulationProposer -> WeatherPlatformClient : getSimulationParams(bearerToken)
WeatherPlatformClient -> SimulationAPI : GET /api/v1/simulation/params
SimulationAPI --> WeatherPlatformClient : Danh mục tham số
WeatherPlatformClient --> SimulationProposer : Danh mục tham số
SimulationProposer -> WeatherPlatformClient : getSimulationLimits(bearerToken)
WeatherPlatformClient -> SimulationAPI : GET /api/v1/simulation/limits
SimulationAPI --> WeatherPlatformClient : Giới hạn mô phỏng
WeatherPlatformClient --> SimulationProposer : Giới hạn mô phỏng
note over SimulationProposer : Kiểm tra vai trò, địa điểm, khoảng tham số và thời lượng, chưa khởi chạy mô phỏng.
SimulationProposer --> AgentToolExecutor : Thông số đã kiểm tra và trạng thái PENDING
AgentToolExecutor --> ChatAgent : Thẻ đề xuất PENDING
ChatAgent --> ChatService : Đề xuất mô phỏng chờ xác nhận
ChatService -> ChatMessageRepository : save(assistantMessage)
ChatMessageRepository --> ChatService : Tin nhắn ASSISTANT
ChatService -> ChatConversationRepository : save(conversation)
ChatConversationRepository --> ChatService : Hội thoại sau cập nhật
ChatService --> ChatController : Tin nhắn chứa thẻ đề xuất PENDING
ChatController --> UI : Tin nhắn chứa thẻ đề xuất PENDING
UI --> U : Thẻ đề xuất PENDING và nút Xác nhận
U -> UI : Chọn Xác nhận
UI -> ChatController : confirmAction(...)
ChatController -> ChatService : confirmAction(...)
ChatService -> ChatConversationRepository : findByIdAndUserId(conversationId, userId)
ChatConversationRepository --> ChatService : Hội thoại thuộc người dùng
ChatService -> ChatMessageRepository : findByIdAndConversationId(...)
ChatMessageRepository --> ChatService : Tin nhắn chứa đề xuất PENDING
note over ChatService : Kiểm tra thẻ còn PENDING và người dùng có quyền mô phỏng.
ChatService -> SimulationActionRunner : run(action, message, bearerToken)
SimulationActionRunner -> WeatherPlatformClient : createScenario(payload, bearerToken)
WeatherPlatformClient -> SimulationAPI : POST /api/v1/simulation/scenarios
SimulationAPI --> WeatherPlatformClient : Mã kịch bản
WeatherPlatformClient --> SimulationActionRunner : Mã kịch bản
SimulationActionRunner -> WeatherPlatformClient : runScenario(scenarioId, note, bearerToken)
WeatherPlatformClient -> SimulationAPI : POST /api/v1/simulation/scenarios/{id}/runs
SimulationAPI --> WeatherPlatformClient : Mã phiên QUEUED
WeatherPlatformClient --> SimulationActionRunner : Mã phiên QUEUED
loop Kiểm tra đến khi COMPLETED, FAILED hoặc hết thời gian chờ
SimulationActionRunner -> WeatherPlatformClient : getSession(sessionId, bearerToken)
WeatherPlatformClient -> SimulationAPI : GET /api/v1/simulation/sessions/{id}
SimulationAPI --> WeatherPlatformClient : Trạng thái phiên
WeatherPlatformClient --> SimulationActionRunner : Trạng thái phiên
end
note over SimulationActionRunner : Kịch bản đang xét nhận COMPLETED trong thời gian chờ.
SimulationActionRunner -> WeatherPlatformClient : getSessionRegionResults(sessionId, regionCode, bearerToken)
WeatherPlatformClient -> SimulationAPI : GET /api/v1/simulation/sessions/{id}/results/{regionCode}
SimulationAPI --> WeatherPlatformClient : Kết quả và đường nền
WeatherPlatformClient --> SimulationActionRunner : Kết quả và đường nền
SimulationActionRunner -> AnswerWriter : write(...)
AnswerWriter --> SimulationActionRunner : Giải thích kết quả từ dữ kiện
note over SimulationActionRunner : Cập nhật nội dung tin nhắn và trạng thái thẻ CONFIRMED.
SimulationActionRunner --> ChatService : Đã cập nhật nội dung và trạng thái thẻ
ChatService -> ChatMessageRepository : save(message)
ChatMessageRepository --> ChatService : Tin nhắn sau xác nhận
ChatService -> ChatConversationRepository : save(conversation)
ChatConversationRepository --> ChatService : Hội thoại sau cập nhật
ChatService --> ChatController : Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng
ChatController --> UI : Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng
UI --> U : Kết quả mô phỏng và thẻ CONFIRMED
@enduml
```

**Kết quả:** Hội thoại lưu câu hỏi và câu trả lời dựa trên dữ liệu dự báo; kịch bản xác nhận lưu thẻ CONFIRMED cùng kết quả mô phỏng.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `ChatRepositories` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng ChatRepositories; tiếp nhận `init()`, `send(text)`. |
| `ChatServiceApp` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng ChatService (Flutter); tiếp nhận `getConversations()`, `createConversation()`, `sendMessage(conversationId, text, locale)`. |
| `ChatController` | **Control** | API backend — chatbot-service | Đối tượng ChatController; tiếp nhận `listConversations(authentication)`, `createConversation(...)`, `sendMessage(...)`. |
| `ChatService` | **Control** | Xử lý backend — chatbot-service | Đối tượng ChatService; tiếp nhận `listConversations(userId)`, `createConversation(userId, request)`, `sendMessage(...)`. |
| `ChatConversationRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — chatbot-service | Đối tượng ChatConversationRepository; tiếp nhận `findByUserIdOrderByUpdatedAtDesc(userId)`, `save(conversation)`, `findByIdAndUserId(conversationId, userId)`. |
| `ChatMessageRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — chatbot-service | Đối tượng ChatMessageRepository; tiếp nhận `save(userMessage)`, `save(assistantMessage)`. |
| `ChatAgent` | **Control** | Xử lý backend — chatbot-service | Đối tượng ChatAgent; tiếp nhận `run(user, bearerToken, history, question, locale)`, `finish(...)`. |
| `LlmClient` | **Lifeline «client»** | Giao tiếp mô hình ngôn ngữ | Đối tượng LlmClient; tiếp nhận `chat(...)`, `complete(...)`. |
| `AgentToolExecutor` | **Control** | Xử lý backend — chatbot-service | Đối tượng AgentToolExecutor; tiếp nhận `execute(...)`. |
| `ForecastAPI` | **Lifeline «service»** | Dịch vụ backend phối hợp | Đối tượng service2 — API dự báo; tiếp nhận `GET /api/v1/forecast/daily`, `GET /api/v1/forecast/hourly`. |
| `WeatherPlatformClient` | **Lifeline «client»** | Xử lý backend | Đối tượng WeatherPlatformClient; tiếp nhận `getDailyForecast(...)`, `getHourlyForecast(...)`. |

**Mục tiêu và điều kiện trên app:** Người dùng đã đăng nhập vào trợ lý trên app. Kịch bản hỏi đáp xét người dùng chưa có hội thoại và có câu hỏi đủ địa điểm, thời gian; agent và dữ liệu dự báo sẵn sàng. Kịch bản xác nhận xét thẻ PENDING thuộc tài khoản có quyền mô phỏng, thông số hợp lệ và phiên hoàn tất trong thời gian chờ.

**Giả thiết của hình:** Luồng hỏi đáp/đề xuất dùng agent đang khả dụng và đã xác định được địa điểm; không vẽ nhánh dự phòng. Luồng xác nhận minh họa phiên hoàn tất trong thời gian chờ.

**Kịch bản A trên app — tạo hội thoại và hỏi dự báo**

1. Người dùng thao tác trên Trợ lý trên app: Mở trợ lý từ Tài khoản.
2. Trợ lý trên app gọi phương thức `init()` của ChatRepositories.
3. ChatRepositories gọi phương thức `getConversations()` của ChatService (Flutter).
4. ChatService (Flutter) gọi phương thức `listConversations(authentication)` của ChatController.
5. ChatController gọi phương thức `listConversations(userId)` của ChatService.
6. ChatService gọi phương thức `findByUserIdOrderByUpdatedAtDesc(userId)` của ChatConversationRepository.
7. ChatConversationRepository trả về cho ChatService: Chưa có hội thoại.
8. ChatService trả về cho ChatController: Danh sách hội thoại rỗng.
9. ChatController trả về cho ChatService (Flutter): Danh sách hội thoại rỗng.
10. ChatService (Flutter) trả về cho ChatRepositories: Danh sách hội thoại rỗng.
11. ChatRepositories trả về cho Trợ lý trên app: Danh sách hội thoại rỗng.
12. Trợ lý trên app hiển thị cho người dùng: Lời chào và khung nhập câu hỏi.
13. Người dùng thao tác trên Trợ lý trên app: Nhập câu hỏi dự báo đầy đủ địa điểm và thời gian.
14. Trợ lý trên app gọi phương thức `send(text)` của ChatRepositories.
15. ChatRepositories gọi phương thức `createConversation()` của ChatService (Flutter).
16. ChatService (Flutter) gọi phương thức `createConversation(...)` của ChatController.
17. ChatController gọi phương thức `createConversation(userId, request)` của ChatService.
18. ChatService gọi phương thức `save(conversation)` của ChatConversationRepository.
19. ChatConversationRepository trả về cho ChatService: Hội thoại mới.
20. ChatService trả về cho ChatController: Mã hội thoại mới.
21. ChatController trả về cho ChatService (Flutter): Mã hội thoại mới.
22. ChatService (Flutter) trả về cho ChatRepositories: Mã hội thoại mới.
23. ChatRepositories gọi phương thức `sendMessage(conversationId, text, locale)` của ChatService (Flutter).
24. ChatService (Flutter) gọi phương thức `sendMessage(...)` của ChatController.
25. ChatController gọi phương thức `sendMessage(...)` của ChatService.
26. ChatService gọi phương thức `findByIdAndUserId(conversationId, userId)` của ChatConversationRepository.
27. ChatConversationRepository trả về cho ChatService: Hội thoại thuộc người dùng.
28. ChatService gọi phương thức `save(userMessage)` của ChatMessageRepository.
29. ChatMessageRepository trả về cho ChatService: Tin nhắn USER đã lưu.
30. ChatService gọi phương thức `run(user, bearerToken, history, question, locale)` của ChatAgent.
31. ChatAgent gọi phương thức `chat(...)` của LlmClient.
32. LlmClient trả về cho ChatAgent: Lời gọi công cụ dự báo.
33. ChatAgent gọi phương thức `execute(...)` của AgentToolExecutor.
34. AgentToolExecutor gọi phương thức `getDailyForecast(...)` của WeatherPlatformClient.
35. WeatherPlatformClient gửi yêu cầu HTTP `GET /api/v1/forecast/daily` tới service2 — API dự báo.
36. service2 — API dự báo trả về cho WeatherPlatformClient: Dữ liệu dự báo ngày.
37. WeatherPlatformClient trả về cho AgentToolExecutor: Dữ liệu dự báo ngày.
38. AgentToolExecutor gọi phương thức `getHourlyForecast(...)` của WeatherPlatformClient.
39. WeatherPlatformClient gửi yêu cầu HTTP `GET /api/v1/forecast/hourly` tới service2 — API dự báo.
40. service2 — API dự báo trả về cho WeatherPlatformClient: Dữ liệu dự báo giờ.
41. WeatherPlatformClient trả về cho AgentToolExecutor: Dữ liệu dự báo giờ.
42. AgentToolExecutor trả về cho ChatAgent: Dữ kiện dự báo.
43. ChatAgent gọi phương thức `complete(...)` của LlmClient.
44. LlmClient trả về cho ChatAgent: Câu trả lời dựa trên dữ kiện.
45. ChatAgent gọi phương thức nội bộ `finish(...)`.
46. ChatAgent trả về cho ChatAgent: Câu trả lời đã kiểm tra.
47. ChatAgent trả về cho ChatService: Câu trả lời dự báo đã kiểm tra.
48. ChatService gọi phương thức `save(assistantMessage)` của ChatMessageRepository.
49. ChatMessageRepository trả về cho ChatService: Tin nhắn ASSISTANT.
50. ChatService gọi phương thức `save(conversation)` của ChatConversationRepository.
51. ChatConversationRepository trả về cho ChatService: Hội thoại sau cập nhật.
52. ChatService trả về cho ChatController: Cặp tin nhắn và hội thoại mới nhất.
53. ChatController trả về cho ChatService (Flutter): Cặp tin nhắn và hội thoại mới nhất.
54. ChatService (Flutter) trả về cho ChatRepositories: Cặp tin nhắn và hội thoại mới nhất.
55. ChatRepositories trả về cho Trợ lý trên app: Cặp tin nhắn và lịch sử đã cập nhật.
56. Trợ lý trên app hiển thị cho người dùng: Thay tin tạm bằng câu trả lời dự báo đã lưu.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Trợ lý trên app
    participant ChatRepositories as «control» ChatRepositories
    participant ChatServiceApp as «control» ChatService (Flutter)
    participant ChatController as «control» ChatController
    participant ChatService as «control» ChatService
    participant ChatConversationRepository as «repository» ChatConversationRepository
    participant ChatMessageRepository as «repository» ChatMessageRepository
    participant ChatAgent as «control» ChatAgent
    participant LlmClient as «client» LlmClient
    participant AgentToolExecutor as «control» AgentToolExecutor
    participant ForecastAPI as «service» service2 — API dự báo
    participant WeatherPlatformClient as «client» WeatherPlatformClient
    U->>UI: Mở trợ lý từ Tài khoản
    UI->>ChatRepositories: init()
    ChatRepositories->>ChatServiceApp: getConversations()
    ChatServiceApp->>ChatController: listConversations(authentication)
    ChatController->>ChatService: listConversations(userId)
    ChatService->>ChatConversationRepository: findByUserIdOrderByUpdatedAtDesc(userId)
    ChatConversationRepository-->>ChatService: Chưa có hội thoại
    ChatService-->>ChatController: Danh sách hội thoại rỗng
    ChatController-->>ChatServiceApp: Danh sách hội thoại rỗng
    ChatServiceApp-->>ChatRepositories: Danh sách hội thoại rỗng
    ChatRepositories-->>UI: Danh sách hội thoại rỗng
    UI-->>U: Lời chào và khung nhập câu hỏi
    U->>UI: Nhập câu hỏi dự báo đầy đủ địa điểm và thời gian
    UI->>ChatRepositories: send(text)
    Note over ChatRepositories,UI: Hiển thị tin nhắn tạm và trạng thái đang trả lời.
    ChatRepositories->>ChatServiceApp: createConversation()
    ChatServiceApp->>ChatController: createConversation(...)
    ChatController->>ChatService: createConversation(userId, request)
    ChatService->>ChatConversationRepository: save(conversation)
    ChatConversationRepository-->>ChatService: Hội thoại mới
    ChatService-->>ChatController: Mã hội thoại mới
    ChatController-->>ChatServiceApp: Mã hội thoại mới
    ChatServiceApp-->>ChatRepositories: Mã hội thoại mới
    ChatRepositories->>ChatServiceApp: sendMessage(conversationId, text, locale)
    ChatServiceApp->>ChatController: sendMessage(...)
    ChatController->>ChatService: sendMessage(...)
    ChatService->>ChatConversationRepository: findByIdAndUserId(conversationId, userId)
    ChatConversationRepository-->>ChatService: Hội thoại thuộc người dùng
    ChatService->>ChatMessageRepository: save(userMessage)
    ChatMessageRepository-->>ChatService: Tin nhắn USER đã lưu
    ChatService->>ChatAgent: run(user, bearerToken, history, question, locale)
    ChatAgent->>LlmClient: chat(...)
    LlmClient-->>ChatAgent: Lời gọi công cụ dự báo
    ChatAgent->>AgentToolExecutor: execute(...)
    AgentToolExecutor->>WeatherPlatformClient: getDailyForecast(...)
    WeatherPlatformClient->>ForecastAPI: GET /api/v1/forecast/daily
    ForecastAPI-->>WeatherPlatformClient: Dữ liệu dự báo ngày
    WeatherPlatformClient-->>AgentToolExecutor: Dữ liệu dự báo ngày
    AgentToolExecutor->>WeatherPlatformClient: getHourlyForecast(...)
    WeatherPlatformClient->>ForecastAPI: GET /api/v1/forecast/hourly
    ForecastAPI-->>WeatherPlatformClient: Dữ liệu dự báo giờ
    WeatherPlatformClient-->>AgentToolExecutor: Dữ liệu dự báo giờ
    AgentToolExecutor-->>ChatAgent: Dữ kiện dự báo
    ChatAgent->>LlmClient: complete(...)
    LlmClient-->>ChatAgent: Câu trả lời dựa trên dữ kiện
    ChatAgent->>ChatAgent: finish(...)
    ChatAgent-->>ChatAgent: Câu trả lời đã kiểm tra
    ChatAgent-->>ChatService: Câu trả lời dự báo đã kiểm tra
    ChatService->>ChatMessageRepository: save(assistantMessage)
    ChatMessageRepository-->>ChatService: Tin nhắn ASSISTANT
    ChatService->>ChatConversationRepository: save(conversation)
    ChatConversationRepository-->>ChatService: Hội thoại sau cập nhật
    ChatService-->>ChatController: Cặp tin nhắn và hội thoại mới nhất
    ChatController-->>ChatServiceApp: Cặp tin nhắn và hội thoại mới nhất
    ChatServiceApp-->>ChatRepositories: Cặp tin nhắn và hội thoại mới nhất
    ChatRepositories-->>UI: Cặp tin nhắn và lịch sử đã cập nhật
    UI-->>U: Thay tin tạm bằng câu trả lời dự báo đã lưu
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
actor "Người dùng trên app" as U
participant "«boundary»\nTrợ lý trên app" as UI
participant "«control»\nChatRepositories" as ChatRepositories
participant "«control»\nChatService (Flutter)" as ChatServiceApp
participant "«control»\nChatController" as ChatController
participant "«control»\nChatService" as ChatService
participant "«repository»\nChatConversationRepository" as ChatConversationRepository
participant "«repository»\nChatMessageRepository" as ChatMessageRepository
participant "«control»\nChatAgent" as ChatAgent
participant "«client»\nLlmClient" as LlmClient
participant "«control»\nAgentToolExecutor" as AgentToolExecutor
participant "«service»\nservice2 — API dự báo" as ForecastAPI
participant "«client»\nWeatherPlatformClient" as WeatherPlatformClient
U -> UI : Mở trợ lý từ Tài khoản
UI -> ChatRepositories : init()
ChatRepositories -> ChatServiceApp : getConversations()
ChatServiceApp -> ChatController : listConversations(authentication)
ChatController -> ChatService : listConversations(userId)
ChatService -> ChatConversationRepository : findByUserIdOrderByUpdatedAtDesc(userId)
ChatConversationRepository --> ChatService : Chưa có hội thoại
ChatService --> ChatController : Danh sách hội thoại rỗng
ChatController --> ChatServiceApp : Danh sách hội thoại rỗng
ChatServiceApp --> ChatRepositories : Danh sách hội thoại rỗng
ChatRepositories --> UI : Danh sách hội thoại rỗng
UI --> U : Lời chào và khung nhập câu hỏi
U -> UI : Nhập câu hỏi dự báo đầy đủ địa điểm và thời gian
UI -> ChatRepositories : send(text)
note over ChatRepositories,UI : Hiển thị tin nhắn tạm và trạng thái đang trả lời.
ChatRepositories -> ChatServiceApp : createConversation()
ChatServiceApp -> ChatController : createConversation(...)
ChatController -> ChatService : createConversation(userId, request)
ChatService -> ChatConversationRepository : save(conversation)
ChatConversationRepository --> ChatService : Hội thoại mới
ChatService --> ChatController : Mã hội thoại mới
ChatController --> ChatServiceApp : Mã hội thoại mới
ChatServiceApp --> ChatRepositories : Mã hội thoại mới
ChatRepositories -> ChatServiceApp : sendMessage(conversationId, text, locale)
ChatServiceApp -> ChatController : sendMessage(...)
ChatController -> ChatService : sendMessage(...)
ChatService -> ChatConversationRepository : findByIdAndUserId(conversationId, userId)
ChatConversationRepository --> ChatService : Hội thoại thuộc người dùng
ChatService -> ChatMessageRepository : save(userMessage)
ChatMessageRepository --> ChatService : Tin nhắn USER đã lưu
ChatService -> ChatAgent : run(user, bearerToken, history, question, locale)
ChatAgent -> LlmClient : chat(...)
LlmClient --> ChatAgent : Lời gọi công cụ dự báo
ChatAgent -> AgentToolExecutor : execute(...)
AgentToolExecutor -> WeatherPlatformClient : getDailyForecast(...)
WeatherPlatformClient -> ForecastAPI : GET /api/v1/forecast/daily
ForecastAPI --> WeatherPlatformClient : Dữ liệu dự báo ngày
WeatherPlatformClient --> AgentToolExecutor : Dữ liệu dự báo ngày
AgentToolExecutor -> WeatherPlatformClient : getHourlyForecast(...)
WeatherPlatformClient -> ForecastAPI : GET /api/v1/forecast/hourly
ForecastAPI --> WeatherPlatformClient : Dữ liệu dự báo giờ
WeatherPlatformClient --> AgentToolExecutor : Dữ liệu dự báo giờ
AgentToolExecutor --> ChatAgent : Dữ kiện dự báo
ChatAgent -> LlmClient : complete(...)
LlmClient --> ChatAgent : Câu trả lời dựa trên dữ kiện
ChatAgent -> ChatAgent : finish(...)
ChatAgent --> ChatAgent : Câu trả lời đã kiểm tra
ChatAgent --> ChatService : Câu trả lời dự báo đã kiểm tra
ChatService -> ChatMessageRepository : save(assistantMessage)
ChatMessageRepository --> ChatService : Tin nhắn ASSISTANT
ChatService -> ChatConversationRepository : save(conversation)
ChatConversationRepository --> ChatService : Hội thoại sau cập nhật
ChatService --> ChatController : Cặp tin nhắn và hội thoại mới nhất
ChatController --> ChatServiceApp : Cặp tin nhắn và hội thoại mới nhất
ChatServiceApp --> ChatRepositories : Cặp tin nhắn và hội thoại mới nhất
ChatRepositories --> UI : Cặp tin nhắn và lịch sử đã cập nhật
UI --> U : Thay tin tạm bằng câu trả lời dự báo đã lưu
@enduml
```

**Kịch bản B trên app — xác nhận mô phỏng thành công**

**Các đối tượng của kịch bản:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `ChatRepositories` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng ChatRepositories; tiếp nhận `confirm(messageId)`. |
| `ChatServiceApp` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng ChatService (Flutter); tiếp nhận `confirmAction(conversationId, messageId)`. |
| `ChatController` | **Control** | API backend — chatbot-service | Đối tượng ChatController; tiếp nhận `confirmAction(...)`. |
| `ChatService` | **Control** | Xử lý backend — chatbot-service | Đối tượng ChatService; tiếp nhận `confirmAction(...)`. |
| `ChatConversationRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — chatbot-service | Đối tượng ChatConversationRepository; tiếp nhận `findByIdAndUserId(conversationId, userId)`, `save(conversation)`. |
| `ChatMessageRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — chatbot-service | Đối tượng ChatMessageRepository; tiếp nhận `findByIdAndConversationId(...)`, `save(message)`. |
| `SimulationActionRunner` | **Control** | Xử lý backend — chatbot-service | Đối tượng SimulationActionRunner; tiếp nhận `run(action, message, bearerToken)`. |
| `SimulationAPI` | **Lifeline «service»** | Dịch vụ backend phối hợp | Đối tượng simulation-service; tiếp nhận `POST /api/v1/simulation/scenarios`, `POST /api/v1/simulation/scenarios/{id}/runs`, `GET /api/v1/simulation/sessions/{id}`, `GET /api/v1/simulation/sessions/{id}/results/{regionCode}`. |
| `WeatherPlatformClient` | **Lifeline «client»** | Xử lý backend | Đối tượng WeatherPlatformClient; tiếp nhận `createScenario(payload, bearerToken)`, `runScenario(scenarioId, note, bearerToken)`, `getSession(sessionId, bearerToken)`, `getSessionRegionResults(sessionId, regionCode, bearerToken)`. |
| `AnswerWriter` | **Control** | Xử lý backend — chatbot-service | Đối tượng AnswerWriter; tiếp nhận `write(...)`. |

1. Người dùng thao tác trên Thẻ đề xuất trong màn hình chat: Chọn Xác nhận trên thẻ mô phỏng.
2. Thẻ đề xuất trong màn hình chat gọi phương thức `confirm(messageId)` của ChatRepositories.
3. ChatRepositories gọi phương thức `confirmAction(conversationId, messageId)` của ChatService (Flutter).
4. ChatService (Flutter) gọi phương thức `confirmAction(...)` của ChatController.
5. ChatController gọi phương thức `confirmAction(...)` của ChatService.
6. ChatService gọi phương thức `findByIdAndUserId(conversationId, userId)` của ChatConversationRepository.
7. ChatConversationRepository trả về cho ChatService: Hội thoại thuộc người dùng.
8. ChatService gọi phương thức `findByIdAndConversationId(...)` của ChatMessageRepository.
9. ChatMessageRepository trả về cho ChatService: Tin nhắn chứa đề xuất PENDING.
10. ChatService gọi phương thức `run(action, message, bearerToken)` của SimulationActionRunner.
11. SimulationActionRunner gọi phương thức `createScenario(payload, bearerToken)` của WeatherPlatformClient.
12. WeatherPlatformClient gửi yêu cầu HTTP `POST /api/v1/simulation/scenarios` tới simulation-service.
13. simulation-service trả về cho WeatherPlatformClient: Mã kịch bản.
14. WeatherPlatformClient trả về cho SimulationActionRunner: Mã kịch bản.
15. SimulationActionRunner gọi phương thức `runScenario(scenarioId, note, bearerToken)` của WeatherPlatformClient.
16. WeatherPlatformClient gửi yêu cầu HTTP `POST /api/v1/simulation/scenarios/{id}/runs` tới simulation-service.
17. simulation-service trả về cho WeatherPlatformClient: Mã phiên QUEUED.
18. WeatherPlatformClient trả về cho SimulationActionRunner: Mã phiên QUEUED.
19. SimulationActionRunner gọi phương thức `getSession(sessionId, bearerToken)` của WeatherPlatformClient.
20. WeatherPlatformClient gửi yêu cầu HTTP `GET /api/v1/simulation/sessions/{id}` tới simulation-service.
21. simulation-service trả về cho WeatherPlatformClient: Trạng thái phiên.
22. WeatherPlatformClient trả về cho SimulationActionRunner: Trạng thái phiên.
23. SimulationActionRunner gọi phương thức `getSessionRegionResults(sessionId, regionCode, bearerToken)` của WeatherPlatformClient.
24. WeatherPlatformClient gửi yêu cầu HTTP `GET /api/v1/simulation/sessions/{id}/results/{regionCode}` tới simulation-service.
25. simulation-service trả về cho WeatherPlatformClient: Kết quả và đường nền.
26. WeatherPlatformClient trả về cho SimulationActionRunner: Kết quả và đường nền.
27. SimulationActionRunner gọi phương thức `write(...)` của AnswerWriter.
28. AnswerWriter trả về cho SimulationActionRunner: Giải thích kết quả từ dữ kiện.
29. SimulationActionRunner trả về cho ChatService: Đã cập nhật nội dung và trạng thái thẻ.
30. ChatService gọi phương thức `save(message)` của ChatMessageRepository.
31. ChatMessageRepository trả về cho ChatService: Tin nhắn sau xác nhận.
32. ChatService gọi phương thức `save(conversation)` của ChatConversationRepository.
33. ChatConversationRepository trả về cho ChatService: Hội thoại sau cập nhật.
34. ChatService trả về cho ChatController: Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng.
35. ChatController trả về cho ChatService (Flutter): Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng.
36. ChatService (Flutter) trả về cho ChatRepositories: Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng.
37. ChatRepositories trả về cho Thẻ đề xuất trong màn hình chat: Tin nhắn sau xác nhận.
38. Thẻ đề xuất trong màn hình chat hiển thị cho người dùng: Kết quả mô phỏng và thẻ CONFIRMED.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền mô phỏng trên app
    participant UI as «boundary» Thẻ đề xuất trong màn hình chat
    participant ChatRepositories as «control» ChatRepositories
    participant ChatServiceApp as «control» ChatService (Flutter)
    participant ChatController as «control» ChatController
    participant ChatService as «control» ChatService
    participant ChatConversationRepository as «repository» ChatConversationRepository
    participant ChatMessageRepository as «repository» ChatMessageRepository
    participant SimulationActionRunner as «control» SimulationActionRunner
    participant SimulationAPI as «service» simulation-service
    participant WeatherPlatformClient as «client» WeatherPlatformClient
    participant AnswerWriter as «control» AnswerWriter
    U->>UI: Chọn Xác nhận trên thẻ mô phỏng
    UI->>ChatRepositories: confirm(messageId)
    Note over ChatRepositories,UI: Khóa thao tác của thẻ khi đang gửi yêu cầu.
    ChatRepositories->>ChatServiceApp: confirmAction(conversationId, messageId)
    ChatServiceApp->>ChatController: confirmAction(...)
    ChatController->>ChatService: confirmAction(...)
    ChatService->>ChatConversationRepository: findByIdAndUserId(conversationId, userId)
    ChatConversationRepository-->>ChatService: Hội thoại thuộc người dùng
    ChatService->>ChatMessageRepository: findByIdAndConversationId(...)
    ChatMessageRepository-->>ChatService: Tin nhắn chứa đề xuất PENDING
    Note over ChatService: Kiểm tra thẻ còn PENDING và người dùng có quyền mô phỏng.
    ChatService->>SimulationActionRunner: run(action, message, bearerToken)
    SimulationActionRunner->>WeatherPlatformClient: createScenario(payload, bearerToken)
    WeatherPlatformClient->>SimulationAPI: POST /api/v1/simulation/scenarios
    SimulationAPI-->>WeatherPlatformClient: Mã kịch bản
    WeatherPlatformClient-->>SimulationActionRunner: Mã kịch bản
    SimulationActionRunner->>WeatherPlatformClient: runScenario(scenarioId, note, bearerToken)
    WeatherPlatformClient->>SimulationAPI: POST /api/v1/simulation/scenarios/{id}/runs
    SimulationAPI-->>WeatherPlatformClient: Mã phiên QUEUED
    WeatherPlatformClient-->>SimulationActionRunner: Mã phiên QUEUED
    loop Kiểm tra đến khi COMPLETED, FAILED hoặc hết thời gian chờ
    SimulationActionRunner->>WeatherPlatformClient: getSession(sessionId, bearerToken)
    WeatherPlatformClient->>SimulationAPI: GET /api/v1/simulation/sessions/{id}
    SimulationAPI-->>WeatherPlatformClient: Trạng thái phiên
    WeatherPlatformClient-->>SimulationActionRunner: Trạng thái phiên
    end
    Note over SimulationActionRunner: Kịch bản đang xét nhận COMPLETED trong thời gian chờ.
    SimulationActionRunner->>WeatherPlatformClient: getSessionRegionResults(sessionId, regionCode, bearerToken)
    WeatherPlatformClient->>SimulationAPI: GET /api/v1/simulation/sessions/{id}/results/{regionCode}
    SimulationAPI-->>WeatherPlatformClient: Kết quả và đường nền
    WeatherPlatformClient-->>SimulationActionRunner: Kết quả và đường nền
    SimulationActionRunner->>AnswerWriter: write(...)
    AnswerWriter-->>SimulationActionRunner: Giải thích kết quả từ dữ kiện
    Note over SimulationActionRunner: Cập nhật nội dung tin nhắn và trạng thái thẻ CONFIRMED.
    SimulationActionRunner-->>ChatService: Đã cập nhật nội dung và trạng thái thẻ
    ChatService->>ChatMessageRepository: save(message)
    ChatMessageRepository-->>ChatService: Tin nhắn sau xác nhận
    ChatService->>ChatConversationRepository: save(conversation)
    ChatConversationRepository-->>ChatService: Hội thoại sau cập nhật
    ChatService-->>ChatController: Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng
    ChatController-->>ChatServiceApp: Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng
    ChatServiceApp-->>ChatRepositories: Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng
    ChatRepositories-->>UI: Tin nhắn sau xác nhận
    UI-->>U: Kết quả mô phỏng và thẻ CONFIRMED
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
actor "Người dùng có quyền mô phỏng trên app" as U
participant "«boundary»\nThẻ đề xuất trong màn hình chat" as UI
participant "«control»\nChatRepositories" as ChatRepositories
participant "«control»\nChatService (Flutter)" as ChatServiceApp
participant "«control»\nChatController" as ChatController
participant "«control»\nChatService" as ChatService
participant "«repository»\nChatConversationRepository" as ChatConversationRepository
participant "«repository»\nChatMessageRepository" as ChatMessageRepository
participant "«control»\nSimulationActionRunner" as SimulationActionRunner
participant "«service»\nsimulation-service" as SimulationAPI
participant "«client»\nWeatherPlatformClient" as WeatherPlatformClient
participant "«control»\nAnswerWriter" as AnswerWriter
U -> UI : Chọn Xác nhận trên thẻ mô phỏng
UI -> ChatRepositories : confirm(messageId)
note over ChatRepositories,UI : Khóa thao tác của thẻ khi đang gửi yêu cầu.
ChatRepositories -> ChatServiceApp : confirmAction(conversationId, messageId)
ChatServiceApp -> ChatController : confirmAction(...)
ChatController -> ChatService : confirmAction(...)
ChatService -> ChatConversationRepository : findByIdAndUserId(conversationId, userId)
ChatConversationRepository --> ChatService : Hội thoại thuộc người dùng
ChatService -> ChatMessageRepository : findByIdAndConversationId(...)
ChatMessageRepository --> ChatService : Tin nhắn chứa đề xuất PENDING
note over ChatService : Kiểm tra thẻ còn PENDING và người dùng có quyền mô phỏng.
ChatService -> SimulationActionRunner : run(action, message, bearerToken)
SimulationActionRunner -> WeatherPlatformClient : createScenario(payload, bearerToken)
WeatherPlatformClient -> SimulationAPI : POST /api/v1/simulation/scenarios
SimulationAPI --> WeatherPlatformClient : Mã kịch bản
WeatherPlatformClient --> SimulationActionRunner : Mã kịch bản
SimulationActionRunner -> WeatherPlatformClient : runScenario(scenarioId, note, bearerToken)
WeatherPlatformClient -> SimulationAPI : POST /api/v1/simulation/scenarios/{id}/runs
SimulationAPI --> WeatherPlatformClient : Mã phiên QUEUED
WeatherPlatformClient --> SimulationActionRunner : Mã phiên QUEUED
loop Kiểm tra đến khi COMPLETED, FAILED hoặc hết thời gian chờ
SimulationActionRunner -> WeatherPlatformClient : getSession(sessionId, bearerToken)
WeatherPlatformClient -> SimulationAPI : GET /api/v1/simulation/sessions/{id}
SimulationAPI --> WeatherPlatformClient : Trạng thái phiên
WeatherPlatformClient --> SimulationActionRunner : Trạng thái phiên
end
note over SimulationActionRunner : Kịch bản đang xét nhận COMPLETED trong thời gian chờ.
SimulationActionRunner -> WeatherPlatformClient : getSessionRegionResults(sessionId, regionCode, bearerToken)
WeatherPlatformClient -> SimulationAPI : GET /api/v1/simulation/sessions/{id}/results/{regionCode}
SimulationAPI --> WeatherPlatformClient : Kết quả và đường nền
WeatherPlatformClient --> SimulationActionRunner : Kết quả và đường nền
SimulationActionRunner -> AnswerWriter : write(...)
AnswerWriter --> SimulationActionRunner : Giải thích kết quả từ dữ kiện
note over SimulationActionRunner : Cập nhật nội dung tin nhắn và trạng thái thẻ CONFIRMED.
SimulationActionRunner --> ChatService : Đã cập nhật nội dung và trạng thái thẻ
ChatService -> ChatMessageRepository : save(message)
ChatMessageRepository --> ChatService : Tin nhắn sau xác nhận
ChatService -> ChatConversationRepository : save(conversation)
ChatConversationRepository --> ChatService : Hội thoại sau cập nhật
ChatService --> ChatController : Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng
ChatController --> ChatServiceApp : Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng
ChatServiceApp --> ChatRepositories : Tin nhắn với thẻ CONFIRMED và kết quả mô phỏng
ChatRepositories --> UI : Tin nhắn sau xác nhận
UI --> U : Kết quả mô phỏng và thẻ CONFIRMED
@enduml
```

**Kết quả trên app:** App hiển thị câu trả lời trong hội thoại mới; khi xác nhận mô phỏng thành công, thẻ được cập nhật thành CONFIRMED kèm kết quả.

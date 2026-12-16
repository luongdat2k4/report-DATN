### 4.13. Module trao đổi với trợ lý thời tiết

> **Phần trình bày rút gọn đề xuất:** Chọn một biểu đồ tuần tự đại diện trên web. Giao diện gửi câu hỏi dự báo đến dịch vụ hội thoại; trợ lý truy xuất dữ liệu cần thiết và trả câu trả lời về giao diện.
>
> **Phần đầy đủ:** Các biểu đồ và mô tả hiện có được giữ bên dưới để đối chiếu và lựa chọn khi dàn trang.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.13. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn A: Hỏi đáp dự báo thời tiết.**

**Điều kiện:** Người dùng đã đăng nhập và mở hội thoại thuộc tài khoản; câu hỏi đủ địa điểm, thời gian và nguồn dự báo có dữ liệu.

**Các đối tượng chính:** Hỏi đáp dự báo thời tiết (web); ChatController; ChatService; ChatAgent.

**Kịch bản:**

1. Người dùng nhập câu hỏi dự báo và gửi.
2. Giao diện gọi `ChatController.sendMessage(...)`, controller chuyển tới ChatService.
3. ChatService kiểm tra hội thoại, lưu câu hỏi và gọi `ChatAgent.run(...)` để xử lý.
4. ChatAgent lấy dữ liệu dự báo qua công cụ, tạo và kiểm tra câu trả lời.
5. ChatService lưu phản hồi; kết quả trả về giao diện để hiển thị.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Hỏi đáp dự báo thời tiết (web)
    participant ChatController as «control» ChatController
    participant ChatService as «control» ChatService
    participant ChatAgent as «control» ChatAgent
    U->>UI: Nhập câu hỏi dự báo và chọn Gửi
    activate UI
    UI->>ChatController: sendMessage(...)
    activate ChatController
    ChatController->>ChatService: sendMessage(...)
    activate ChatService
    ChatService->>ChatAgent: run(user, bearerToken, history, question, locale)
    activate ChatAgent
    Note over ChatAgent: Tra cứu dự báo qua công cụ, tạo và kiểm tra câu trả lời.
    ChatAgent-->>ChatService: Câu trả lời dự báo
    deactivate ChatAgent
    Note over ChatService: Lưu câu hỏi, phản hồi và cập nhật hội thoại.
    ChatService-->>ChatController: Câu hỏi và phản hồi
    deactivate ChatService
    ChatController-->>UI: Câu hỏi và phản hồi
    deactivate ChatController
    UI-->>U: Hiển thị câu trả lời dự báo
    deactivate UI
```

**Hình 2.54: Biểu đồ tuần tự hỏi đáp dự báo thời tiết trên web**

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
boundary "Hỏi đáp dự báo thời tiết (web)" as UI
control "ChatController" as ChatController
control "ChatService" as ChatService
control "ChatAgent" as ChatAgent
U -> UI : Nhập câu hỏi dự báo và chọn Gửi
activate UI
UI -> ChatController : sendMessage(...)
activate ChatController
ChatController -> ChatService : sendMessage(...)
activate ChatService
ChatService -> ChatAgent : run(user, bearerToken, history, question, locale)
activate ChatAgent
note over ChatAgent : Tra cứu dự báo qua công cụ, tạo và kiểm tra câu trả lời.
ChatAgent --> ChatService : Câu trả lời dự báo
deactivate ChatAgent
note over ChatService : Lưu câu hỏi, phản hồi và cập nhật hội thoại.
ChatService --> ChatController : Câu hỏi và phản hồi
deactivate ChatService
ChatController --> UI : Câu hỏi và phản hồi
deactivate ChatController
UI --> U : Hiển thị câu trả lời dự báo
deactivate UI
@enduml
```

**Kết quả:** Câu hỏi và câu trả lời dựa trên dữ liệu dự báo được lưu trong hội thoại.

**Kịch bản chuẩn B: Xác nhận mô phỏng qua trợ lý.**

**Điều kiện:** Người dùng có quyền mô phỏng; đề xuất PENDING thuộc hội thoại hiện tại, tham số hợp lệ và mô hình sẵn sàng. Phiên hoàn tất trong thời gian chờ.

**Các đối tượng chính:** Xác nhận mô phỏng qua trợ lý (web); ChatController; ChatService; SimulationActionRunner; WeatherPlatformClient.

**Kịch bản:**

1. Người dùng chọn Xác nhận trên đề xuất mô phỏng.
2. Giao diện gọi `ChatController.confirmAction(...)`; controller gọi `ChatService.confirmAction(...)`.
3. ChatService kiểm tra đề xuất và gọi `SimulationActionRunner.run(...)` để tạo kịch bản, chạy và theo dõi phiên.
4. Phiên COMPLETED thì hệ thống lấy kết quả, tạo phần giải thích và lưu thẻ CONFIRMED.
5. Phản hồi trả về giao diện; giao diện hiển thị kết quả và thẻ đã xác nhận.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Xác nhận mô phỏng qua trợ lý (web)
    participant ChatController as «control» ChatController
    participant ChatService as «control» ChatService
    participant SimulationActionRunner as «control» SimulationActionRunner
    participant WeatherPlatformClient as «control» WeatherPlatformClient
    U->>UI: Chọn Xác nhận mô phỏng
    activate UI
    UI->>ChatController: confirmAction(...)
    activate ChatController
    ChatController->>ChatService: confirmAction(...)
    activate ChatService
    ChatService->>SimulationActionRunner: run(action, message, bearerToken)
    activate SimulationActionRunner
    SimulationActionRunner->>WeatherPlatformClient: createScenario(payload, bearerToken)
    activate WeatherPlatformClient
    WeatherPlatformClient-->>SimulationActionRunner: Mã kịch bản
    deactivate WeatherPlatformClient
    SimulationActionRunner->>WeatherPlatformClient: runScenario(scenarioId, note, bearerToken)
    activate WeatherPlatformClient
    WeatherPlatformClient-->>SimulationActionRunner: Mã phiên QUEUED
    deactivate WeatherPlatformClient
    Note over SimulationActionRunner: Dịch vụ mô phỏng chạy nền, chọn lượt theo dõi nhận COMPLETED.
    SimulationActionRunner->>WeatherPlatformClient: getSession(sessionId, bearerToken)
    activate WeatherPlatformClient
    WeatherPlatformClient-->>SimulationActionRunner: Phiên COMPLETED
    deactivate WeatherPlatformClient
    SimulationActionRunner->>WeatherPlatformClient: getSessionRegionResults(sessionId, regionCode, bearerToken)
    activate WeatherPlatformClient
    WeatherPlatformClient-->>SimulationActionRunner: Kết quả và đường nền
    deactivate WeatherPlatformClient
    Note over SimulationActionRunner: Tạo giải thích, ChatService lưu phản hồi và thẻ CONFIRMED.
    SimulationActionRunner-->>ChatService: Hoàn tất cập nhật message
    deactivate SimulationActionRunner
    ChatService-->>ChatController: Thẻ CONFIRMED và kết quả
    deactivate ChatService
    ChatController-->>UI: Thẻ CONFIRMED và kết quả
    deactivate ChatController
    UI-->>U: Hiển thị kết quả và thẻ đã xác nhận
    deactivate UI
```

**Hình 2.55: Biểu đồ tuần tự xác nhận mô phỏng qua trợ lý trên web**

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
boundary "Xác nhận mô phỏng qua trợ lý (web)" as UI
control "ChatController" as ChatController
control "ChatService" as ChatService
control "SimulationActionRunner" as SimulationActionRunner
control "WeatherPlatformClient" as WeatherPlatformClient
U -> UI : Chọn Xác nhận mô phỏng
activate UI
UI -> ChatController : confirmAction(...)
activate ChatController
ChatController -> ChatService : confirmAction(...)
activate ChatService
ChatService -> SimulationActionRunner : run(action, message, bearerToken)
activate SimulationActionRunner
SimulationActionRunner -> WeatherPlatformClient : createScenario(payload, bearerToken)
activate WeatherPlatformClient
WeatherPlatformClient --> SimulationActionRunner : Mã kịch bản
deactivate WeatherPlatformClient
SimulationActionRunner -> WeatherPlatformClient : runScenario(scenarioId, note, bearerToken)
activate WeatherPlatformClient
WeatherPlatformClient --> SimulationActionRunner : Mã phiên QUEUED
deactivate WeatherPlatformClient
note over SimulationActionRunner : Dịch vụ mô phỏng chạy nền, chọn lượt theo dõi nhận COMPLETED.
SimulationActionRunner -> WeatherPlatformClient : getSession(sessionId, bearerToken)
activate WeatherPlatformClient
WeatherPlatformClient --> SimulationActionRunner : Phiên COMPLETED
deactivate WeatherPlatformClient
SimulationActionRunner -> WeatherPlatformClient : getSessionRegionResults(sessionId, regionCode, bearerToken)
activate WeatherPlatformClient
WeatherPlatformClient --> SimulationActionRunner : Kết quả và đường nền
deactivate WeatherPlatformClient
note over SimulationActionRunner : Tạo giải thích, ChatService lưu phản hồi và thẻ CONFIRMED.
SimulationActionRunner --> ChatService : Hoàn tất cập nhật message
deactivate SimulationActionRunner
ChatService --> ChatController : Thẻ CONFIRMED và kết quả
deactivate ChatService
ChatController --> UI : Thẻ CONFIRMED và kết quả
deactivate ChatController
UI --> U : Hiển thị kết quả và thẻ đã xác nhận
deactivate UI
@enduml
```

**Kết quả:** Mô phỏng được thực hiện sau xác nhận; kết quả và thẻ CONFIRMED được lưu vào hội thoại.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn A: Hỏi đáp dự báo thời tiết.**

**Điều kiện:** Người dùng đã đăng nhập và mở hội thoại thuộc tài khoản; câu hỏi đủ địa điểm, thời gian và nguồn dự báo có dữ liệu.

**Các đối tượng chính:** Hỏi đáp dự báo thời tiết (app); ChatRepositories; ChatService (Flutter); ChatController; ChatService.

**Kịch bản:**

1. Người dùng nhập câu hỏi dự báo và gửi.
2. Giao diện gọi `ChatRepositories.send(text)`, gửi qua ChatService (Flutter) tới `ChatController.sendMessage(...)`.
3. ChatService kiểm tra hội thoại, lưu câu hỏi và gọi `ChatAgent.run(...)` để xử lý.
4. ChatAgent lấy dữ liệu dự báo qua công cụ, tạo và kiểm tra câu trả lời.
5. ChatService lưu phản hồi; kết quả trả về giao diện để hiển thị.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Hỏi đáp dự báo thời tiết (app)
    participant ChatRepositories as «control» ChatRepositories
    participant ChatServiceApp as «control» ChatService (Flutter)
    participant ChatController as «control» ChatController
    participant ChatService as «control» ChatService
    U->>UI: Nhập câu hỏi dự báo và chọn Gửi
    activate UI
    UI->>ChatRepositories: send(text)
    activate ChatRepositories
    ChatRepositories->>ChatServiceApp: sendMessage(conversationId, text, locale)
    activate ChatServiceApp
    ChatServiceApp->>ChatController: sendMessage(...)
    activate ChatController
    ChatController->>ChatService: sendMessage(...)
    activate ChatService
    Note over ChatService: Kiểm tra hội thoại, gọi ChatAgent.run(...) và lưu câu hỏi/phản hồi.
    ChatService-->>ChatController: Câu hỏi và phản hồi
    deactivate ChatService
    ChatController-->>ChatServiceApp: Câu hỏi và phản hồi
    deactivate ChatController
    ChatServiceApp-->>ChatRepositories: Câu hỏi và phản hồi
    deactivate ChatServiceApp
    ChatRepositories-->>UI: true
    deactivate ChatRepositories
    UI-->>U: Hiển thị câu trả lời dự báo
    deactivate UI
```

**Hình 2.56: Biểu đồ tuần tự hỏi đáp dự báo thời tiết trên ứng dụng di động**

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
boundary "Hỏi đáp dự báo thời tiết (app)" as UI
control "ChatRepositories" as ChatRepositories
control "ChatService (Flutter)" as ChatServiceApp
control "ChatController" as ChatController
control "ChatService" as ChatService
U -> UI : Nhập câu hỏi dự báo và chọn Gửi
activate UI
UI -> ChatRepositories : send(text)
activate ChatRepositories
ChatRepositories -> ChatServiceApp : sendMessage(conversationId, text, locale)
activate ChatServiceApp
ChatServiceApp -> ChatController : sendMessage(...)
activate ChatController
ChatController -> ChatService : sendMessage(...)
activate ChatService
note over ChatService : Kiểm tra hội thoại, gọi ChatAgent.run(...) và lưu câu hỏi/phản hồi.
ChatService --> ChatController : Câu hỏi và phản hồi
deactivate ChatService
ChatController --> ChatServiceApp : Câu hỏi và phản hồi
deactivate ChatController
ChatServiceApp --> ChatRepositories : Câu hỏi và phản hồi
deactivate ChatServiceApp
ChatRepositories --> UI : true
deactivate ChatRepositories
UI --> U : Hiển thị câu trả lời dự báo
deactivate UI
@enduml
```

**Kết quả:** Câu hỏi và câu trả lời dựa trên dữ liệu dự báo được lưu trong hội thoại.

**Kịch bản chuẩn B: Xác nhận mô phỏng qua trợ lý.**

**Điều kiện:** Người dùng có quyền mô phỏng; đề xuất PENDING thuộc hội thoại hiện tại, tham số hợp lệ và mô hình sẵn sàng. Phiên hoàn tất trong thời gian chờ.

**Các đối tượng chính:** Xác nhận mô phỏng qua trợ lý (app); ChatRepositories; ChatService (Flutter); ChatController; ChatService.

**Kịch bản:**

1. Người dùng chọn Xác nhận trên đề xuất mô phỏng.
2. Giao diện gọi `ChatRepositories.confirm(messageId)`, gửi yêu cầu qua ChatService (Flutter) tới ChatController.
3. ChatService kiểm tra đề xuất và gọi `SimulationActionRunner.run(...)` để tạo kịch bản, chạy và theo dõi phiên.
4. Phiên COMPLETED thì hệ thống lấy kết quả, tạo phần giải thích và lưu thẻ CONFIRMED.
5. Phản hồi trả về giao diện; giao diện hiển thị kết quả và thẻ đã xác nhận.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Xác nhận mô phỏng qua trợ lý (app)
    participant ChatRepositories as «control» ChatRepositories
    participant ChatServiceApp as «control» ChatService (Flutter)
    participant ChatController as «control» ChatController
    participant ChatService as «control» ChatService
    U->>UI: Chọn Xác nhận mô phỏng
    activate UI
    UI->>ChatRepositories: confirm(messageId)
    activate ChatRepositories
    ChatRepositories->>ChatServiceApp: confirmAction(conversationId, messageId)
    activate ChatServiceApp
    ChatServiceApp->>ChatController: confirmAction(...)
    activate ChatController
    ChatController->>ChatService: confirmAction(...)
    activate ChatService
    Note over ChatService: Kiểm tra PENDING, gọi SimulationActionRunner.run(...) và lưu kết quả sau khi COMPLETED.
    ChatService-->>ChatController: Thẻ CONFIRMED và kết quả
    deactivate ChatService
    ChatController-->>ChatServiceApp: Thẻ CONFIRMED và kết quả
    deactivate ChatController
    ChatServiceApp-->>ChatRepositories: Thẻ CONFIRMED và kết quả
    deactivate ChatServiceApp
    ChatRepositories-->>UI: Hoàn tất
    deactivate ChatRepositories
    UI-->>U: Hiển thị kết quả và thẻ đã xác nhận
    deactivate UI
```

**Hình 2.57: Biểu đồ tuần tự xác nhận mô phỏng qua trợ lý trên ứng dụng di động**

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
boundary "Xác nhận mô phỏng qua trợ lý (app)" as UI
control "ChatRepositories" as ChatRepositories
control "ChatService (Flutter)" as ChatServiceApp
control "ChatController" as ChatController
control "ChatService" as ChatService
U -> UI : Chọn Xác nhận mô phỏng
activate UI
UI -> ChatRepositories : confirm(messageId)
activate ChatRepositories
ChatRepositories -> ChatServiceApp : confirmAction(conversationId, messageId)
activate ChatServiceApp
ChatServiceApp -> ChatController : confirmAction(...)
activate ChatController
ChatController -> ChatService : confirmAction(...)
activate ChatService
note over ChatService : Kiểm tra PENDING, gọi SimulationActionRunner.run(...) và lưu kết quả sau khi COMPLETED.
ChatService --> ChatController : Thẻ CONFIRMED và kết quả
deactivate ChatService
ChatController --> ChatServiceApp : Thẻ CONFIRMED và kết quả
deactivate ChatController
ChatServiceApp --> ChatRepositories : Thẻ CONFIRMED và kết quả
deactivate ChatServiceApp
ChatRepositories --> UI : Hoàn tất
deactivate ChatRepositories
UI --> U : Hiển thị kết quả và thẻ đã xác nhận
deactivate UI
@enduml
```

**Kết quả:** Mô phỏng được thực hiện sau xác nhận; kết quả và thẻ CONFIRMED được lưu vào hội thoại.

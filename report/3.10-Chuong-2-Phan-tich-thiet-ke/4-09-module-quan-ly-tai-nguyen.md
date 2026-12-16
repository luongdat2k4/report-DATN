### 4.9. Module quản lý nguồn dữ liệu và phiên bản mô hình AI

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.9. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn: Triển khai mô hình AI.**

**Điều kiện:** Quản trị viên đã chọn phiên bản hợp lệ; yêu cầu nạp lại thành công và engine nạp đúng phiên bản.

**Các đối tượng chính:** Triển khai mô hình AI (web); ModelVersionController; ModelVersionService; AiEngineClient.

**Kịch bản:**

1. Quản trị viên chọn phiên bản và xác nhận triển khai.
2. Giao diện gọi `ModelVersionController.updateStatus(id, request)`.
3. ModelVersionService lưu trạng thái DEPLOYED và yêu cầu `AiEngineClient.reloadModels()`.
4. Giao diện gọi `ModelVersionController.engine()` để lấy trạng thái engine.
5. Giao diện hiển thị phiên bản triển khai cùng trạng thái nạp thực tế thành công.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Triển khai mô hình AI (web)
    participant ModelVersionController as «control» ModelVersionController
    participant ModelVersionService as «control» ModelVersionService
    participant AiEngineClient as «control» AiEngineClient
    U->>UI: Chọn phiên bản và xác nhận triển khai
    activate UI
    UI->>ModelVersionController: updateStatus(id, request)
    activate ModelVersionController
    ModelVersionController->>ModelVersionService: updateStatus(id, status)
    activate ModelVersionService
    Note over ModelVersionService: Lưu DEPLOYED và ngừng bản triển khai cũ cùng mục đích.
    ModelVersionService->>AiEngineClient: reloadModels()
    activate AiEngineClient
    AiEngineClient-->>ModelVersionService: Kết quả nạp lại thành công
    deactivate AiEngineClient
    ModelVersionService-->>ModelVersionController: Phiên bản DEPLOYED
    deactivate ModelVersionService
    ModelVersionController-->>UI: Phiên bản DEPLOYED
    deactivate ModelVersionController
    UI->>ModelVersionController: engine()
    activate ModelVersionController
    ModelVersionController->>ModelVersionService: engineStatus()
    activate ModelVersionService
    ModelVersionService-->>ModelVersionController: Trạng thái engine
    deactivate ModelVersionService
    ModelVersionController-->>UI: Engine đã nạp đúng phiên bản
    deactivate ModelVersionController
    UI-->>U: Hiển thị phiên bản và trạng thái engine
    deactivate UI
```

**Hình 2.46: Biểu đồ tuần tự triển khai mô hình AI trên web**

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
boundary "Triển khai mô hình AI (web)" as UI
control "ModelVersionController" as ModelVersionController
control "ModelVersionService" as ModelVersionService
control "AiEngineClient" as AiEngineClient
U -> UI : Chọn phiên bản và xác nhận triển khai
activate UI
UI -> ModelVersionController : updateStatus(id, request)
activate ModelVersionController
ModelVersionController -> ModelVersionService : updateStatus(id, status)
activate ModelVersionService
note over ModelVersionService : Lưu DEPLOYED và ngừng bản triển khai cũ cùng mục đích.
ModelVersionService -> AiEngineClient : reloadModels()
activate AiEngineClient
AiEngineClient --> ModelVersionService : Kết quả nạp lại thành công
deactivate AiEngineClient
ModelVersionService --> ModelVersionController : Phiên bản DEPLOYED
deactivate ModelVersionService
ModelVersionController --> UI : Phiên bản DEPLOYED
deactivate ModelVersionController
UI -> ModelVersionController : engine()
activate ModelVersionController
ModelVersionController -> ModelVersionService : engineStatus()
activate ModelVersionService
ModelVersionService --> ModelVersionController : Trạng thái engine
deactivate ModelVersionService
ModelVersionController --> UI : Engine đã nạp đúng phiên bản
deactivate ModelVersionController
UI --> U : Hiển thị phiên bản và trạng thái engine
deactivate UI
@enduml
```

**Kết quả:** Phiên bản DEPLOYED và engine đã nạp đúng mô hình.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn: Triển khai mô hình AI.**

**Điều kiện:** Quản trị viên đã chọn phiên bản hợp lệ; yêu cầu nạp lại thành công và engine nạp đúng phiên bản.

**Các đối tượng chính:** Triển khai mô hình AI (app); _ModelsTabState; DataAiService; ModelVersionController; ModelVersionService.

**Kịch bản:**

1. Quản trị viên chọn phiên bản và xác nhận triển khai.
2. Giao diện gọi _ModelsTabState._changeStatus(...), gửi yêu cầu qua `DataAiService.updateModelStatus(id, status)`.
3. ModelVersionService lưu trạng thái DEPLOYED và yêu cầu `AiEngineClient.reloadModels()`.
4. App gọi `DataAiService.engine()` để lấy trạng thái engine.
5. Giao diện hiển thị phiên bản triển khai cùng trạng thái nạp thực tế thành công.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Triển khai mô hình AI (app)
    participant ModelsState as «control» _ModelsTabState
    participant DataAiService as «control» DataAiService
    participant ModelVersionController as «control» ModelVersionController
    participant ModelVersionService as «control» ModelVersionService
    U->>UI: Chọn phiên bản và xác nhận triển khai
    activate UI
    UI->>ModelsState: _changeStatus(...)
    activate ModelsState
    ModelsState->>DataAiService: updateModelStatus(id, status)
    activate DataAiService
    DataAiService->>ModelVersionController: updateStatus(id, request)
    activate ModelVersionController
    ModelVersionController->>ModelVersionService: updateStatus(id, status)
    activate ModelVersionService
    Note over ModelVersionService: Lưu trạng thái, gọi AiEngineClient.reloadModels() và vô hiệu cache trạng thái.
    ModelVersionService-->>ModelVersionController: Phiên bản DEPLOYED
    deactivate ModelVersionService
    ModelVersionController-->>DataAiService: Phiên bản DEPLOYED
    deactivate ModelVersionController
    DataAiService-->>ModelsState: Phiên bản DEPLOYED
    deactivate DataAiService
    ModelsState-->>UI: Hoàn tất
    deactivate ModelsState
    ModelsState->>DataAiService: engine()
    activate DataAiService
    DataAiService-->>ModelsState: Engine đã nạp đúng phiên bản
    deactivate DataAiService
    UI-->>U: Hiển thị phiên bản và trạng thái engine
    deactivate UI
```

**Hình 2.47: Biểu đồ tuần tự triển khai mô hình AI trên ứng dụng di động**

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
boundary "Triển khai mô hình AI (app)" as UI
control "_ModelsTabState" as ModelsState
control "DataAiService" as DataAiService
control "ModelVersionController" as ModelVersionController
control "ModelVersionService" as ModelVersionService
U -> UI : Chọn phiên bản và xác nhận triển khai
activate UI
UI -> ModelsState : _changeStatus(...)
activate ModelsState
ModelsState -> DataAiService : updateModelStatus(id, status)
activate DataAiService
DataAiService -> ModelVersionController : updateStatus(id, request)
activate ModelVersionController
ModelVersionController -> ModelVersionService : updateStatus(id, status)
activate ModelVersionService
note over ModelVersionService : Lưu trạng thái, gọi AiEngineClient.reloadModels() và vô hiệu cache trạng thái.
ModelVersionService --> ModelVersionController : Phiên bản DEPLOYED
deactivate ModelVersionService
ModelVersionController --> DataAiService : Phiên bản DEPLOYED
deactivate ModelVersionController
DataAiService --> ModelsState : Phiên bản DEPLOYED
deactivate DataAiService
ModelsState --> UI : Hoàn tất
deactivate ModelsState
ModelsState -> DataAiService : engine()
activate DataAiService
DataAiService --> ModelsState : Engine đã nạp đúng phiên bản
deactivate DataAiService
UI --> U : Hiển thị phiên bản và trạng thái engine
deactivate UI
@enduml
```

**Kết quả:** Phiên bản DEPLOYED và engine đã nạp đúng mô hình.

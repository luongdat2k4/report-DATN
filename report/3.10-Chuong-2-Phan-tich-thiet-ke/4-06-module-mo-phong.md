### 4.6. Module tạo và chạy kịch bản mô phỏng thời tiết

> **Phần trình bày rút gọn đề xuất:** Chọn một biểu đồ tuần tự đại diện trên web. Giao diện tạo kịch bản và yêu cầu chạy; backend tạo phiên, xử lý nền và trả trạng thái để người dùng theo dõi kết quả.
>
> **Phần đầy đủ:** Các biểu đồ và mô tả hiện có được giữ bên dưới để đối chiếu và lựa chọn khi dàn trang.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.6. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn: Tạo và chạy mô phỏng.**

**Điều kiện:** Người dùng có quyền nghiên cứu hoặc quản trị; vùng và tham số hợp lệ, mô hình sẵn sàng. Kịch bản chuẩn chọn chạy ngay và phiên kết thúc thành công.

**Các đối tượng chính:** Tạo và chạy mô phỏng (web); ScenarioController; ScenarioService; SessionController.

**Kịch bản:**

1. Người dùng chọn vùng, thời gian, tham số và lưu kịch bản.
2. Giao diện gọi `ScenarioController.create(user, request)`; controller gọi ScenarioService để lưu kịch bản.
3. Người dùng chọn Chạy; giao diện gọi `ScenarioController.run(...)` và nhận mã phiên đã tiếp nhận.
4. SimulationExecutionService thực thi mô phỏng trong nền và lưu kết quả COMPLETED.
5. Giao diện gọi `SessionController.get(user, id)` để theo dõi; hình minh họa lượt nhận COMPLETED.
6. Giao diện mở phần kết quả tại mục 4.7.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Tạo và chạy mô phỏng (web)
    participant ScenarioController as «control» ScenarioController
    participant ScenarioService as «control» ScenarioService
    participant SessionController as «control» SessionController
    U->>UI: Nhập thông số và chọn Lưu kịch bản
    activate UI
    UI->>ScenarioController: create(user, request)
    activate ScenarioController
    ScenarioController->>ScenarioService: create(user, request)
    activate ScenarioService
    ScenarioService-->>ScenarioController: Kịch bản đã lưu
    deactivate ScenarioService
    ScenarioController-->>UI: Kịch bản mới
    deactivate ScenarioController
    U->>UI: Chọn Chạy mô phỏng
    UI->>ScenarioController: run(user, id, request)
    activate ScenarioController
    ScenarioController-->>UI: Mã phiên QUEUED
    deactivate ScenarioController
    Note over ScenarioController: SimulationExecutionService chạy nền, lưu kết quả và trạng thái COMPLETED.
    UI->>SessionController: get(user, id)
    activate SessionController
    SessionController-->>UI: Phiên COMPLETED
    deactivate SessionController
    UI-->>U: Mở phần kết quả mô phỏng
    deactivate UI
```

**Hình 2.40: Biểu đồ tuần tự tạo và chạy mô phỏng trên web**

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
boundary "Tạo và chạy mô phỏng (web)" as UI
control "ScenarioController" as ScenarioController
control "ScenarioService" as ScenarioService
control "SessionController" as SessionController
U -> UI : Nhập thông số và chọn Lưu kịch bản
activate UI
UI -> ScenarioController : create(user, request)
activate ScenarioController
ScenarioController -> ScenarioService : create(user, request)
activate ScenarioService
ScenarioService --> ScenarioController : Kịch bản đã lưu
deactivate ScenarioService
ScenarioController --> UI : Kịch bản mới
deactivate ScenarioController
U -> UI : Chọn Chạy mô phỏng
UI -> ScenarioController : run(user, id, request)
activate ScenarioController
ScenarioController --> UI : Mã phiên QUEUED
deactivate ScenarioController
note over ScenarioController : SimulationExecutionService chạy nền, lưu kết quả và trạng thái COMPLETED.
UI -> SessionController : get(user, id)
activate SessionController
SessionController --> UI : Phiên COMPLETED
deactivate SessionController
UI --> U : Mở phần kết quả mô phỏng
deactivate UI
@enduml
```

**Kết quả:** Kịch bản được lưu; phiên COMPLETED có kết quả để hiển thị.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn: Tạo và chạy mô phỏng.**

**Điều kiện:** Người dùng có quyền nghiên cứu hoặc quản trị; vùng và tham số hợp lệ, mô hình sẵn sàng. Kịch bản chuẩn chọn chạy ngay và phiên kết thúc thành công.

**Các đối tượng chính:** Tạo và chạy mô phỏng (app); MapSimulationMixin; WeatherMapService.

**Kịch bản:**

1. Người dùng đã mở bảng mô phỏng, điều chỉnh tham số và chọn Bắt đầu.
2. MapSimulationMixin gọi `WeatherMapService.createSimulationScenario(...)` để tạo kịch bản theo tỉnh trong 24 giờ.
3. App gọi runSimulationScenario(scenarioId), nhận mã phiên đã tiếp nhận.
4. SimulationExecutionService thực thi mô phỏng trong nền và lưu kết quả COMPLETED.
5. App gọi getSimulationSession(id) để theo dõi; hình minh họa lượt nhận COMPLETED.
6. App chuyển sang tải và xem kết quả trên bản đồ tại mục 4.7.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Tạo và chạy mô phỏng (app)
    participant MapSimulationMixin as «control» MapSimulationMixin
    participant WeatherMapService as «control» WeatherMapService
    U->>UI: Điều chỉnh tham số và chọn Bắt đầu
    activate UI
    UI->>MapSimulationMixin: startSimulation()
    activate MapSimulationMixin
    MapSimulationMixin->>WeatherMapService: createSimulationScenario(...)
    activate WeatherMapService
    WeatherMapService-->>MapSimulationMixin: scenarioId
    deactivate WeatherMapService
    MapSimulationMixin->>WeatherMapService: runSimulationScenario(scenarioId)
    activate WeatherMapService
    WeatherMapService-->>MapSimulationMixin: Phiên QUEUED
    deactivate WeatherMapService
    MapSimulationMixin-->>UI: Hoàn tất
    deactivate MapSimulationMixin
    Note over MapSimulationMixin: Backend chạy nền, callback _poll theo dõi phiên, chọn lượt nhận COMPLETED.
    MapSimulationMixin->>WeatherMapService: getSimulationSession(id)
    activate WeatherMapService
    WeatherMapService-->>MapSimulationMixin: Phiên COMPLETED
    deactivate WeatherMapService
    UI-->>U: Chuyển sang xem kết quả trên bản đồ
    deactivate UI
```

**Hình 2.41: Biểu đồ tuần tự tạo và chạy mô phỏng trên ứng dụng di động**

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
boundary "Tạo và chạy mô phỏng (app)" as UI
control "MapSimulationMixin" as MapSimulationMixin
control "WeatherMapService" as WeatherMapService
U -> UI : Điều chỉnh tham số và chọn Bắt đầu
activate UI
UI -> MapSimulationMixin : startSimulation()
activate MapSimulationMixin
MapSimulationMixin -> WeatherMapService : createSimulationScenario(...)
activate WeatherMapService
WeatherMapService --> MapSimulationMixin : scenarioId
deactivate WeatherMapService
MapSimulationMixin -> WeatherMapService : runSimulationScenario(scenarioId)
activate WeatherMapService
WeatherMapService --> MapSimulationMixin : Phiên QUEUED
deactivate WeatherMapService
MapSimulationMixin --> UI : Hoàn tất
deactivate MapSimulationMixin
note over MapSimulationMixin : Backend chạy nền, callback _poll theo dõi phiên, chọn lượt nhận COMPLETED.
MapSimulationMixin -> WeatherMapService : getSimulationSession(id)
activate WeatherMapService
WeatherMapService --> MapSimulationMixin : Phiên COMPLETED
deactivate WeatherMapService
UI --> U : Chuyển sang xem kết quả trên bản đồ
deactivate UI
@enduml
```

**Kết quả:** Kịch bản được lưu; phiên COMPLETED có kết quả để hiển thị.

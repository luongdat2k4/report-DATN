### 4.5. Module xem cảnh báo thời tiết và quản lý địa điểm yêu thích

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.5. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn: Xem cảnh báo thời tiết.**

**Điều kiện:** Người dùng mở chức năng Cảnh báo; dữ liệu cảnh báo đã sẵn có.

**Các đối tượng chính:** Xem cảnh báo thời tiết (web); AdvisoryController; AdvisoryService.

**Kịch bản:**

1. Người dùng mở Cảnh báo và chọn tỉnh.
2. Giao diện gọi `AdvisoryController.region(regionCode, commute, user)`.
3. AdvisoryController gọi AdvisoryService để lấy cảnh báo tương ứng.
4. Danh sách trả về giao diện; người dùng xem mức độ và thời gian cảnh báo.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Xem cảnh báo thời tiết (web)
    participant AdvisoryController as «control» AdvisoryController
    participant AdvisoryService as «control» AdvisoryService
    U->>UI: Mở Cảnh báo và chọn tỉnh
    activate UI
    UI->>AdvisoryController: region(regionCode, commute, user)
    activate AdvisoryController
    AdvisoryController->>AdvisoryService: region(regionCode, commute, userId)
    activate AdvisoryService
    Note over AdvisoryService: Tổng hợp dự báo và các nguy cơ liên quan.
    AdvisoryService-->>AdvisoryController: Cảnh báo của tỉnh
    deactivate AdvisoryService
    AdvisoryController-->>UI: Cảnh báo của tỉnh
    deactivate AdvisoryController
    UI-->>U: Hiển thị danh sách và chi tiết cảnh báo
    deactivate UI
```

**Hình 2.38: Biểu đồ tuần tự xem cảnh báo thời tiết trên web**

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
boundary "Xem cảnh báo thời tiết (web)" as UI
control "AdvisoryController" as AdvisoryController
control "AdvisoryService" as AdvisoryService
U -> UI : Mở Cảnh báo và chọn tỉnh
activate UI
UI -> AdvisoryController : region(regionCode, commute, user)
activate AdvisoryController
AdvisoryController -> AdvisoryService : region(regionCode, commute, userId)
activate AdvisoryService
note over AdvisoryService : Tổng hợp dự báo và các nguy cơ liên quan.
AdvisoryService --> AdvisoryController : Cảnh báo của tỉnh
deactivate AdvisoryService
AdvisoryController --> UI : Cảnh báo của tỉnh
deactivate AdvisoryController
UI --> U : Hiển thị danh sách và chi tiết cảnh báo
deactivate UI
@enduml
```

**Kết quả:** Giao diện hiển thị cảnh báo phù hợp.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn: Xem cảnh báo thời tiết.**

**Điều kiện:** Người dùng mở chức năng Cảnh báo; dữ liệu cảnh báo đã sẵn có. Người dùng đã đăng nhập.

**Các đối tượng chính:** Xem cảnh báo thời tiết (app); WeatherMapRepositories; WeatherMapService; AdvisoryController; AdvisoryService.

**Kịch bản:**

1. Người dùng mở Cảnh báo từ Bản đồ.
2. Giao diện gọi `WeatherMapRepositories.loadAdvisories()`, gửi yêu cầu qua `WeatherMapService.getAdvisories()`.
3. AdvisoryController gọi AdvisoryService để lấy cảnh báo tương ứng.
4. Danh sách trả về giao diện; người dùng xem mức độ và thời gian cảnh báo.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Xem cảnh báo thời tiết (app)
    participant WeatherMapRepositories as «control» WeatherMapRepositories
    participant WeatherMapService as «control» WeatherMapService
    participant AdvisoryController as «control» AdvisoryController
    participant AdvisoryService as «control» AdvisoryService
    U->>UI: Mở Cảnh báo từ Bản đồ
    activate UI
    UI->>WeatherMapRepositories: loadAdvisories()
    activate WeatherMapRepositories
    WeatherMapRepositories->>WeatherMapService: getAdvisories()
    activate WeatherMapService
    WeatherMapService->>AdvisoryController: all()
    activate AdvisoryController
    AdvisoryController->>AdvisoryService: all()
    activate AdvisoryService
    AdvisoryService-->>AdvisoryController: Danh sách cảnh báo
    deactivate AdvisoryService
    AdvisoryController-->>WeatherMapService: Danh sách cảnh báo
    deactivate AdvisoryController
    WeatherMapService-->>WeatherMapRepositories: Danh sách cảnh báo
    deactivate WeatherMapService
    WeatherMapRepositories-->>UI: Hoàn tất
    deactivate WeatherMapRepositories
    UI-->>U: Hiển thị danh sách và chi tiết cảnh báo
    deactivate UI
```

**Hình 2.39: Biểu đồ tuần tự xem cảnh báo thời tiết trên ứng dụng di động**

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
boundary "Xem cảnh báo thời tiết (app)" as UI
control "WeatherMapRepositories" as WeatherMapRepositories
control "WeatherMapService" as WeatherMapService
control "AdvisoryController" as AdvisoryController
control "AdvisoryService" as AdvisoryService
U -> UI : Mở Cảnh báo từ Bản đồ
activate UI
UI -> WeatherMapRepositories : loadAdvisories()
activate WeatherMapRepositories
WeatherMapRepositories -> WeatherMapService : getAdvisories()
activate WeatherMapService
WeatherMapService -> AdvisoryController : all()
activate AdvisoryController
AdvisoryController -> AdvisoryService : all()
activate AdvisoryService
AdvisoryService --> AdvisoryController : Danh sách cảnh báo
deactivate AdvisoryService
AdvisoryController --> WeatherMapService : Danh sách cảnh báo
deactivate AdvisoryController
WeatherMapService --> WeatherMapRepositories : Danh sách cảnh báo
deactivate WeatherMapService
WeatherMapRepositories --> UI : Hoàn tất
deactivate WeatherMapRepositories
UI --> U : Hiển thị danh sách và chi tiết cảnh báo
deactivate UI
@enduml
```

**Kết quả:** Giao diện hiển thị cảnh báo phù hợp.

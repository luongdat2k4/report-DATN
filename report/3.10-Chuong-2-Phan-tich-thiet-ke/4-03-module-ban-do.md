### 4.3. Module xem bản đồ thời tiết thời gian thực

> **Phần trình bày rút gọn đề xuất:** Chọn một biểu đồ tuần tự đại diện trên web. Giao diện gửi yêu cầu lớp nhiệt độ, dịch vụ lấy dữ liệu và trả kết quả để cập nhật bản đồ; hình đại diện mô tả luồng web.
>
> **Phần đầy đủ:** Các biểu đồ và mô tả hiện có được giữ bên dưới để đối chiếu và lựa chọn khi dàn trang.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.3. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn: Xem lớp nhiệt độ trên bản đồ.**

**Điều kiện:** Bản đồ đã tải cấu hình và ranh giới; người dùng chọn lớp nhiệt độ theo tỉnh tại mốc có dữ liệu.

**Các đối tượng chính:** Xem lớp nhiệt độ trên bản đồ (web); WeatherMapController; WeatherQueryService; WeatherSnapshotService.

**Kịch bản:**

1. Người dùng chọn lớp nhiệt độ và thời điểm trên bản đồ.
2. Giao diện gọi `WeatherMapController.layer(...)`, controller chuyển tới `WeatherQueryService.layer(...)`.
3. WeatherQueryService lấy dữ liệu khu vực và dự báo qua WeatherSnapshotService.
4. Dữ liệu trả về giao diện để cập nhật màu bản đồ, chú giải và thông tin thời điểm.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Xem lớp nhiệt độ trên bản đồ (web)
    participant WeatherMapController as «control» WeatherMapController
    participant WeatherQueryService as «control» WeatherQueryService
    participant WeatherSnapshotService as «control» WeatherSnapshotService
    U->>UI: Chọn lớp nhiệt độ và thời điểm
    activate UI
    UI->>WeatherMapController: layer(...)
    activate WeatherMapController
    WeatherMapController->>WeatherQueryService: layer(...)
    activate WeatherQueryService
    WeatherQueryService->>WeatherSnapshotService: regions()
    activate WeatherSnapshotService
    WeatherSnapshotService-->>WeatherQueryService: Thông tin khu vực
    deactivate WeatherSnapshotService
    WeatherQueryService->>WeatherSnapshotService: forecast(shown)
    activate WeatherSnapshotService
    WeatherSnapshotService-->>WeatherQueryService: Dữ liệu dự báo
    deactivate WeatherSnapshotService
    WeatherQueryService-->>WeatherMapController: Dữ liệu lớp nhiệt độ
    deactivate WeatherQueryService
    WeatherMapController-->>UI: Dữ liệu lớp nhiệt độ
    deactivate WeatherMapController
    UI-->>U: Cập nhật bản đồ, chú giải và thời điểm
    deactivate UI
```

**Hình 2.34: Biểu đồ tuần tự xem lớp nhiệt độ trên bản đồ trên web**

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
boundary "Xem lớp nhiệt độ trên bản đồ (web)" as UI
control "WeatherMapController" as WeatherMapController
control "WeatherQueryService" as WeatherQueryService
control "WeatherSnapshotService" as WeatherSnapshotService
U -> UI : Chọn lớp nhiệt độ và thời điểm
activate UI
UI -> WeatherMapController : layer(...)
activate WeatherMapController
WeatherMapController -> WeatherQueryService : layer(...)
activate WeatherQueryService
WeatherQueryService -> WeatherSnapshotService : regions()
activate WeatherSnapshotService
WeatherSnapshotService --> WeatherQueryService : Thông tin khu vực
deactivate WeatherSnapshotService
WeatherQueryService -> WeatherSnapshotService : forecast(shown)
activate WeatherSnapshotService
WeatherSnapshotService --> WeatherQueryService : Dữ liệu dự báo
deactivate WeatherSnapshotService
WeatherQueryService --> WeatherMapController : Dữ liệu lớp nhiệt độ
deactivate WeatherQueryService
WeatherMapController --> UI : Dữ liệu lớp nhiệt độ
deactivate WeatherMapController
UI --> U : Cập nhật bản đồ, chú giải và thời điểm
deactivate UI
@enduml
```

**Kết quả:** Bản đồ hiển thị lớp nhiệt độ đúng thời điểm đã chọn.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn: Xem lớp nhiệt độ trên bản đồ.**

**Điều kiện:** Bản đồ đã tải cấu hình và ranh giới; người dùng chọn lớp nhiệt độ theo tỉnh tại mốc có dữ liệu. Người dùng đã đăng nhập.

**Các đối tượng chính:** Xem lớp nhiệt độ trên bản đồ (app); WeatherMapRepositories; WeatherMapService; WeatherMapController; WeatherQueryService.

**Kịch bản:**

1. Người dùng chọn lớp nhiệt độ và thời điểm trên bản đồ.
2. Giao diện gọi `WeatherMapRepositories.selectLayer(key)`; yêu cầu được gửi qua WeatherMapService tới `WeatherMapController.layer(...)`.
3. WeatherQueryService lấy dữ liệu khu vực và dự báo qua WeatherSnapshotService.
4. Dữ liệu trả về giao diện để cập nhật màu bản đồ, chú giải và thông tin thời điểm.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Xem lớp nhiệt độ trên bản đồ (app)
    participant WeatherMapRepositories as «control» WeatherMapRepositories
    participant WeatherMapService as «control» WeatherMapService
    participant WeatherMapController as «control» WeatherMapController
    participant WeatherQueryService as «control» WeatherQueryService
    U->>UI: Chọn lớp nhiệt độ và thời điểm
    activate UI
    UI->>WeatherMapRepositories: selectLayer(key)
    activate WeatherMapRepositories
    WeatherMapRepositories->>WeatherMapService: getLayerWeather(...)
    activate WeatherMapService
    WeatherMapService->>WeatherMapController: layer(...)
    activate WeatherMapController
    WeatherMapController->>WeatherQueryService: layer(...)
    activate WeatherQueryService
    Note over WeatherQueryService: Lấy dữ liệu khu vực và dự báo tương ứng.
    WeatherQueryService-->>WeatherMapController: Dữ liệu lớp nhiệt độ
    deactivate WeatherQueryService
    WeatherMapController-->>WeatherMapService: Dữ liệu lớp nhiệt độ
    deactivate WeatherMapController
    WeatherMapService-->>WeatherMapRepositories: Dữ liệu lớp nhiệt độ
    deactivate WeatherMapService
    WeatherMapRepositories-->>UI: Hoàn tất
    deactivate WeatherMapRepositories
    UI-->>U: Cập nhật bản đồ, chú giải và thời điểm
    deactivate UI
```

**Hình 2.35: Biểu đồ tuần tự xem lớp nhiệt độ trên bản đồ trên ứng dụng di động**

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
boundary "Xem lớp nhiệt độ trên bản đồ (app)" as UI
control "WeatherMapRepositories" as WeatherMapRepositories
control "WeatherMapService" as WeatherMapService
control "WeatherMapController" as WeatherMapController
control "WeatherQueryService" as WeatherQueryService
U -> UI : Chọn lớp nhiệt độ và thời điểm
activate UI
UI -> WeatherMapRepositories : selectLayer(key)
activate WeatherMapRepositories
WeatherMapRepositories -> WeatherMapService : getLayerWeather(...)
activate WeatherMapService
WeatherMapService -> WeatherMapController : layer(...)
activate WeatherMapController
WeatherMapController -> WeatherQueryService : layer(...)
activate WeatherQueryService
note over WeatherQueryService : Lấy dữ liệu khu vực và dự báo tương ứng.
WeatherQueryService --> WeatherMapController : Dữ liệu lớp nhiệt độ
deactivate WeatherQueryService
WeatherMapController --> WeatherMapService : Dữ liệu lớp nhiệt độ
deactivate WeatherMapController
WeatherMapService --> WeatherMapRepositories : Dữ liệu lớp nhiệt độ
deactivate WeatherMapService
WeatherMapRepositories --> UI : Hoàn tất
deactivate WeatherMapRepositories
UI --> U : Cập nhật bản đồ, chú giải và thời điểm
deactivate UI
@enduml
```

**Kết quả:** Bản đồ hiển thị lớp nhiệt độ đúng thời điểm đã chọn.

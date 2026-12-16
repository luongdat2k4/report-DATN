### 4.4. Module xem dự báo thời tiết theo vị trí

> **Phần trình bày rút gọn đề xuất:** Chọn một biểu đồ tuần tự đại diện trên web. Giao diện gửi vị trí và yêu cầu dự báo theo giờ; dịch vụ truy xuất dữ liệu rồi trả kết quả để hiển thị; hình đại diện mô tả luồng web.
>
> **Phần đầy đủ:** Các biểu đồ và mô tả hiện có được giữ bên dưới để đối chiếu và lựa chọn khi dàn trang.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.4. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn: Xem dự báo theo giờ.**

**Điều kiện:** Người dùng đã chọn địa điểm hợp lệ và chế độ dự báo theo giờ; dữ liệu dự báo có sẵn.

**Các đối tượng chính:** Xem dự báo theo giờ (web); ForecastController; HourlyForecastService; ForecastSnapshotService.

**Kịch bản:**

1. Người dùng chọn địa điểm và xem dự báo theo giờ.
2. Giao diện gọi `ForecastController.hourly(...)`; controller gọi `HourlyForecastService.hourly(...)`.
3. HourlyForecastService lấy chuỗi dự báo qua `ForecastSnapshotService.hourly(locationId)`.
4. Kết quả trả về giao diện để hiển thị chỉ số, dự báo và biểu đồ.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Xem dự báo theo giờ (web)
    participant ForecastController as «control» ForecastController
    participant HourlyForecastService as «control» HourlyForecastService
    participant ForecastSnapshotService as «control» ForecastSnapshotService
    U->>UI: Chọn địa điểm và xem dự báo theo giờ
    activate UI
    UI->>ForecastController: hourly(...)
    activate ForecastController
    ForecastController->>HourlyForecastService: hourly(...)
    activate HourlyForecastService
    HourlyForecastService->>ForecastSnapshotService: hourly(locationId)
    activate ForecastSnapshotService
    ForecastSnapshotService-->>HourlyForecastService: Chuỗi dự báo
    deactivate ForecastSnapshotService
    HourlyForecastService-->>ForecastController: Dự báo theo giờ
    deactivate HourlyForecastService
    ForecastController-->>UI: Dự báo theo giờ
    deactivate ForecastController
    UI-->>U: Hiển thị dự báo và biểu đồ
    deactivate UI
```

**Hình 2.36: Biểu đồ tuần tự xem dự báo theo giờ trên web**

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
boundary "Xem dự báo theo giờ (web)" as UI
control "ForecastController" as ForecastController
control "HourlyForecastService" as HourlyForecastService
control "ForecastSnapshotService" as ForecastSnapshotService
U -> UI : Chọn địa điểm và xem dự báo theo giờ
activate UI
UI -> ForecastController : hourly(...)
activate ForecastController
ForecastController -> HourlyForecastService : hourly(...)
activate HourlyForecastService
HourlyForecastService -> ForecastSnapshotService : hourly(locationId)
activate ForecastSnapshotService
ForecastSnapshotService --> HourlyForecastService : Chuỗi dự báo
deactivate ForecastSnapshotService
HourlyForecastService --> ForecastController : Dự báo theo giờ
deactivate HourlyForecastService
ForecastController --> UI : Dự báo theo giờ
deactivate ForecastController
UI --> U : Hiển thị dự báo và biểu đồ
deactivate UI
@enduml
```

**Kết quả:** Dự báo được hiển thị đúng địa điểm đã xác định.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn: Xem dự báo tại vị trí thiết bị.**

**Điều kiện:** Người dùng đã đăng nhập; thiết bị cấp quyền định vị, lấy được tọa độ và có đủ dữ liệu dự báo.

**Các đối tượng chính:** Xem dự báo tại vị trí thiết bị (app); WeatherRepositories; LocationHelper; WeatherService.

**Kịch bản:**

1. Người dùng mở Dự báo; giao diện gọi `WeatherRepositories.loadForecast()`.
2. WeatherRepositories lấy tọa độ qua LocationHelper rồi gọi `WeatherService.resolveLocation(lat, lon)`.
3. WeatherRepositories gọi `WeatherService.getHourly(locationId)` và getDaily(locationId) để lấy dự báo.
4. Kết quả trả về giao diện để hiển thị chỉ số, dự báo và biểu đồ.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Xem dự báo tại vị trí thiết bị (app)
    participant WeatherRepositories as «control» WeatherRepositories
    participant LocationHelper as «boundary» LocationHelper
    participant WeatherService as «control» WeatherService
    U->>UI: Mở Dự báo
    activate UI
    UI->>WeatherRepositories: loadForecast()
    activate WeatherRepositories
    WeatherRepositories->>LocationHelper: getCurrentPosition()
    activate LocationHelper
    LocationHelper-->>WeatherRepositories: Tọa độ thiết bị
    deactivate LocationHelper
    WeatherRepositories->>WeatherService: resolveLocation(lat, lon)
    activate WeatherService
    WeatherService-->>WeatherRepositories: locationId
    deactivate WeatherService
    WeatherRepositories->>WeatherService: getHourly(locationId)
    activate WeatherService
    WeatherService-->>WeatherRepositories: Dự báo theo giờ
    deactivate WeatherService
    WeatherRepositories->>WeatherService: getDaily(locationId)
    activate WeatherService
    WeatherService-->>WeatherRepositories: Dự báo theo ngày
    deactivate WeatherService
    WeatherRepositories-->>UI: Hoàn tất
    deactivate WeatherRepositories
    UI-->>U: Hiển thị dự báo và biểu đồ
    deactivate UI
```

**Hình 2.37: Biểu đồ tuần tự xem dự báo tại vị trí thiết bị trên ứng dụng di động**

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
boundary "Xem dự báo tại vị trí thiết bị (app)" as UI
control "WeatherRepositories" as WeatherRepositories
boundary "LocationHelper" as LocationHelper
control "WeatherService" as WeatherService
U -> UI : Mở Dự báo
activate UI
UI -> WeatherRepositories : loadForecast()
activate WeatherRepositories
WeatherRepositories -> LocationHelper : getCurrentPosition()
activate LocationHelper
LocationHelper --> WeatherRepositories : Tọa độ thiết bị
deactivate LocationHelper
WeatherRepositories -> WeatherService : resolveLocation(lat, lon)
activate WeatherService
WeatherService --> WeatherRepositories : locationId
deactivate WeatherService
WeatherRepositories -> WeatherService : getHourly(locationId)
activate WeatherService
WeatherService --> WeatherRepositories : Dự báo theo giờ
deactivate WeatherService
WeatherRepositories -> WeatherService : getDaily(locationId)
activate WeatherService
WeatherService --> WeatherRepositories : Dự báo theo ngày
deactivate WeatherService
WeatherRepositories --> UI : Hoàn tất
deactivate WeatherRepositories
UI --> U : Hiển thị dự báo và biểu đồ
deactivate UI
@enduml
```

**Kết quả:** Dự báo được hiển thị đúng địa điểm đã xác định.

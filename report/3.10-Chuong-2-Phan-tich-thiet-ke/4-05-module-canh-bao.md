### 4.5. Module xem cảnh báo thời tiết và quản lý địa điểm yêu thích

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.5 và biểu đồ hoạt động tại mục 3.5.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.5.

**Phạm vi biểu đồ:** Người dùng chọn một tỉnh và xem các cảnh báo thời tiết hiện có của tỉnh đó.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `GeoCache` | **Lifeline «cache»** | Bộ nhớ đệm service1 | Đối tượng GeoCache; tiếp nhận `getJson(...)`. |
| `AdvisoryController` | **Control** | API backend — service1 | Đối tượng AdvisoryController; tiếp nhận `region(regionCode, commute, user)`. |
| `AdvisoryService` | **Control** | Xử lý backend — service1 | Đối tượng AdvisoryService; tiếp nhận `region(regionCode, commute, userId)`. |
| `MarineService` | **Control** | Xử lý backend — service1 | Đối tượng MarineService; tiếp nhận `coastalHours(from, to)`. |
| `StormService` | **Control** | Xử lý backend — service1 | Đối tượng StormService; tiếp nhận `activeStorms()`. |
| `FloodService` | **Control** | Xử lý backend — service1 | Đối tượng FloodService; tiếp nhận `outlook()`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Mục tiêu và điều kiện:** Người dùng chọn một tỉnh và xem các cảnh báo thời tiết hiện có của tỉnh đó. Chức năng xem cảnh báo là công khai; tỉnh hợp lệ, chuỗi dự báo theo giờ đã có trong cache; kịch bản không sử dụng tùy chọn đi lại cá nhân. Các dịch vụ biển, bão và lũ cung cấp dữ liệu liên quan.

**Kịch bản trên web:**

1. Người dùng thao tác trên Cảnh báo trên web: Mở cảnh báo và chọn tỉnh.
2. Cảnh báo trên web gọi phương thức `region(regionCode, commute, user)` của AdvisoryController.
3. AdvisoryController gọi phương thức `region(regionCode, commute, userId)` của AdvisoryService.
4. AdvisoryService gọi phương thức `getJson(...)` của GeoCache.
5. GeoCache trả về cho AdvisoryService: Chuỗi dự báo theo giờ đã cache.
6. AdvisoryService gọi phương thức `coastalHours(from, to)` của MarineService.
7. MarineService trả về cho AdvisoryService: Dữ liệu biển liên quan.
8. AdvisoryService gọi phương thức `activeStorms()` của StormService.
9. StormService trả về cho AdvisoryService: Các cơn bão đang hoạt động.
10. AdvisoryService gọi phương thức `outlook()` của FloodService.
11. FloodService trả về cho AdvisoryService: Dữ liệu nguy cơ lũ.
12. AdvisoryService trả về cho AdvisoryController: Danh sách cảnh báo và thời điểm.
13. AdvisoryController trả về cho Cảnh báo trên web: Danh sách cảnh báo và thời điểm.
14. Cảnh báo trên web hiển thị cho người dùng: Hiển thị cảnh báo và thời điểm cập nhật.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Cảnh báo trên web
    participant GeoCache as «cache» GeoCache
    participant AdvisoryController as «control» AdvisoryController
    participant AdvisoryService as «control» AdvisoryService
    participant MarineService as «control» MarineService
    participant StormService as «control» StormService
    participant FloodService as «control» FloodService
    U->>UI: Mở cảnh báo và chọn tỉnh
    UI->>AdvisoryController: region(regionCode, commute, user)
    AdvisoryController->>AdvisoryService: region(regionCode, commute, userId)
    AdvisoryService->>GeoCache: getJson(...)
    GeoCache-->>AdvisoryService: Chuỗi dự báo theo giờ đã cache
    AdvisoryService->>MarineService: coastalHours(from, to)
    MarineService-->>AdvisoryService: Dữ liệu biển liên quan
    AdvisoryService->>StormService: activeStorms()
    StormService-->>AdvisoryService: Các cơn bão đang hoạt động
    AdvisoryService->>FloodService: outlook()
    FloodService-->>AdvisoryService: Dữ liệu nguy cơ lũ
    Note over AdvisoryService: Đánh giá cảnh báo từ chuỗi dự báo và các nguy cơ liên quan, ánh xạ kết quả.
    AdvisoryService-->>AdvisoryController: Danh sách cảnh báo và thời điểm
    AdvisoryController-->>UI: Danh sách cảnh báo và thời điểm
    UI-->>U: Hiển thị cảnh báo và thời điểm cập nhật
```

**Hình 24a: Biểu đồ tuần tự xem cảnh báo thời tiết trên web**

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
participant "«boundary»\nCảnh báo trên web" as UI
participant "«cache»\nGeoCache" as GeoCache
participant "«control»\nAdvisoryController" as AdvisoryController
participant "«control»\nAdvisoryService" as AdvisoryService
participant "«control»\nMarineService" as MarineService
participant "«control»\nStormService" as StormService
participant "«control»\nFloodService" as FloodService
U -> UI : Mở cảnh báo và chọn tỉnh
UI -> AdvisoryController : region(regionCode, commute, user)
AdvisoryController -> AdvisoryService : region(regionCode, commute, userId)
AdvisoryService -> GeoCache : getJson(...)
GeoCache --> AdvisoryService : Chuỗi dự báo theo giờ đã cache
AdvisoryService -> MarineService : coastalHours(from, to)
MarineService --> AdvisoryService : Dữ liệu biển liên quan
AdvisoryService -> StormService : activeStorms()
StormService --> AdvisoryService : Các cơn bão đang hoạt động
AdvisoryService -> FloodService : outlook()
FloodService --> AdvisoryService : Dữ liệu nguy cơ lũ
note over AdvisoryService : Đánh giá cảnh báo từ chuỗi dự báo và các nguy cơ liên quan, ánh xạ kết quả.
AdvisoryService --> AdvisoryController : Danh sách cảnh báo và thời điểm
AdvisoryController --> UI : Danh sách cảnh báo và thời điểm
UI --> U : Hiển thị cảnh báo và thời điểm cập nhật
@enduml
```

**Kết quả:** Giao diện hiển thị danh sách cảnh báo, mức độ và thời gian của tỉnh được chọn.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `WeatherMapRepositories` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng WeatherMapRepositories; tiếp nhận `loadAdvisories()`. |
| `WeatherMapService` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng WeatherMapService; tiếp nhận `getAdvisories()`. |
| `GeoCache` | **Lifeline «cache»** | Bộ nhớ đệm service1 | Đối tượng GeoCache; tiếp nhận `getJson(...)`. |
| `AdvisoryController` | **Control** | API backend — service1 | Đối tượng AdvisoryController; tiếp nhận `all()`. |
| `AdvisoryService` | **Control** | Xử lý backend — service1 | Đối tượng AdvisoryService; tiếp nhận `all()`. |

**Mục tiêu và điều kiện trên app:** Người dùng mở Cảnh báo từ Bản đồ và xem danh sách cảnh báo được nhóm theo tỉnh trên app. App truy cập được dịch vụ cảnh báo; hệ thống đã có danh sách cảnh báo của các tỉnh.

**Kịch bản trên app:**

1. Người dùng thao tác trên Cảnh báo trên app: Mở Cảnh báo từ Bản đồ.
2. Cảnh báo trên app gọi phương thức `loadAdvisories()` của WeatherMapRepositories.
3. WeatherMapRepositories gọi phương thức `getAdvisories()` của WeatherMapService.
4. WeatherMapService gọi phương thức `all()` của AdvisoryController.
5. AdvisoryController gọi phương thức `all()` của AdvisoryService.
6. AdvisoryService gọi phương thức `getJson(...)` của GeoCache.
7. GeoCache trả về cho AdvisoryService: Snapshot cảnh báo toàn bộ tỉnh.
8. AdvisoryService trả về cho AdvisoryController: Danh sách cảnh báo và thời điểm.
9. AdvisoryController trả về cho WeatherMapService: Danh sách cảnh báo và thời điểm.
10. WeatherMapService trả về cho WeatherMapRepositories: Danh sách cảnh báo và thời điểm.
11. WeatherMapRepositories trả về cho Cảnh báo trên app: Các nhóm cảnh báo theo tỉnh.
12. Cảnh báo trên app hiển thị cho người dùng: Hiển thị cảnh báo và thời điểm cập nhật.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Cảnh báo trên app
    participant WeatherMapRepositories as «control» WeatherMapRepositories
    participant WeatherMapService as «control» WeatherMapService
    participant GeoCache as «cache» GeoCache
    participant AdvisoryController as «control» AdvisoryController
    participant AdvisoryService as «control» AdvisoryService
    U->>UI: Mở Cảnh báo từ Bản đồ
    UI->>WeatherMapRepositories: loadAdvisories()
    WeatherMapRepositories->>WeatherMapService: getAdvisories()
    WeatherMapService->>AdvisoryController: all()
    AdvisoryController->>AdvisoryService: all()
    AdvisoryService->>GeoCache: getJson(...)
    GeoCache-->>AdvisoryService: Snapshot cảnh báo toàn bộ tỉnh
    AdvisoryService-->>AdvisoryController: Danh sách cảnh báo và thời điểm
    AdvisoryController-->>WeatherMapService: Danh sách cảnh báo và thời điểm
    WeatherMapService-->>WeatherMapRepositories: Danh sách cảnh báo và thời điểm
    WeatherMapRepositories-->>UI: Các nhóm cảnh báo theo tỉnh
    UI-->>U: Hiển thị cảnh báo và thời điểm cập nhật
```

**Hình 24b: Biểu đồ tuần tự xem danh sách cảnh báo thời tiết trên ứng dụng di động**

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
participant "«boundary»\nCảnh báo trên app" as UI
participant "«control»\nWeatherMapRepositories" as WeatherMapRepositories
participant "«control»\nWeatherMapService" as WeatherMapService
participant "«cache»\nGeoCache" as GeoCache
participant "«control»\nAdvisoryController" as AdvisoryController
participant "«control»\nAdvisoryService" as AdvisoryService
U -> UI : Mở Cảnh báo từ Bản đồ
UI -> WeatherMapRepositories : loadAdvisories()
WeatherMapRepositories -> WeatherMapService : getAdvisories()
WeatherMapService -> AdvisoryController : all()
AdvisoryController -> AdvisoryService : all()
AdvisoryService -> GeoCache : getJson(...)
GeoCache --> AdvisoryService : Snapshot cảnh báo toàn bộ tỉnh
AdvisoryService --> AdvisoryController : Danh sách cảnh báo và thời điểm
AdvisoryController --> WeatherMapService : Danh sách cảnh báo và thời điểm
WeatherMapService --> WeatherMapRepositories : Danh sách cảnh báo và thời điểm
WeatherMapRepositories --> UI : Các nhóm cảnh báo theo tỉnh
UI --> U : Hiển thị cảnh báo và thời điểm cập nhật
@enduml
```

**Kết quả trên app:** App hiển thị các nhóm cảnh báo theo tỉnh và thời điểm cập nhật.

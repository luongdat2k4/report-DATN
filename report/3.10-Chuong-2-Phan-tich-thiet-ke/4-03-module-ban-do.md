### 4.3. Module xem bản đồ thời tiết thời gian thực

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.3 và biểu đồ hoạt động tại mục 3.3.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.3.

**Phạm vi biểu đồ:** Người dùng mở bản đồ, chọn lớp nhiệt độ theo tỉnh và một mốc thời gian hợp lệ để xem giá trị trên bản đồ.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `MapController` | **Control** | API backend — service1 | Đối tượng MapController; tiếp nhận `config()`. |
| `MapConfigService` | **Control** | Xử lý backend — service1 | Đối tượng MapConfigService; tiếp nhận `config()`. |
| `LayerConfigService` | **Control** | Xử lý backend — service1 | Đối tượng LayerConfigService; tiếp nhận `layers()`, `layer(key)`. |
| `WeatherLayerConfigRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service1 | Đối tượng WeatherLayerConfigRepository; tiếp nhận `findAll()`. |
| `BoundaryController` | **Control** | API backend — service1 | Đối tượng BoundaryController; tiếp nhận `provinces(...)`. |
| `BoundaryService` | **Control** | Xử lý backend — service1 | Đối tượng BoundaryService; tiếp nhận `provinces()`. |
| `GeoResourceRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service1 | Đối tượng GeoResourceRepository; tiếp nhận `provinces()`. |
| `WeatherMapController` | **Control** | API backend — service1 | Đối tượng WeatherMapController; tiếp nhận `times()`, `layer(...)`. |
| `WeatherQueryService` | **Control** | Xử lý backend — service1 | Đối tượng WeatherQueryService; tiếp nhận `times()`, `layer(...)`. |
| `WeatherGridForecastRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service1 | Đối tượng WeatherGridForecastRepository; tiếp nhận `findFirstByOrderByIssuedAtDesc()`, `findFirstByOrderByTimeDesc()`. |
| `GeoCache` | **Lifeline «cache»** | Bộ nhớ đệm service1 | Đối tượng GeoCache; tiếp nhận `getJson(...)`. |
| `WeatherSnapshotService` | **Control** | Xử lý backend — service1 | Đối tượng WeatherSnapshotService; tiếp nhận `regions()`, `forecast(shown)`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Mục tiêu và điều kiện:** Người dùng mở bản đồ, chọn lớp nhiệt độ theo tỉnh và một mốc thời gian hợp lệ để xem giá trị trên bản đồ. Chức năng công khai; cấu hình, ranh giới và dữ liệu lớp nhiệt độ của thời điểm được chọn đã sẵn sàng.

**Giả thiết dữ liệu của hình:** Snapshot thời tiết theo tỉnh và snapshot dự báo của giờ đã chọn đã có trong cache. Hình chọn nhánh đọc cache thành công.

**Kịch bản trên web:**

1. Người dùng thao tác trên Giao diện bản đồ thời tiết trên web: Mở Bản đồ.
2. Giao diện bản đồ thời tiết trên web gọi phương thức `config()` của MapController.
3. MapController gọi phương thức `config()` của MapConfigService.
4. MapConfigService gọi phương thức `layers()` của LayerConfigService.
5. LayerConfigService gọi phương thức `findAll()` của WeatherLayerConfigRepository.
6. WeatherLayerConfigRepository trả về cho LayerConfigService: Cấu hình lớp trong MongoDB.
7. LayerConfigService trả về cho MapConfigService: Các lớp bản đồ.
8. MapConfigService trả về cho MapController: Cấu hình lớp bản đồ.
9. MapController trả về cho Giao diện bản đồ thời tiết trên web: Cấu hình lớp bản đồ.
10. Giao diện bản đồ thời tiết trên web gọi phương thức `provinces(...)` của BoundaryController.
11. BoundaryController gọi phương thức `provinces()` của BoundaryService.
12. BoundaryService gọi phương thức `provinces()` của GeoResourceRepository.
13. GeoResourceRepository trả về cho BoundaryService: Dữ liệu ranh giới.
14. BoundaryService trả về cho BoundaryController: Ranh giới tỉnh.
15. BoundaryController trả về cho Giao diện bản đồ thời tiết trên web: Ranh giới tỉnh.
16. Giao diện bản đồ thời tiết trên web gọi phương thức `times()` của WeatherMapController.
17. WeatherMapController gọi phương thức `times()` của WeatherQueryService.
18. WeatherQueryService gọi phương thức `findFirstByOrderByIssuedAtDesc()` của WeatherGridForecastRepository.
19. WeatherGridForecastRepository trả về cho WeatherQueryService: Lượt phát hành mới nhất.
20. WeatherQueryService gọi phương thức `findFirstByOrderByTimeDesc()` của WeatherGridForecastRepository.
21. WeatherGridForecastRepository trả về cho WeatherQueryService: Mốc dữ liệu mới nhất.
22. WeatherQueryService trả về cho WeatherMapController: Các mốc giờ khả dụng.
23. WeatherMapController trả về cho Giao diện bản đồ thời tiết trên web: Các mốc giờ khả dụng.
24. Giao diện bản đồ thời tiết trên web hiển thị cho người dùng: Bản đồ và danh sách lớp.
25. Người dùng thao tác trên Giao diện bản đồ thời tiết trên web: Chọn lớp nhiệt độ theo tỉnh và thời điểm.
26. Giao diện bản đồ thời tiết trên web gọi phương thức `layer(...)` của WeatherMapController.
27. WeatherMapController gọi phương thức `layer(...)` của WeatherQueryService.
28. WeatherQueryService gọi phương thức `layer(key)` của LayerConfigService.
29. LayerConfigService trả về cho WeatherQueryService: Lớp đang được bật.
30. WeatherQueryService gọi phương thức `regions()` của WeatherSnapshotService.
31. WeatherSnapshotService gọi phương thức `getJson(...)` của GeoCache.
32. GeoCache trả về cho WeatherSnapshotService: Snapshot đã có trong cache.
33. WeatherSnapshotService trả về cho WeatherQueryService: Snapshot thời tiết theo tỉnh.
34. WeatherQueryService gọi phương thức `forecast(shown)` của WeatherSnapshotService.
35. WeatherSnapshotService gọi phương thức `getJson(...)` của GeoCache.
36. GeoCache trả về cho WeatherSnapshotService: Snapshot dự báo đã cache.
37. WeatherSnapshotService trả về cho WeatherQueryService: Snapshot dự báo tại giờ đã chọn.
38. WeatherQueryService trả về cho WeatherMapController: Giá trị lớp nhiệt độ và thời điểm.
39. WeatherMapController trả về cho Giao diện bản đồ thời tiết trên web: Giá trị lớp nhiệt độ và thời điểm.
40. Giao diện bản đồ thời tiết trên web hiển thị cho người dùng: Cập nhật màu bản đồ, chú giải và đơn vị.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện bản đồ thời tiết trên web
    participant MapController as «control» MapController
    participant MapConfigService as «control» MapConfigService
    participant LayerConfigService as «control» LayerConfigService
    participant WeatherLayerConfigRepository as «repository» WeatherLayerConfigRepository
    participant BoundaryController as «control» BoundaryController
    participant BoundaryService as «control» BoundaryService
    participant GeoResourceRepository as «repository» GeoResourceRepository
    participant WeatherMapController as «control» WeatherMapController
    participant WeatherQueryService as «control» WeatherQueryService
    participant WeatherGridForecastRepository as «repository» WeatherGridForecastRepository
    participant GeoCache as «cache» GeoCache
    participant WeatherSnapshotService as «control» WeatherSnapshotService
    U->>UI: Mở Bản đồ
    UI->>MapController: config()
    MapController->>MapConfigService: config()
    MapConfigService->>LayerConfigService: layers()
    opt Cache cấu hình chưa có hoặc đã hết hạn
    LayerConfigService->>WeatherLayerConfigRepository: findAll()
    WeatherLayerConfigRepository-->>LayerConfigService: Cấu hình lớp trong MongoDB
    end
    LayerConfigService-->>MapConfigService: Các lớp bản đồ
    MapConfigService-->>MapController: Cấu hình lớp bản đồ
    MapController-->>UI: Cấu hình lớp bản đồ
    UI->>BoundaryController: provinces(...)
    BoundaryController->>BoundaryService: provinces()
    BoundaryService->>GeoResourceRepository: provinces()
    GeoResourceRepository-->>BoundaryService: Dữ liệu ranh giới
    BoundaryService-->>BoundaryController: Ranh giới tỉnh
    BoundaryController-->>UI: Ranh giới tỉnh
    UI->>WeatherMapController: times()
    WeatherMapController->>WeatherQueryService: times()
    WeatherQueryService->>WeatherGridForecastRepository: findFirstByOrderByIssuedAtDesc()
    WeatherGridForecastRepository-->>WeatherQueryService: Lượt phát hành mới nhất
    WeatherQueryService->>WeatherGridForecastRepository: findFirstByOrderByTimeDesc()
    WeatherGridForecastRepository-->>WeatherQueryService: Mốc dữ liệu mới nhất
    WeatherQueryService-->>WeatherMapController: Các mốc giờ khả dụng
    WeatherMapController-->>UI: Các mốc giờ khả dụng
    UI-->>U: Bản đồ và danh sách lớp
    U->>UI: Chọn lớp nhiệt độ theo tỉnh và thời điểm
    UI->>WeatherMapController: layer(...)
    WeatherMapController->>WeatherQueryService: layer(...)
    WeatherQueryService->>LayerConfigService: layer(key)
    LayerConfigService-->>WeatherQueryService: Lớp đang được bật
    WeatherQueryService->>WeatherSnapshotService: regions()
    WeatherSnapshotService->>GeoCache: getJson(...)
    GeoCache-->>WeatherSnapshotService: Snapshot đã có trong cache
    WeatherSnapshotService-->>WeatherQueryService: Snapshot thời tiết theo tỉnh
    WeatherQueryService->>WeatherSnapshotService: forecast(shown)
    WeatherSnapshotService->>GeoCache: getJson(...)
    GeoCache-->>WeatherSnapshotService: Snapshot dự báo đã cache
    WeatherSnapshotService-->>WeatherQueryService: Snapshot dự báo tại giờ đã chọn
    Note over WeatherQueryService,WeatherSnapshotService: Kịch bản có snapshot trong cache, nhánh cache miss và nạp lại từ MongoDB không được vẽ.
    WeatherQueryService-->>WeatherMapController: Giá trị lớp nhiệt độ và thời điểm
    WeatherMapController-->>UI: Giá trị lớp nhiệt độ và thời điểm
    UI-->>U: Cập nhật màu bản đồ, chú giải và đơn vị
```

**Hình 22a: Biểu đồ tuần tự xem bản đồ với lớp nhiệt độ trên web**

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
participant "«boundary»\nGiao diện bản đồ thời tiết trên web" as UI
participant "«control»\nMapController" as MapController
participant "«control»\nMapConfigService" as MapConfigService
participant "«control»\nLayerConfigService" as LayerConfigService
participant "«repository»\nWeatherLayerConfigRepository" as WeatherLayerConfigRepository
participant "«control»\nBoundaryController" as BoundaryController
participant "«control»\nBoundaryService" as BoundaryService
participant "«repository»\nGeoResourceRepository" as GeoResourceRepository
participant "«control»\nWeatherMapController" as WeatherMapController
participant "«control»\nWeatherQueryService" as WeatherQueryService
participant "«repository»\nWeatherGridForecastRepository" as WeatherGridForecastRepository
participant "«cache»\nGeoCache" as GeoCache
participant "«control»\nWeatherSnapshotService" as WeatherSnapshotService
U -> UI : Mở Bản đồ
UI -> MapController : config()
MapController -> MapConfigService : config()
MapConfigService -> LayerConfigService : layers()
opt Cache cấu hình chưa có hoặc đã hết hạn
LayerConfigService -> WeatherLayerConfigRepository : findAll()
WeatherLayerConfigRepository --> LayerConfigService : Cấu hình lớp trong MongoDB
end
LayerConfigService --> MapConfigService : Các lớp bản đồ
MapConfigService --> MapController : Cấu hình lớp bản đồ
MapController --> UI : Cấu hình lớp bản đồ
UI -> BoundaryController : provinces(...)
BoundaryController -> BoundaryService : provinces()
BoundaryService -> GeoResourceRepository : provinces()
GeoResourceRepository --> BoundaryService : Dữ liệu ranh giới
BoundaryService --> BoundaryController : Ranh giới tỉnh
BoundaryController --> UI : Ranh giới tỉnh
UI -> WeatherMapController : times()
WeatherMapController -> WeatherQueryService : times()
WeatherQueryService -> WeatherGridForecastRepository : findFirstByOrderByIssuedAtDesc()
WeatherGridForecastRepository --> WeatherQueryService : Lượt phát hành mới nhất
WeatherQueryService -> WeatherGridForecastRepository : findFirstByOrderByTimeDesc()
WeatherGridForecastRepository --> WeatherQueryService : Mốc dữ liệu mới nhất
WeatherQueryService --> WeatherMapController : Các mốc giờ khả dụng
WeatherMapController --> UI : Các mốc giờ khả dụng
UI --> U : Bản đồ và danh sách lớp
U -> UI : Chọn lớp nhiệt độ theo tỉnh và thời điểm
UI -> WeatherMapController : layer(...)
WeatherMapController -> WeatherQueryService : layer(...)
WeatherQueryService -> LayerConfigService : layer(key)
LayerConfigService --> WeatherQueryService : Lớp đang được bật
WeatherQueryService -> WeatherSnapshotService : regions()
WeatherSnapshotService -> GeoCache : getJson(...)
GeoCache --> WeatherSnapshotService : Snapshot đã có trong cache
WeatherSnapshotService --> WeatherQueryService : Snapshot thời tiết theo tỉnh
WeatherQueryService -> WeatherSnapshotService : forecast(shown)
WeatherSnapshotService -> GeoCache : getJson(...)
GeoCache --> WeatherSnapshotService : Snapshot dự báo đã cache
WeatherSnapshotService --> WeatherQueryService : Snapshot dự báo tại giờ đã chọn
note over WeatherQueryService,WeatherSnapshotService : Kịch bản có snapshot trong cache, nhánh cache miss và nạp lại từ MongoDB không được vẽ.
WeatherQueryService --> WeatherMapController : Giá trị lớp nhiệt độ và thời điểm
WeatherMapController --> UI : Giá trị lớp nhiệt độ và thời điểm
UI --> U : Cập nhật màu bản đồ, chú giải và đơn vị
@enduml
```

**Kết quả:** Bản đồ hiển thị lớp nhiệt độ theo tỉnh với màu sắc, chú giải, đơn vị và thời điểm tương ứng.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `WeatherMapRepositories` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng WeatherMapRepositories; tiếp nhận `loadMap()`, `selectLayer(key)`. |
| `WeatherMapService` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng WeatherMapService; tiếp nhận `getConfig()`, `getProvinceBoundaries()`, `getAllWeather()`, `getWeatherTimes()`, `getLayerWeather(...)`. |
| `MapController` | **Control** | API backend — service1 | Đối tượng MapController; tiếp nhận `config()`. |
| `MapConfigService` | **Control** | Xử lý backend — service1 | Đối tượng MapConfigService; tiếp nhận `config()`. |
| `LayerConfigService` | **Control** | Xử lý backend — service1 | Đối tượng LayerConfigService; tiếp nhận `layers()`, `layer(key)`. |
| `WeatherLayerConfigRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service1 | Đối tượng WeatherLayerConfigRepository; tiếp nhận `findAll()`. |
| `BoundaryController` | **Control** | API backend — service1 | Đối tượng BoundaryController; tiếp nhận `provinces(...)`. |
| `BoundaryService` | **Control** | Xử lý backend — service1 | Đối tượng BoundaryService; tiếp nhận `provinces()`. |
| `GeoResourceRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service1 | Đối tượng GeoResourceRepository; tiếp nhận `provinces()`. |
| `GeoCache` | **Lifeline «cache»** | Bộ nhớ đệm service1 | Đối tượng GeoCache; tiếp nhận `getJson(...)`. |
| `WeatherMapController` | **Control** | API backend — service1 | Đối tượng WeatherMapController; tiếp nhận `all(level)`, `times()`, `layer(...)`. |
| `WeatherQueryService` | **Control** | Xử lý backend — service1 | Đối tượng WeatherQueryService; tiếp nhận `all(level)`, `times()`, `layer(...)`. |
| `WeatherSnapshotService` | **Control** | Xử lý backend — service1 | Đối tượng WeatherSnapshotService; tiếp nhận `regions()`, `forecast(shown)`. |
| `WeatherGridForecastRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service1 | Đối tượng WeatherGridForecastRepository; tiếp nhận `findFirstByOrderByIssuedAtDesc()`, `findFirstByOrderByTimeDesc()`. |

**Mục tiêu và điều kiện trên app:** Người dùng mở bản đồ trên app, tải lớp mặc định rồi chọn một lớp khác để xem màu sắc, chú giải và giá trị theo tỉnh. App nhận được cấu hình, ranh giới và dữ liệu thời tiết đầy đủ; lớp được chọn có dữ liệu hợp lệ và cần được tải để hiển thị.

**Giả thiết dữ liệu của hình:** Snapshot thời tiết theo tỉnh và snapshot dự báo của giờ đã chọn đã có trong cache. Hình chọn nhánh đọc cache thành công.

**Kịch bản trên app:**

1. Người dùng thao tác trên Bản đồ trên app: Mở Bản đồ.
2. Bản đồ trên app gọi phương thức `loadMap()` của WeatherMapRepositories.
3. WeatherMapRepositories gọi phương thức `getConfig()` của WeatherMapService.
4. WeatherMapService gọi phương thức `config()` của MapController.
5. MapController gọi phương thức `config()` của MapConfigService.
6. MapConfigService gọi phương thức `layers()` của LayerConfigService.
7. LayerConfigService gọi phương thức `findAll()` của WeatherLayerConfigRepository.
8. WeatherLayerConfigRepository trả về cho LayerConfigService: Cấu hình lớp trong MongoDB.
9. LayerConfigService trả về cho MapConfigService: Các lớp bản đồ.
10. MapConfigService trả về cho MapController: Cấu hình lớp bản đồ.
11. MapController trả về cho WeatherMapService: Cấu hình lớp bản đồ.
12. WeatherMapService trả về cho WeatherMapRepositories: Cấu hình lớp bản đồ.
13. WeatherMapRepositories gọi phương thức `getProvinceBoundaries()` của WeatherMapService.
14. WeatherMapService gọi phương thức `provinces(...)` của BoundaryController.
15. BoundaryController gọi phương thức `provinces()` của BoundaryService.
16. BoundaryService gọi phương thức `provinces()` của GeoResourceRepository.
17. GeoResourceRepository trả về cho BoundaryService: Dữ liệu ranh giới.
18. BoundaryService trả về cho BoundaryController: Ranh giới tỉnh.
19. BoundaryController trả về cho WeatherMapService: Ranh giới tỉnh.
20. WeatherMapService trả về cho WeatherMapRepositories: Ranh giới tỉnh.
21. WeatherMapRepositories gọi phương thức `getAllWeather()` của WeatherMapService.
22. WeatherMapService gọi phương thức `all(level)` của WeatherMapController.
23. WeatherMapController gọi phương thức `all(level)` của WeatherQueryService.
24. WeatherQueryService gọi phương thức `regions()` của WeatherSnapshotService.
25. WeatherSnapshotService gọi phương thức `getJson(...)` của GeoCache.
26. GeoCache trả về cho WeatherSnapshotService: Snapshot đã có trong cache.
27. WeatherSnapshotService trả về cho WeatherQueryService: Snapshot thời tiết theo tỉnh.
28. WeatherQueryService trả về cho WeatherMapController: Các chỉ số thời tiết theo tỉnh.
29. WeatherMapController trả về cho WeatherMapService: Các chỉ số thời tiết theo tỉnh.
30. WeatherMapService trả về cho WeatherMapRepositories: Các chỉ số thời tiết theo tỉnh.
31. WeatherMapRepositories gọi phương thức `getWeatherTimes()` của WeatherMapService.
32. WeatherMapService gọi phương thức `times()` của WeatherMapController.
33. WeatherMapController gọi phương thức `times()` của WeatherQueryService.
34. WeatherQueryService gọi phương thức `findFirstByOrderByIssuedAtDesc()` của WeatherGridForecastRepository.
35. WeatherGridForecastRepository trả về cho WeatherQueryService: Lượt phát hành mới nhất.
36. WeatherQueryService gọi phương thức `findFirstByOrderByTimeDesc()` của WeatherGridForecastRepository.
37. WeatherGridForecastRepository trả về cho WeatherQueryService: Mốc dữ liệu mới nhất.
38. WeatherQueryService trả về cho WeatherMapController: Các mốc giờ khả dụng.
39. WeatherMapController trả về cho WeatherMapService: Các mốc giờ khả dụng.
40. WeatherMapService trả về cho WeatherMapRepositories: Các mốc giờ khả dụng.
41. WeatherMapRepositories gọi phương thức `getLayerWeather(...)` của WeatherMapService.
42. WeatherMapService gọi phương thức `layer(...)` của WeatherMapController.
43. WeatherMapController gọi phương thức `layer(...)` của WeatherQueryService.
44. WeatherQueryService gọi phương thức `layer(key)` của LayerConfigService.
45. LayerConfigService trả về cho WeatherQueryService: Lớp đang được bật.
46. WeatherQueryService gọi phương thức `regions()` của WeatherSnapshotService.
47. WeatherSnapshotService gọi phương thức `getJson(...)` của GeoCache.
48. GeoCache trả về cho WeatherSnapshotService: Snapshot đã có trong cache.
49. WeatherSnapshotService trả về cho WeatherQueryService: Snapshot thời tiết theo tỉnh.
50. WeatherQueryService gọi phương thức `forecast(shown)` của WeatherSnapshotService.
51. WeatherSnapshotService gọi phương thức `getJson(...)` của GeoCache.
52. GeoCache trả về cho WeatherSnapshotService: Snapshot dự báo đã cache.
53. WeatherSnapshotService trả về cho WeatherQueryService: Snapshot dự báo tại giờ đã chọn.
54. WeatherQueryService trả về cho WeatherMapController: Giá trị lớp được chọn và thời điểm.
55. WeatherMapController trả về cho WeatherMapService: Giá trị lớp được chọn và thời điểm.
56. WeatherMapService trả về cho WeatherMapRepositories: Giá trị lớp được chọn và thời điểm.
57. WeatherMapRepositories trả về cho Bản đồ trên app: Dữ liệu dựng bản đồ.
58. Bản đồ trên app hiển thị cho người dùng: Bản đồ và danh sách lớp.
59. Người dùng thao tác trên Bản đồ trên app: Chọn lớp khác lớp đang xem.
60. Bản đồ trên app gọi phương thức `selectLayer(key)` của WeatherMapRepositories.
61. WeatherMapRepositories gọi phương thức `getLayerWeather(...)` của WeatherMapService.
62. WeatherMapService gọi phương thức `layer(...)` của WeatherMapController.
63. WeatherMapController gọi phương thức `layer(...)` của WeatherQueryService.
64. WeatherQueryService gọi phương thức `layer(key)` của LayerConfigService.
65. LayerConfigService trả về cho WeatherQueryService: Lớp đang được bật.
66. WeatherQueryService gọi phương thức `regions()` của WeatherSnapshotService.
67. WeatherSnapshotService gọi phương thức `getJson(...)` của GeoCache.
68. GeoCache trả về cho WeatherSnapshotService: Snapshot đã có trong cache.
69. WeatherSnapshotService trả về cho WeatherQueryService: Snapshot thời tiết theo tỉnh.
70. WeatherQueryService gọi phương thức `forecast(shown)` của WeatherSnapshotService.
71. WeatherSnapshotService gọi phương thức `getJson(...)` của GeoCache.
72. GeoCache trả về cho WeatherSnapshotService: Snapshot dự báo đã cache.
73. WeatherSnapshotService trả về cho WeatherQueryService: Snapshot dự báo tại giờ đã chọn.
74. WeatherQueryService trả về cho WeatherMapController: Giá trị lớp được chọn và thời điểm.
75. WeatherMapController trả về cho WeatherMapService: Giá trị lớp được chọn và thời điểm.
76. WeatherMapService trả về cho WeatherMapRepositories: Giá trị lớp được chọn và thời điểm.
77. WeatherMapRepositories trả về cho Bản đồ trên app: Trạng thái lớp đã cập nhật.
78. Bản đồ trên app hiển thị cho người dùng: Cập nhật màu bản đồ, chú giải và đơn vị.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Bản đồ trên app
    participant WeatherMapRepositories as «control» WeatherMapRepositories
    participant WeatherMapService as «control» WeatherMapService
    participant MapController as «control» MapController
    participant MapConfigService as «control» MapConfigService
    participant LayerConfigService as «control» LayerConfigService
    participant WeatherLayerConfigRepository as «repository» WeatherLayerConfigRepository
    participant BoundaryController as «control» BoundaryController
    participant BoundaryService as «control» BoundaryService
    participant GeoResourceRepository as «repository» GeoResourceRepository
    participant GeoCache as «cache» GeoCache
    participant WeatherMapController as «control» WeatherMapController
    participant WeatherQueryService as «control» WeatherQueryService
    participant WeatherSnapshotService as «control» WeatherSnapshotService
    participant WeatherGridForecastRepository as «repository» WeatherGridForecastRepository
    U->>UI: Mở Bản đồ
    UI->>WeatherMapRepositories: loadMap()
    par Tải cấu hình
    WeatherMapRepositories->>WeatherMapService: getConfig()
    WeatherMapService->>MapController: config()
    MapController->>MapConfigService: config()
    MapConfigService->>LayerConfigService: layers()
    opt Cache cấu hình chưa có hoặc đã hết hạn
    LayerConfigService->>WeatherLayerConfigRepository: findAll()
    WeatherLayerConfigRepository-->>LayerConfigService: Cấu hình lớp trong MongoDB
    end
    LayerConfigService-->>MapConfigService: Các lớp bản đồ
    MapConfigService-->>MapController: Cấu hình lớp bản đồ
    MapController-->>WeatherMapService: Cấu hình lớp bản đồ
    WeatherMapService-->>WeatherMapRepositories: Cấu hình lớp bản đồ
    and Tải ranh giới
    WeatherMapRepositories->>WeatherMapService: getProvinceBoundaries()
    WeatherMapService->>BoundaryController: provinces(...)
    BoundaryController->>BoundaryService: provinces()
    BoundaryService->>GeoResourceRepository: provinces()
    GeoResourceRepository-->>BoundaryService: Dữ liệu ranh giới
    BoundaryService-->>BoundaryController: Ranh giới tỉnh
    BoundaryController-->>WeatherMapService: Ranh giới tỉnh
    WeatherMapService-->>WeatherMapRepositories: Ranh giới tỉnh
    and Tải thời tiết tổng hợp
    WeatherMapRepositories->>WeatherMapService: getAllWeather()
    WeatherMapService->>WeatherMapController: all(level)
    WeatherMapController->>WeatherQueryService: all(level)
    WeatherQueryService->>WeatherSnapshotService: regions()
    WeatherSnapshotService->>GeoCache: getJson(...)
    GeoCache-->>WeatherSnapshotService: Snapshot đã có trong cache
    WeatherSnapshotService-->>WeatherQueryService: Snapshot thời tiết theo tỉnh
    Note over WeatherQueryService,WeatherSnapshotService: Kịch bản có snapshot trong cache, nhánh cache miss và nạp lại từ MongoDB không được vẽ.
    WeatherQueryService-->>WeatherMapController: Các chỉ số thời tiết theo tỉnh
    WeatherMapController-->>WeatherMapService: Các chỉ số thời tiết theo tỉnh
    WeatherMapService-->>WeatherMapRepositories: Các chỉ số thời tiết theo tỉnh
    and Tải mốc giờ
    WeatherMapRepositories->>WeatherMapService: getWeatherTimes()
    WeatherMapService->>WeatherMapController: times()
    WeatherMapController->>WeatherQueryService: times()
    WeatherQueryService->>WeatherGridForecastRepository: findFirstByOrderByIssuedAtDesc()
    WeatherGridForecastRepository-->>WeatherQueryService: Lượt phát hành mới nhất
    WeatherQueryService->>WeatherGridForecastRepository: findFirstByOrderByTimeDesc()
    WeatherGridForecastRepository-->>WeatherQueryService: Mốc dữ liệu mới nhất
    WeatherQueryService-->>WeatherMapController: Các mốc giờ khả dụng
    WeatherMapController-->>WeatherMapService: Các mốc giờ khả dụng
    WeatherMapService-->>WeatherMapRepositories: Các mốc giờ khả dụng
    end
    WeatherMapRepositories->>WeatherMapService: getLayerWeather(...)
    WeatherMapService->>WeatherMapController: layer(...)
    WeatherMapController->>WeatherQueryService: layer(...)
    WeatherQueryService->>LayerConfigService: layer(key)
    LayerConfigService-->>WeatherQueryService: Lớp đang được bật
    WeatherQueryService->>WeatherSnapshotService: regions()
    WeatherSnapshotService->>GeoCache: getJson(...)
    GeoCache-->>WeatherSnapshotService: Snapshot đã có trong cache
    WeatherSnapshotService-->>WeatherQueryService: Snapshot thời tiết theo tỉnh
    WeatherQueryService->>WeatherSnapshotService: forecast(shown)
    WeatherSnapshotService->>GeoCache: getJson(...)
    GeoCache-->>WeatherSnapshotService: Snapshot dự báo đã cache
    WeatherSnapshotService-->>WeatherQueryService: Snapshot dự báo tại giờ đã chọn
    Note over WeatherQueryService,WeatherSnapshotService: Kịch bản có snapshot trong cache, nhánh cache miss và nạp lại từ MongoDB không được vẽ.
    WeatherQueryService-->>WeatherMapController: Giá trị lớp được chọn và thời điểm
    WeatherMapController-->>WeatherMapService: Giá trị lớp được chọn và thời điểm
    WeatherMapService-->>WeatherMapRepositories: Giá trị lớp được chọn và thời điểm
    WeatherMapRepositories-->>UI: Dữ liệu dựng bản đồ
    UI-->>U: Bản đồ và danh sách lớp
    U->>UI: Chọn lớp khác lớp đang xem
    UI->>WeatherMapRepositories: selectLayer(key)
    WeatherMapRepositories->>WeatherMapService: getLayerWeather(...)
    WeatherMapService->>WeatherMapController: layer(...)
    WeatherMapController->>WeatherQueryService: layer(...)
    WeatherQueryService->>LayerConfigService: layer(key)
    LayerConfigService-->>WeatherQueryService: Lớp đang được bật
    WeatherQueryService->>WeatherSnapshotService: regions()
    WeatherSnapshotService->>GeoCache: getJson(...)
    GeoCache-->>WeatherSnapshotService: Snapshot đã có trong cache
    WeatherSnapshotService-->>WeatherQueryService: Snapshot thời tiết theo tỉnh
    WeatherQueryService->>WeatherSnapshotService: forecast(shown)
    WeatherSnapshotService->>GeoCache: getJson(...)
    GeoCache-->>WeatherSnapshotService: Snapshot dự báo đã cache
    WeatherSnapshotService-->>WeatherQueryService: Snapshot dự báo tại giờ đã chọn
    Note over WeatherQueryService,WeatherSnapshotService: Kịch bản có snapshot trong cache, nhánh cache miss và nạp lại từ MongoDB không được vẽ.
    WeatherQueryService-->>WeatherMapController: Giá trị lớp được chọn và thời điểm
    WeatherMapController-->>WeatherMapService: Giá trị lớp được chọn và thời điểm
    WeatherMapService-->>WeatherMapRepositories: Giá trị lớp được chọn và thời điểm
    WeatherMapRepositories-->>UI: Trạng thái lớp đã cập nhật
    UI-->>U: Cập nhật màu bản đồ, chú giải và đơn vị
```

**Hình 22b: Biểu đồ tuần tự xem bản đồ với lớp nhiệt độ trên ứng dụng di động**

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
participant "«boundary»\nBản đồ trên app" as UI
participant "«control»\nWeatherMapRepositories" as WeatherMapRepositories
participant "«control»\nWeatherMapService" as WeatherMapService
participant "«control»\nMapController" as MapController
participant "«control»\nMapConfigService" as MapConfigService
participant "«control»\nLayerConfigService" as LayerConfigService
participant "«repository»\nWeatherLayerConfigRepository" as WeatherLayerConfigRepository
participant "«control»\nBoundaryController" as BoundaryController
participant "«control»\nBoundaryService" as BoundaryService
participant "«repository»\nGeoResourceRepository" as GeoResourceRepository
participant "«cache»\nGeoCache" as GeoCache
participant "«control»\nWeatherMapController" as WeatherMapController
participant "«control»\nWeatherQueryService" as WeatherQueryService
participant "«control»\nWeatherSnapshotService" as WeatherSnapshotService
participant "«repository»\nWeatherGridForecastRepository" as WeatherGridForecastRepository
U -> UI : Mở Bản đồ
UI -> WeatherMapRepositories : loadMap()
par Tải cấu hình
WeatherMapRepositories -> WeatherMapService : getConfig()
WeatherMapService -> MapController : config()
MapController -> MapConfigService : config()
MapConfigService -> LayerConfigService : layers()
opt Cache cấu hình chưa có hoặc đã hết hạn
LayerConfigService -> WeatherLayerConfigRepository : findAll()
WeatherLayerConfigRepository --> LayerConfigService : Cấu hình lớp trong MongoDB
end
LayerConfigService --> MapConfigService : Các lớp bản đồ
MapConfigService --> MapController : Cấu hình lớp bản đồ
MapController --> WeatherMapService : Cấu hình lớp bản đồ
WeatherMapService --> WeatherMapRepositories : Cấu hình lớp bản đồ
else Tải ranh giới
WeatherMapRepositories -> WeatherMapService : getProvinceBoundaries()
WeatherMapService -> BoundaryController : provinces(...)
BoundaryController -> BoundaryService : provinces()
BoundaryService -> GeoResourceRepository : provinces()
GeoResourceRepository --> BoundaryService : Dữ liệu ranh giới
BoundaryService --> BoundaryController : Ranh giới tỉnh
BoundaryController --> WeatherMapService : Ranh giới tỉnh
WeatherMapService --> WeatherMapRepositories : Ranh giới tỉnh
else Tải thời tiết tổng hợp
WeatherMapRepositories -> WeatherMapService : getAllWeather()
WeatherMapService -> WeatherMapController : all(level)
WeatherMapController -> WeatherQueryService : all(level)
WeatherQueryService -> WeatherSnapshotService : regions()
WeatherSnapshotService -> GeoCache : getJson(...)
GeoCache --> WeatherSnapshotService : Snapshot đã có trong cache
WeatherSnapshotService --> WeatherQueryService : Snapshot thời tiết theo tỉnh
note over WeatherQueryService,WeatherSnapshotService : Kịch bản có snapshot trong cache, nhánh cache miss và nạp lại từ MongoDB không được vẽ.
WeatherQueryService --> WeatherMapController : Các chỉ số thời tiết theo tỉnh
WeatherMapController --> WeatherMapService : Các chỉ số thời tiết theo tỉnh
WeatherMapService --> WeatherMapRepositories : Các chỉ số thời tiết theo tỉnh
else Tải mốc giờ
WeatherMapRepositories -> WeatherMapService : getWeatherTimes()
WeatherMapService -> WeatherMapController : times()
WeatherMapController -> WeatherQueryService : times()
WeatherQueryService -> WeatherGridForecastRepository : findFirstByOrderByIssuedAtDesc()
WeatherGridForecastRepository --> WeatherQueryService : Lượt phát hành mới nhất
WeatherQueryService -> WeatherGridForecastRepository : findFirstByOrderByTimeDesc()
WeatherGridForecastRepository --> WeatherQueryService : Mốc dữ liệu mới nhất
WeatherQueryService --> WeatherMapController : Các mốc giờ khả dụng
WeatherMapController --> WeatherMapService : Các mốc giờ khả dụng
WeatherMapService --> WeatherMapRepositories : Các mốc giờ khả dụng
end
WeatherMapRepositories -> WeatherMapService : getLayerWeather(...)
WeatherMapService -> WeatherMapController : layer(...)
WeatherMapController -> WeatherQueryService : layer(...)
WeatherQueryService -> LayerConfigService : layer(key)
LayerConfigService --> WeatherQueryService : Lớp đang được bật
WeatherQueryService -> WeatherSnapshotService : regions()
WeatherSnapshotService -> GeoCache : getJson(...)
GeoCache --> WeatherSnapshotService : Snapshot đã có trong cache
WeatherSnapshotService --> WeatherQueryService : Snapshot thời tiết theo tỉnh
WeatherQueryService -> WeatherSnapshotService : forecast(shown)
WeatherSnapshotService -> GeoCache : getJson(...)
GeoCache --> WeatherSnapshotService : Snapshot dự báo đã cache
WeatherSnapshotService --> WeatherQueryService : Snapshot dự báo tại giờ đã chọn
note over WeatherQueryService,WeatherSnapshotService : Kịch bản có snapshot trong cache, nhánh cache miss và nạp lại từ MongoDB không được vẽ.
WeatherQueryService --> WeatherMapController : Giá trị lớp được chọn và thời điểm
WeatherMapController --> WeatherMapService : Giá trị lớp được chọn và thời điểm
WeatherMapService --> WeatherMapRepositories : Giá trị lớp được chọn và thời điểm
WeatherMapRepositories --> UI : Dữ liệu dựng bản đồ
UI --> U : Bản đồ và danh sách lớp
U -> UI : Chọn lớp khác lớp đang xem
UI -> WeatherMapRepositories : selectLayer(key)
WeatherMapRepositories -> WeatherMapService : getLayerWeather(...)
WeatherMapService -> WeatherMapController : layer(...)
WeatherMapController -> WeatherQueryService : layer(...)
WeatherQueryService -> LayerConfigService : layer(key)
LayerConfigService --> WeatherQueryService : Lớp đang được bật
WeatherQueryService -> WeatherSnapshotService : regions()
WeatherSnapshotService -> GeoCache : getJson(...)
GeoCache --> WeatherSnapshotService : Snapshot đã có trong cache
WeatherSnapshotService --> WeatherQueryService : Snapshot thời tiết theo tỉnh
WeatherQueryService -> WeatherSnapshotService : forecast(shown)
WeatherSnapshotService -> GeoCache : getJson(...)
GeoCache --> WeatherSnapshotService : Snapshot dự báo đã cache
WeatherSnapshotService --> WeatherQueryService : Snapshot dự báo tại giờ đã chọn
note over WeatherQueryService,WeatherSnapshotService : Kịch bản có snapshot trong cache, nhánh cache miss và nạp lại từ MongoDB không được vẽ.
WeatherQueryService --> WeatherMapController : Giá trị lớp được chọn và thời điểm
WeatherMapController --> WeatherMapService : Giá trị lớp được chọn và thời điểm
WeatherMapService --> WeatherMapRepositories : Giá trị lớp được chọn và thời điểm
WeatherMapRepositories --> UI : Trạng thái lớp đã cập nhật
UI --> U : Cập nhật màu bản đồ, chú giải và đơn vị
@enduml
```

**Kết quả trên app:** App dựng được bản đồ và cập nhật lớp nhiệt độ theo lựa chọn của người dùng.

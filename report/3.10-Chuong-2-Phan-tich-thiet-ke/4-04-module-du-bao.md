### 4.4. Module xem dự báo thời tiết theo vị trí

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.4 và biểu đồ hoạt động tại mục 3.4.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.4.

**Phạm vi biểu đồ:** Người dùng chọn một địa điểm và xem dự báo theo giờ trên web.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `ForecastController` | **Control** | API backend — service2 | Đối tượng ForecastController; tiếp nhận `hourly(...)`. |
| `HourlyForecastService` | **Control** | Xử lý backend — service2 | Đối tượng HourlyForecastService; tiếp nhận `hourly(...)`. |
| `AdministrativeBoundaryRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service2 | Đối tượng AdministrativeBoundaryRepository; tiếp nhận `findDetailById(locationId)`. |
| `ForecastIngestionService` | **Control** | Xử lý backend — service2 | Đối tượng ForecastIngestionService; tiếp nhận `ensureFresh(locationId, lat, lon)`. |
| `GeoCache` | **Lifeline «cache»** | Bộ nhớ đệm service2 | Đối tượng GeoCache; tiếp nhận `getJson(...)`, `putJson(...)`. |
| `ForecastSnapshotService` | **Control** | Xử lý backend — service2 | Đối tượng ForecastSnapshotService; tiếp nhận `hourly(locationId)`. |
| `HourlyForecastRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service2 | Đối tượng HourlyForecastRepository; tiếp nhận `findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Mục tiêu và điều kiện:** Người dùng chọn một địa điểm và xem dự báo theo giờ trên web. Địa điểm và thời gian được chọn hợp lệ; hệ thống có đủ dữ liệu dự báo theo giờ cho địa điểm này.

**Giả thiết dữ liệu của hình:** Bản ghi dự báo trong MongoDB còn mới nên ensureFresh(...) không phải nạp lại nguồn ngoài. Snapshot dự báo đang thiếu nên được dựng từ repository rồi cache lại; chi tiết kiểm tra độ mới được lược bỏ. Trên app, tọa độ hợp lệ và kết quả định vị chưa có trong cache.

**Kịch bản trên web:**

1. Người dùng thao tác trên Giao diện dự báo và tra cứu thời tiết trên web: Chọn địa điểm và xem dự báo theo giờ.
2. Giao diện dự báo và tra cứu thời tiết trên web gọi phương thức `hourly(...)` của ForecastController.
3. ForecastController gọi phương thức `hourly(...)` của HourlyForecastService.
4. HourlyForecastService gọi phương thức `findDetailById(locationId)` của AdministrativeBoundaryRepository.
5. AdministrativeBoundaryRepository trả về cho HourlyForecastService: Thông tin địa điểm.
6. HourlyForecastService gọi phương thức `ensureFresh(locationId, lat, lon)` của ForecastIngestionService.
7. ForecastIngestionService trả về cho HourlyForecastService: Dữ liệu nguồn đã đủ mới.
8. HourlyForecastService gọi phương thức `hourly(locationId)` của ForecastSnapshotService.
9. ForecastSnapshotService gọi phương thức `getJson(...)` của GeoCache.
10. GeoCache trả về cho ForecastSnapshotService: Chưa có snapshot tương ứng.
11. ForecastSnapshotService gọi phương thức `findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)` của HourlyForecastRepository.
12. HourlyForecastRepository trả về cho ForecastSnapshotService: Các bản ghi dự báo phù hợp.
13. ForecastSnapshotService gọi phương thức `putJson(...)` của GeoCache.
14. GeoCache trả về cho ForecastSnapshotService: Đã cache snapshot.
15. ForecastSnapshotService trả về cho HourlyForecastService: Snapshot dự báo.
16. HourlyForecastService trả về cho ForecastController: Dự báo theo giờ.
17. ForecastController trả về cho Giao diện dự báo và tra cứu thời tiết trên web: Dự báo theo giờ.
18. Giao diện dự báo và tra cứu thời tiết trên web hiển thị cho người dùng: Biểu đồ và bảng dự báo theo giờ.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện dự báo và tra cứu thời tiết trên web
    participant ForecastController as «control» ForecastController
    participant HourlyForecastService as «control» HourlyForecastService
    participant AdministrativeBoundaryRepository as «repository» AdministrativeBoundaryRepository
    participant ForecastIngestionService as «control» ForecastIngestionService
    participant GeoCache as «cache» GeoCache
    participant ForecastSnapshotService as «control» ForecastSnapshotService
    participant HourlyForecastRepository as «repository» HourlyForecastRepository
    U->>UI: Chọn địa điểm và xem dự báo theo giờ
    UI->>ForecastController: hourly(...)
    ForecastController->>HourlyForecastService: hourly(...)
    HourlyForecastService->>AdministrativeBoundaryRepository: findDetailById(locationId)
    AdministrativeBoundaryRepository-->>HourlyForecastService: Thông tin địa điểm
    HourlyForecastService->>ForecastIngestionService: ensureFresh(locationId, lat, lon)
    ForecastIngestionService-->>HourlyForecastService: Dữ liệu nguồn đã đủ mới
    HourlyForecastService->>ForecastSnapshotService: hourly(locationId)
    ForecastSnapshotService->>GeoCache: getJson(...)
    GeoCache-->>ForecastSnapshotService: Chưa có snapshot tương ứng
    ForecastSnapshotService->>HourlyForecastRepository: findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)
    HourlyForecastRepository-->>ForecastSnapshotService: Các bản ghi dự báo phù hợp
    ForecastSnapshotService->>GeoCache: putJson(...)
    GeoCache-->>ForecastSnapshotService: Đã cache snapshot
    ForecastSnapshotService-->>HourlyForecastService: Snapshot dự báo
    Note over HourlyForecastService: Chọn dữ liệu phù hợp và ánh xạ sang DTO phản hồi.
    HourlyForecastService-->>ForecastController: Dự báo theo giờ
    ForecastController-->>UI: Dự báo theo giờ
    UI-->>U: Biểu đồ và bảng dự báo theo giờ
```

**Hình 23a: Biểu đồ tuần tự xem dự báo theo giờ trên web**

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
participant "«boundary»\nGiao diện dự báo và tra cứu thời tiết trên web" as UI
participant "«control»\nForecastController" as ForecastController
participant "«control»\nHourlyForecastService" as HourlyForecastService
participant "«repository»\nAdministrativeBoundaryRepository" as AdministrativeBoundaryRepository
participant "«control»\nForecastIngestionService" as ForecastIngestionService
participant "«cache»\nGeoCache" as GeoCache
participant "«control»\nForecastSnapshotService" as ForecastSnapshotService
participant "«repository»\nHourlyForecastRepository" as HourlyForecastRepository
U -> UI : Chọn địa điểm và xem dự báo theo giờ
UI -> ForecastController : hourly(...)
ForecastController -> HourlyForecastService : hourly(...)
HourlyForecastService -> AdministrativeBoundaryRepository : findDetailById(locationId)
AdministrativeBoundaryRepository --> HourlyForecastService : Thông tin địa điểm
HourlyForecastService -> ForecastIngestionService : ensureFresh(locationId, lat, lon)
ForecastIngestionService --> HourlyForecastService : Dữ liệu nguồn đã đủ mới
HourlyForecastService -> ForecastSnapshotService : hourly(locationId)
ForecastSnapshotService -> GeoCache : getJson(...)
GeoCache --> ForecastSnapshotService : Chưa có snapshot tương ứng
ForecastSnapshotService -> HourlyForecastRepository : findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)
HourlyForecastRepository --> ForecastSnapshotService : Các bản ghi dự báo phù hợp
ForecastSnapshotService -> GeoCache : putJson(...)
GeoCache --> ForecastSnapshotService : Đã cache snapshot
ForecastSnapshotService --> HourlyForecastService : Snapshot dự báo
note over HourlyForecastService : Chọn dữ liệu phù hợp và ánh xạ sang DTO phản hồi.
HourlyForecastService --> ForecastController : Dự báo theo giờ
ForecastController --> UI : Dự báo theo giờ
UI --> U : Biểu đồ và bảng dự báo theo giờ
@enduml
```

**Kết quả:** Giao diện hiển thị chuỗi dự báo theo giờ cùng các chỉ số và thông tin thời gian.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `WeatherRepositories` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng WeatherRepositories; tiếp nhận `loadForecast()`. |
| `WeatherService` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng WeatherService; tiếp nhận `resolveLocation(lat, lon)`, `getHourly(locationId)`, `getDaily(locationId)`. |
| `LocationHelper` | **Lifeline** | Thiết bị / nền tảng | Đối tượng LocationHelper; tiếp nhận `getCurrentPosition()`. |
| `LocationController` | **Control** | API backend — service2 | Đối tượng LocationController; tiếp nhận `resolve(lat, lon)`. |
| `LocationService` | **Control** | Xử lý backend — service2 | Đối tượng LocationService; tiếp nhận `resolve(lat, lon)`. |
| `GeoCache` | **Lifeline «cache»** | Bộ nhớ đệm service2 | Đối tượng GeoCache; tiếp nhận `getJson(...)`, `putJson(...)`. |
| `AdminLookup` | **Control** | Xử lý backend — service2 | Đối tượng AdminLookup; tiếp nhận `containing(point)`. |
| `AdministrativeBoundaryRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service2 | Đối tượng AdministrativeBoundaryRepository; tiếp nhận `findFirstIntersecting(level, point)`, `findDetailById(locationId)`. |
| `ForecastController` | **Control** | API backend — service2 | Đối tượng ForecastController; tiếp nhận `hourly(...)`, `daily(...)`. |
| `HourlyForecastService` | **Control** | Xử lý backend — service2 | Đối tượng HourlyForecastService; tiếp nhận `hourly(...)`. |
| `ForecastIngestionService` | **Control** | Xử lý backend — service2 | Đối tượng ForecastIngestionService; tiếp nhận `ensureFresh(locationId, lat, lon)`. |
| `ForecastSnapshotService` | **Control** | Xử lý backend — service2 | Đối tượng ForecastSnapshotService; tiếp nhận `hourly(locationId)`, `daily(locationId)`. |
| `HourlyForecastRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service2 | Đối tượng HourlyForecastRepository; tiếp nhận `findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)`. |
| `DailyForecastService` | **Control** | Xử lý backend — service2 | Đối tượng DailyForecastService; tiếp nhận `daily(...)`. |
| `DailyForecastRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service2 | Đối tượng DailyForecastRepository; tiếp nhận `findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastDateAscIssuedAtDesc(...)`. |

**Mục tiêu và điều kiện trên app:** App xác định địa điểm từ vị trí thiết bị và hiển thị dự báo theo giờ, theo ngày trên màn hình Dự báo. Thiết bị đã được cấp quyền định vị và lấy được tọa độ trong vùng hỗ trợ; dữ liệu dự báo giờ và ngày đều sẵn sàng.

**Giả thiết dữ liệu của hình:** Bản ghi dự báo trong MongoDB còn mới nên ensureFresh(...) không phải nạp lại nguồn ngoài. Snapshot dự báo đang thiếu nên được dựng từ repository rồi cache lại; chi tiết kiểm tra độ mới được lược bỏ. Trên app, tọa độ hợp lệ và kết quả định vị chưa có trong cache.

**Kịch bản trên app:**

1. Người dùng thao tác trên Dự báo trên app: Mở Dự báo.
2. Dự báo trên app gọi phương thức `loadForecast()` của WeatherRepositories.
3. WeatherRepositories gọi phương thức `getCurrentPosition()` của LocationHelper.
4. LocationHelper trả về cho WeatherRepositories: Tọa độ thiết bị.
5. WeatherRepositories gọi phương thức `resolveLocation(lat, lon)` của WeatherService.
6. WeatherService gọi phương thức `resolve(lat, lon)` của LocationController.
7. LocationController gọi phương thức `resolve(lat, lon)` của LocationService.
8. LocationService gọi phương thức `getJson(...)` của GeoCache.
9. GeoCache trả về cho LocationService: Chưa có kết quả phân giải trong cache.
10. LocationService gọi phương thức `containing(point)` của AdminLookup.
11. AdminLookup gọi phương thức `findFirstIntersecting(level, point)` của AdministrativeBoundaryRepository.
12. AdministrativeBoundaryRepository trả về cho AdminLookup: Đơn vị hành chính phù hợp.
13. AdminLookup trả về cho LocationService: Đơn vị hành chính chứa tọa độ.
14. LocationService gọi phương thức `putJson(...)` của GeoCache.
15. GeoCache trả về cho LocationService: Đã cache kết quả phân giải.
16. LocationService trả về cho LocationController: Địa điểm phù hợp.
17. LocationController trả về cho WeatherService: Địa điểm phù hợp.
18. WeatherService trả về cho WeatherRepositories: Địa điểm phù hợp.
19. WeatherRepositories gọi phương thức `getHourly(locationId)` của WeatherService.
20. WeatherService gọi phương thức `hourly(...)` của ForecastController.
21. ForecastController gọi phương thức `hourly(...)` của HourlyForecastService.
22. HourlyForecastService gọi phương thức `findDetailById(locationId)` của AdministrativeBoundaryRepository.
23. AdministrativeBoundaryRepository trả về cho HourlyForecastService: Thông tin địa điểm.
24. HourlyForecastService gọi phương thức `ensureFresh(locationId, lat, lon)` của ForecastIngestionService.
25. ForecastIngestionService trả về cho HourlyForecastService: Dữ liệu nguồn đã đủ mới.
26. HourlyForecastService gọi phương thức `hourly(locationId)` của ForecastSnapshotService.
27. ForecastSnapshotService gọi phương thức `getJson(...)` của GeoCache.
28. GeoCache trả về cho ForecastSnapshotService: Chưa có snapshot tương ứng.
29. ForecastSnapshotService gọi phương thức `findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)` của HourlyForecastRepository.
30. HourlyForecastRepository trả về cho ForecastSnapshotService: Các bản ghi dự báo phù hợp.
31. ForecastSnapshotService gọi phương thức `putJson(...)` của GeoCache.
32. GeoCache trả về cho ForecastSnapshotService: Đã cache snapshot.
33. ForecastSnapshotService trả về cho HourlyForecastService: Snapshot dự báo.
34. HourlyForecastService trả về cho ForecastController: Dự báo theo giờ.
35. ForecastController trả về cho WeatherService: Dự báo theo giờ.
36. WeatherService trả về cho WeatherRepositories: Dự báo theo giờ.
37. WeatherRepositories gọi phương thức `getDaily(locationId)` của WeatherService.
38. WeatherService gọi phương thức `daily(...)` của ForecastController.
39. ForecastController gọi phương thức `daily(...)` của DailyForecastService.
40. DailyForecastService gọi phương thức `findDetailById(locationId)` của AdministrativeBoundaryRepository.
41. AdministrativeBoundaryRepository trả về cho DailyForecastService: Thông tin địa điểm.
42. DailyForecastService gọi phương thức `ensureFresh(locationId, lat, lon)` của ForecastIngestionService.
43. ForecastIngestionService trả về cho DailyForecastService: Dữ liệu nguồn đã đủ mới.
44. DailyForecastService gọi phương thức `daily(locationId)` của ForecastSnapshotService.
45. ForecastSnapshotService gọi phương thức `getJson(...)` của GeoCache.
46. GeoCache trả về cho ForecastSnapshotService: Chưa có snapshot tương ứng.
47. ForecastSnapshotService gọi phương thức `findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastDateAscIssuedAtDesc(...)` của DailyForecastRepository.
48. DailyForecastRepository trả về cho ForecastSnapshotService: Các bản ghi dự báo phù hợp.
49. ForecastSnapshotService gọi phương thức `putJson(...)` của GeoCache.
50. GeoCache trả về cho ForecastSnapshotService: Đã cache snapshot.
51. ForecastSnapshotService trả về cho DailyForecastService: Snapshot dự báo.
52. DailyForecastService gọi phương thức `hourly(locationId)` của ForecastSnapshotService.
53. ForecastSnapshotService trả về cho DailyForecastService: Snapshot giờ để tính trạng thái ngày.
54. DailyForecastService trả về cho ForecastController: Dự báo theo ngày.
55. ForecastController trả về cho WeatherService: Dự báo theo ngày.
56. WeatherService trả về cho WeatherRepositories: Dự báo theo ngày.
57. WeatherRepositories trả về cho Dự báo trên app: Dự báo giờ và ngày.
58. Dự báo trên app hiển thị cho người dùng: Thời tiết, danh sách giờ/ngày và biểu đồ.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Dự báo trên app
    participant WeatherRepositories as «control» WeatherRepositories
    participant WeatherService as «control» WeatherService
    participant LocationHelper as LocationHelper
    participant LocationController as «control» LocationController
    participant LocationService as «control» LocationService
    participant GeoCache as «cache» GeoCache
    participant AdminLookup as «control» AdminLookup
    participant AdministrativeBoundaryRepository as «repository» AdministrativeBoundaryRepository
    participant ForecastController as «control» ForecastController
    participant HourlyForecastService as «control» HourlyForecastService
    participant ForecastIngestionService as «control» ForecastIngestionService
    participant ForecastSnapshotService as «control» ForecastSnapshotService
    participant HourlyForecastRepository as «repository» HourlyForecastRepository
    participant DailyForecastService as «control» DailyForecastService
    participant DailyForecastRepository as «repository» DailyForecastRepository
    U->>UI: Mở Dự báo
    UI->>WeatherRepositories: loadForecast()
    WeatherRepositories->>LocationHelper: getCurrentPosition()
    LocationHelper-->>WeatherRepositories: Tọa độ thiết bị
    WeatherRepositories->>WeatherService: resolveLocation(lat, lon)
    WeatherService->>LocationController: resolve(lat, lon)
    LocationController->>LocationService: resolve(lat, lon)
    LocationService->>GeoCache: getJson(...)
    GeoCache-->>LocationService: Chưa có kết quả phân giải trong cache
    LocationService->>AdminLookup: containing(point)
    AdminLookup->>AdministrativeBoundaryRepository: findFirstIntersecting(level, point)
    AdministrativeBoundaryRepository-->>AdminLookup: Đơn vị hành chính phù hợp
    AdminLookup-->>LocationService: Đơn vị hành chính chứa tọa độ
    LocationService->>GeoCache: putJson(...)
    GeoCache-->>LocationService: Đã cache kết quả phân giải
    LocationService-->>LocationController: Địa điểm phù hợp
    LocationController-->>WeatherService: Địa điểm phù hợp
    WeatherService-->>WeatherRepositories: Địa điểm phù hợp
    par Dự báo theo giờ
    WeatherRepositories->>WeatherService: getHourly(locationId)
    WeatherService->>ForecastController: hourly(...)
    ForecastController->>HourlyForecastService: hourly(...)
    HourlyForecastService->>AdministrativeBoundaryRepository: findDetailById(locationId)
    AdministrativeBoundaryRepository-->>HourlyForecastService: Thông tin địa điểm
    HourlyForecastService->>ForecastIngestionService: ensureFresh(locationId, lat, lon)
    ForecastIngestionService-->>HourlyForecastService: Dữ liệu nguồn đã đủ mới
    HourlyForecastService->>ForecastSnapshotService: hourly(locationId)
    ForecastSnapshotService->>GeoCache: getJson(...)
    GeoCache-->>ForecastSnapshotService: Chưa có snapshot tương ứng
    ForecastSnapshotService->>HourlyForecastRepository: findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)
    HourlyForecastRepository-->>ForecastSnapshotService: Các bản ghi dự báo phù hợp
    ForecastSnapshotService->>GeoCache: putJson(...)
    GeoCache-->>ForecastSnapshotService: Đã cache snapshot
    ForecastSnapshotService-->>HourlyForecastService: Snapshot dự báo
    Note over HourlyForecastService: Chọn dữ liệu phù hợp và ánh xạ sang DTO phản hồi.
    HourlyForecastService-->>ForecastController: Dự báo theo giờ
    ForecastController-->>WeatherService: Dự báo theo giờ
    WeatherService-->>WeatherRepositories: Dự báo theo giờ
    and Dự báo theo ngày
    WeatherRepositories->>WeatherService: getDaily(locationId)
    WeatherService->>ForecastController: daily(...)
    ForecastController->>DailyForecastService: daily(...)
    DailyForecastService->>AdministrativeBoundaryRepository: findDetailById(locationId)
    AdministrativeBoundaryRepository-->>DailyForecastService: Thông tin địa điểm
    DailyForecastService->>ForecastIngestionService: ensureFresh(locationId, lat, lon)
    ForecastIngestionService-->>DailyForecastService: Dữ liệu nguồn đã đủ mới
    DailyForecastService->>ForecastSnapshotService: daily(locationId)
    ForecastSnapshotService->>GeoCache: getJson(...)
    GeoCache-->>ForecastSnapshotService: Chưa có snapshot tương ứng
    ForecastSnapshotService->>DailyForecastRepository: findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastDateAscIssuedAtDesc(...)
    DailyForecastRepository-->>ForecastSnapshotService: Các bản ghi dự báo phù hợp
    ForecastSnapshotService->>GeoCache: putJson(...)
    GeoCache-->>ForecastSnapshotService: Đã cache snapshot
    ForecastSnapshotService-->>DailyForecastService: Snapshot dự báo
    DailyForecastService->>ForecastSnapshotService: hourly(locationId)
    ForecastSnapshotService-->>DailyForecastService: Snapshot giờ để tính trạng thái ngày
    Note over DailyForecastService: Chọn dữ liệu phù hợp và ánh xạ sang DTO phản hồi.
    DailyForecastService-->>ForecastController: Dự báo theo ngày
    ForecastController-->>WeatherService: Dự báo theo ngày
    WeatherService-->>WeatherRepositories: Dự báo theo ngày
    end
    Note over WeatherRepositories: Ghép dữ liệu ngày và giờ để cập nhật trạng thái màn hình.
    WeatherRepositories-->>UI: Dự báo giờ và ngày
    UI-->>U: Thời tiết, danh sách giờ/ngày và biểu đồ
```

**Hình 23b: Biểu đồ tuần tự tải dự báo theo vị trí thiết bị trên ứng dụng di động**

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
participant "«boundary»\nDự báo trên app" as UI
participant "«control»\nWeatherRepositories" as WeatherRepositories
participant "«control»\nWeatherService" as WeatherService
participant "LocationHelper" as LocationHelper
participant "«control»\nLocationController" as LocationController
participant "«control»\nLocationService" as LocationService
participant "«cache»\nGeoCache" as GeoCache
participant "«control»\nAdminLookup" as AdminLookup
participant "«repository»\nAdministrativeBoundaryRepository" as AdministrativeBoundaryRepository
participant "«control»\nForecastController" as ForecastController
participant "«control»\nHourlyForecastService" as HourlyForecastService
participant "«control»\nForecastIngestionService" as ForecastIngestionService
participant "«control»\nForecastSnapshotService" as ForecastSnapshotService
participant "«repository»\nHourlyForecastRepository" as HourlyForecastRepository
participant "«control»\nDailyForecastService" as DailyForecastService
participant "«repository»\nDailyForecastRepository" as DailyForecastRepository
U -> UI : Mở Dự báo
UI -> WeatherRepositories : loadForecast()
WeatherRepositories -> LocationHelper : getCurrentPosition()
LocationHelper --> WeatherRepositories : Tọa độ thiết bị
WeatherRepositories -> WeatherService : resolveLocation(lat, lon)
WeatherService -> LocationController : resolve(lat, lon)
LocationController -> LocationService : resolve(lat, lon)
LocationService -> GeoCache : getJson(...)
GeoCache --> LocationService : Chưa có kết quả phân giải trong cache
LocationService -> AdminLookup : containing(point)
AdminLookup -> AdministrativeBoundaryRepository : findFirstIntersecting(level, point)
AdministrativeBoundaryRepository --> AdminLookup : Đơn vị hành chính phù hợp
AdminLookup --> LocationService : Đơn vị hành chính chứa tọa độ
LocationService -> GeoCache : putJson(...)
GeoCache --> LocationService : Đã cache kết quả phân giải
LocationService --> LocationController : Địa điểm phù hợp
LocationController --> WeatherService : Địa điểm phù hợp
WeatherService --> WeatherRepositories : Địa điểm phù hợp
par Dự báo theo giờ
WeatherRepositories -> WeatherService : getHourly(locationId)
WeatherService -> ForecastController : hourly(...)
ForecastController -> HourlyForecastService : hourly(...)
HourlyForecastService -> AdministrativeBoundaryRepository : findDetailById(locationId)
AdministrativeBoundaryRepository --> HourlyForecastService : Thông tin địa điểm
HourlyForecastService -> ForecastIngestionService : ensureFresh(locationId, lat, lon)
ForecastIngestionService --> HourlyForecastService : Dữ liệu nguồn đã đủ mới
HourlyForecastService -> ForecastSnapshotService : hourly(locationId)
ForecastSnapshotService -> GeoCache : getJson(...)
GeoCache --> ForecastSnapshotService : Chưa có snapshot tương ứng
ForecastSnapshotService -> HourlyForecastRepository : findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)
HourlyForecastRepository --> ForecastSnapshotService : Các bản ghi dự báo phù hợp
ForecastSnapshotService -> GeoCache : putJson(...)
GeoCache --> ForecastSnapshotService : Đã cache snapshot
ForecastSnapshotService --> HourlyForecastService : Snapshot dự báo
note over HourlyForecastService : Chọn dữ liệu phù hợp và ánh xạ sang DTO phản hồi.
HourlyForecastService --> ForecastController : Dự báo theo giờ
ForecastController --> WeatherService : Dự báo theo giờ
WeatherService --> WeatherRepositories : Dự báo theo giờ
else Dự báo theo ngày
WeatherRepositories -> WeatherService : getDaily(locationId)
WeatherService -> ForecastController : daily(...)
ForecastController -> DailyForecastService : daily(...)
DailyForecastService -> AdministrativeBoundaryRepository : findDetailById(locationId)
AdministrativeBoundaryRepository --> DailyForecastService : Thông tin địa điểm
DailyForecastService -> ForecastIngestionService : ensureFresh(locationId, lat, lon)
ForecastIngestionService --> DailyForecastService : Dữ liệu nguồn đã đủ mới
DailyForecastService -> ForecastSnapshotService : daily(locationId)
ForecastSnapshotService -> GeoCache : getJson(...)
GeoCache --> ForecastSnapshotService : Chưa có snapshot tương ứng
ForecastSnapshotService -> DailyForecastRepository : findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastDateAscIssuedAtDesc(...)
DailyForecastRepository --> ForecastSnapshotService : Các bản ghi dự báo phù hợp
ForecastSnapshotService -> GeoCache : putJson(...)
GeoCache --> ForecastSnapshotService : Đã cache snapshot
ForecastSnapshotService --> DailyForecastService : Snapshot dự báo
DailyForecastService -> ForecastSnapshotService : hourly(locationId)
ForecastSnapshotService --> DailyForecastService : Snapshot giờ để tính trạng thái ngày
note over DailyForecastService : Chọn dữ liệu phù hợp và ánh xạ sang DTO phản hồi.
DailyForecastService --> ForecastController : Dự báo theo ngày
ForecastController --> WeatherService : Dự báo theo ngày
WeatherService --> WeatherRepositories : Dự báo theo ngày
end
note over WeatherRepositories : Ghép dữ liệu ngày và giờ để cập nhật trạng thái màn hình.
WeatherRepositories --> UI : Dự báo giờ và ngày
UI --> U : Thời tiết, danh sách giờ/ngày và biểu đồ
@enduml
```

**Kết quả trên app:** Màn hình Dự báo hiển thị thông tin thời tiết, danh sách giờ, danh sách ngày và biểu đồ của địa điểm đã xác định.

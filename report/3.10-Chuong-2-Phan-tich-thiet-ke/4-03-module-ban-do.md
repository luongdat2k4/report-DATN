### 4.3. Module xem bản đồ thời tiết thời gian thực

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.3 và biểu đồ hoạt động tại mục 3.3.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.3.

**Phạm vi biểu đồ:** Người dùng mở bản đồ, chọn lớp nhiệt độ theo tỉnh và một mốc thời gian hợp lệ để xem giá trị trên bản đồ.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện bản đồ thời tiết trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API của `service1` | `MapController / BoundaryController / WeatherMapController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `service1` | `MapConfigService / BoundaryService / WeatherQueryService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `service1` và MongoDB `weather_db` | `WeatherLayerConfigRepository`, `GeoResourceRepository`, `WeatherGridForecastRepository`, `GeoCache`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng mở bản đồ, chọn lớp nhiệt độ theo tỉnh và một mốc thời gian hợp lệ để xem giá trị trên bản đồ. Chức năng công khai; cấu hình, ranh giới và dữ liệu lớp nhiệt độ của thời điểm được chọn đã sẵn sàng.

**Kịch bản trên web:**

1. Người dùng mở Bản đồ trên giao diện.
2. Giao diện gọi các hàm "`MapController.config()`", "`BoundaryController.provinces(...)`", "`WeatherMapController.times()`" để lấy cấu hình lớp, ranh giới và mốc khả dụng.
3. Bộ điều khiển gọi các hàm "`MapConfigService.config()`", "`BoundaryService.provinces()`", "`WeatherQueryService.times()`" để đọc cấu hình và dữ liệu tham chiếu.
4. Dịch vụ xử lý gọi các hàm "`WeatherLayerConfigRepository.findAll()`", "`GeoResourceRepository.provinces()`", "`WeatherGridForecastRepository.findFirstByOrderByTimeDesc()`" để truy vấn cấu hình và ranh giới.
5. Kho dữ liệu trả dữ liệu tham chiếu cho dịch vụ xử lý.
6. Dịch vụ xử lý trả cấu hình bản đồ cho bộ điều khiển.
7. Bộ điều khiển trả thông tin dựng bản đồ cho giao diện.
8. Giao diện hiển thị bản đồ và danh sách lớp cho người dùng.
9. Người dùng chọn lớp nhiệt độ theo tỉnh và thời điểm trên giao diện.
10. Giao diện gọi hàm "`WeatherMapController.layer(...)`" để lấy giá trị lớp nhiệt độ theo tỉnh.
11. Bộ điều khiển gọi hàm "`WeatherQueryService.layer(...)`" để xử lý truy vấn lớp nhiệt độ theo tỉnh.
12. Dịch vụ xử lý gọi hàm "`GeoCache.getJson(...)`" để đọc ảnh chụp thời tiết đã có trong bộ nhớ đệm.
13. Kho dữ liệu trả dữ liệu và thời điểm cập nhật cho dịch vụ xử lý.
14. Dịch vụ xử lý trả giá trị lớp và thông tin thời điểm cho bộ điều khiển.
15. Bộ điều khiển trả dữ liệu hiển thị bản đồ cho giao diện.
16. Giao diện cập nhật màu, chú giải và đơn vị cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện bản đồ thời tiết trên web
    participant C as «control» MapController / BoundaryController / WeatherMapController
    participant S as «control» MapConfigService / BoundaryService / WeatherQueryService
    participant D as Repository / weather_db và bộ nhớ đệm
    U->>UI: Mở Bản đồ
    UI->>C: MapController.config()#59; BoundaryController.provinces(...)#59; WeatherMapController.times()
    C->>S: MapConfigService.config()#59; BoundaryService.provinces()#59; WeatherQueryService.times()
    S->>D: WeatherLayerConfigRepository.findAll()#59; GeoResourceRepository.provinces()#59; WeatherGridForecastRepository.findFirstByOrderByTimeDesc()
    D-->>S: Dữ liệu tham chiếu
    S-->>C: Cấu hình bản đồ
    C-->>UI: Thông tin dựng bản đồ
    UI-->>U: Bản đồ và danh sách lớp
    U->>UI: Chọn lớp nhiệt độ theo tỉnh và thời điểm
    UI->>C: WeatherMapController.layer(...)
    C->>S: WeatherQueryService.layer(...)
    S->>D: GeoCache.getJson(...)
    D-->>S: Dữ liệu và thời điểm cập nhật
    S-->>C: Giá trị lớp và thông tin thời điểm
    C-->>UI: Dữ liệu hiển thị bản đồ
    UI-->>U: Cập nhật màu, chú giải và đơn vị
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng" as U
participant "«boundary»\nGiao diện bản đồ thời tiết\ntrên web" as UI
participant "«control»\nMapController /\nBoundaryController /\nWeatherMapController" as C
participant "«control»\nMapConfigService /\nBoundaryService /\nWeatherQueryService" as S
participant "Repository / weather_db và\nbộ nhớ đệm" as D
U -> UI : Mở Bản đồ
UI -> C : MapController.config();\nBoundaryController.provinces(...);\nWeatherMapController.times()
C -> S : MapConfigService.config();\nBoundaryService.provinces();\nWeatherQueryService.times()
S -> D : WeatherLayerConfigRepository.findAll();\nGeoResourceRepository.provinces();\nWeatherGridForecastRepository.findFirstByOrderByTimeDesc()
activate D
D --> S : Dữ liệu tham chiếu
deactivate D
S --> C : Cấu hình bản đồ
C --> UI : Thông tin dựng bản đồ
UI --> U : Bản đồ và danh sách lớp
U -> UI : Chọn lớp nhiệt độ theo tỉnh và thời điểm
UI -> C : WeatherMapController.layer(...)
C -> S : WeatherQueryService.layer(...)
S -> D : GeoCache.getJson(...)
activate D
D --> S : Dữ liệu và thời điểm cập nhật
deactivate D
S --> C : Giá trị lớp và thông tin thời điểm
C --> UI : Dữ liệu hiển thị bản đồ
UI --> U : Cập nhật màu, chú giải và đơn vị
@enduml
```

**Kết quả:** Bản đồ hiển thị lớp nhiệt độ theo tỉnh với màu sắc, chú giải, đơn vị và thời điểm tương ứng.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Bản đồ trên app: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `WeatherMapRepositories / WeatherMapService`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | Tầng API của `service1` | `MapController / BoundaryController / WeatherMapController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `service1` | `MapConfigService / BoundaryService / WeatherQueryService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `service1` và MongoDB `weather_db` | `WeatherLayerConfigRepository`, `GeoResourceRepository`, `GeoCache`, `WeatherGridForecastRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Mục tiêu và điều kiện trên app:** Người dùng mở bản đồ trên app và chọn lớp nhiệt độ để xem màu sắc, chú giải và giá trị theo tỉnh. App nhận được cấu hình, ranh giới và dữ liệu thời tiết đầy đủ; lớp được chọn có dữ liệu hợp lệ và cần được tải để hiển thị.

**Kịch bản trên app:**

1. Người dùng chọn Bản đồ trên giao diện.
2. Giao diện gọi hàm "`WeatherMapRepositories.loadMap()`" để tải bản đồ.
3. Bộ xử lý trên app gọi các hàm "`MapController.config()`", "`BoundaryController.provinces(...)`" để lấy cấu hình và ranh giới tỉnh.
4. Bộ điều khiển gọi các hàm "`MapConfigService.config()`", "`BoundaryService.provinces()`" để đọc cấu hình và ranh giới.
5. Dịch vụ xử lý gọi các hàm "`WeatherLayerConfigRepository.findAll()`", "`GeoResourceRepository.provinces()`" để truy vấn dữ liệu tham chiếu.
6. Dịch vụ xử lý trả cấu hình và ranh giới cho bộ điều khiển.
7. Bộ điều khiển trả dữ liệu dựng bản đồ cho bộ xử lý trên app.
8. Bộ xử lý trên app gọi các hàm "`WeatherMapController.all(level)`", "`WeatherMapController.times()`" để lấy thời tiết tổng hợp và các mốc giờ.
9. Bộ điều khiển gọi các hàm "`WeatherQueryService.all(level)`", "`WeatherQueryService.times()`" để lấy dữ liệu hiển thị.
10. Dịch vụ xử lý gọi các hàm "`GeoCache.getJson(...)`", "`WeatherGridForecastRepository.findFirstByOrderByTimeDesc()`" để đọc dữ liệu thời tiết.
11. Dịch vụ xử lý trả dữ liệu và mốc giờ cho bộ điều khiển.
12. Bộ điều khiển trả kết quả cho bộ xử lý trên app.
13. Bộ xử lý trên app trả hiển thị bản đồ và lớp mặc định cho giao diện.
14. Người dùng chọn lớp nhiệt độ trên giao diện.
15. Giao diện gọi hàm "`WeatherMapRepositories.selectLayer(key)`" để cập nhật lớp nhiệt độ đang xem.
16. Bộ xử lý trên app gọi hàm "`WeatherMapController.layer(...)`" để lấy giá trị theo lớp, cấp hành chính và giờ.
17. Bộ điều khiển gọi hàm "`WeatherQueryService.layer(...)`" để truy vấn dữ liệu.
18. Dịch vụ xử lý gọi hàm "`GeoCache.getJson(...)`" để đọc ảnh chụp thời tiết của lớp đang xem.
19. Dịch vụ xử lý trả giá trị lớp nhiệt độ theo tỉnh cho bộ điều khiển.
20. Bộ điều khiển trả kết quả cho bộ xử lý trên app.
21. Bộ xử lý trên app trả màu bản đồ, chú giải và thời điểm cho giao diện.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Bản đồ trên app
    participant M as «control» WeatherMapRepositories / WeatherMapService
    participant C as «control» MapController / BoundaryController / WeatherMapController
    participant S as «control» MapConfigService / BoundaryService / WeatherQueryService
    participant D as Repository / weather_db và bộ nhớ đệm
    U->>UI: Chọn Bản đồ
    UI->>M: WeatherMapRepositories.loadMap()
    M->>C: MapController.config()#59; BoundaryController.provinces(...)
    C->>S: MapConfigService.config()#59; BoundaryService.provinces()
    S->>D: WeatherLayerConfigRepository.findAll()#59; GeoResourceRepository.provinces()
    S-->>C: Cấu hình và ranh giới
    C-->>M: Dữ liệu dựng bản đồ
    M->>C: WeatherMapController.all(level)#59; WeatherMapController.times()
    C->>S: WeatherQueryService.all(level)#59; WeatherQueryService.times()
    S->>D: GeoCache.getJson(...)#59; WeatherGridForecastRepository.findFirstByOrderByTimeDesc()
    S-->>C: Dữ liệu và mốc giờ
    C-->>M: Kết quả
    M-->>UI: Hiển thị bản đồ và lớp mặc định
    U->>UI: Chọn lớp nhiệt độ
    UI->>M: WeatherMapRepositories.selectLayer(key)
    M->>C: WeatherMapController.layer(...)
    C->>S: WeatherQueryService.layer(...)
    S->>D: GeoCache.getJson(...)
    S-->>C: Giá trị lớp nhiệt độ theo tỉnh
    C-->>M: Kết quả
    M-->>UI: Màu bản đồ, chú giải và thời điểm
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng trên app" as U
participant "«boundary»\nBản đồ trên app" as UI
participant "«control»\nWeatherMapRepositories /\nWeatherMapService" as M
participant "«control»\nMapController /\nBoundaryController /\nWeatherMapController" as C
participant "«control»\nMapConfigService /\nBoundaryService /\nWeatherQueryService" as S
participant "Repository / weather_db và\nbộ nhớ đệm" as D
U -> UI : Chọn Bản đồ
UI -> M : WeatherMapRepositories.loadMap()
M -> C : MapController.config();\nBoundaryController.provinces(...)
C -> S : MapConfigService.config();\nBoundaryService.provinces()
S -> D : WeatherLayerConfigRepository.findAll();\nGeoResourceRepository.provinces()
S --> C : Cấu hình và ranh giới
C --> M : Dữ liệu dựng bản đồ
M -> C : WeatherMapController.all(level);\nWeatherMapController.times()
C -> S : WeatherQueryService.all(level);\nWeatherQueryService.times()
S -> D : GeoCache.getJson(...);\nWeatherGridForecastRepository.findFirstByOrderByTimeDesc()
S --> C : Dữ liệu và mốc giờ
C --> M : Kết quả
M --> UI : Hiển thị bản đồ và lớp mặc định
U -> UI : Chọn lớp nhiệt độ
UI -> M : WeatherMapRepositories.selectLayer(key)
M -> C : WeatherMapController.layer(...)
C -> S : WeatherQueryService.layer(...)
S -> D : GeoCache.getJson(...)
S --> C : Giá trị lớp nhiệt độ theo tỉnh
C --> M : Kết quả
M --> UI : Màu bản đồ, chú giải và thời điểm
@enduml
```

**Kết quả trên app:** App dựng được bản đồ và cập nhật lớp nhiệt độ theo lựa chọn của người dùng.

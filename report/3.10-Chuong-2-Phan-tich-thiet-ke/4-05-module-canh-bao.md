### 4.5. Module xem cảnh báo thời tiết và quản lý địa điểm yêu thích

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.5 và biểu đồ hoạt động tại mục 3.5.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.5.

**Phạm vi biểu đồ:** Người dùng chọn một tỉnh và xem các cảnh báo thời tiết hiện có của tỉnh đó.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Cảnh báo trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API của `service1` | `AdvisoryController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `service1` | `AdvisoryService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Nhóm lưu trữ của `service1`: repository/MongoDB và bộ nhớ đệm Hazelcast | `GeoCache`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng chọn một tỉnh và xem các cảnh báo thời tiết hiện có của tỉnh đó. Chức năng xem cảnh báo là công khai; tỉnh hợp lệ và bộ nhớ đệm đã có dữ liệu cảnh báo cần hiển thị.

**Kịch bản trên web:**

1. Người dùng mở cảnh báo và chọn tỉnh trên giao diện.
2. Giao diện gọi hàm "`AdvisoryController.region(regionCode, commute, user)`" để lấy cảnh báo theo khu vực.
3. Bộ điều khiển gọi hàm "`AdvisoryService.region(regionCode, commute, userId)`" để đọc cảnh báo và thông tin liên quan.
4. Dịch vụ xử lý gọi hàm "`GeoCache.getJson(...)`" để đọc snapshot/chuỗi dự báo trong cache và dữ liệu liên quan.
5. Kho dữ liệu trả kết quả cảnh báo cho dịch vụ xử lý.
6. Dịch vụ xử lý trả danh sách, mức độ và thời gian cho bộ điều khiển.
7. Bộ điều khiển trả thông tin cảnh báo cho giao diện.
8. Giao diện hiển thị chi tiết cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Cảnh báo trên web
    participant C as «control» AdvisoryController
    participant S as «control» AdvisoryService
    participant D as Repository / MongoDB và Hazelcast (Lifeline gộp)
    U->>UI: Mở cảnh báo và chọn tỉnh
    UI->>C: AdvisoryController.region(regionCode, commute, user)
    C->>S: AdvisoryService.region(regionCode, commute, userId)
    S->>D: GeoCache.getJson(...)
    D-->>S: Kết quả cảnh báo
    S-->>C: Danh sách, mức độ và thời gian
    C-->>UI: Thông tin cảnh báo
    UI-->>U: Hiển thị chi tiết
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng" as U
participant "«boundary»\nCảnh báo trên web" as UI
participant "«control»\nAdvisoryController" as C
participant "«control»\nAdvisoryService" as S
participant "Repository / MongoDB và\nHazelcast (Lifeline gộp)" as D
U -> UI : Mở cảnh báo và chọn tỉnh
UI -> C : AdvisoryController.region(regionCode, commute, user)
C -> S : AdvisoryService.region(regionCode, commute, userId)
S -> D : GeoCache.getJson(...)
activate D
D --> S : Kết quả cảnh báo
deactivate D
S --> C : Danh sách, mức độ và thời gian
C --> UI : Thông tin cảnh báo
UI --> U : Hiển thị chi tiết
@enduml
```

**Kết quả:** Giao diện hiển thị danh sách cảnh báo, mức độ và thời gian của tỉnh được chọn.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Cảnh báo trên app: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `WeatherMapRepositories / WeatherMapService`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | Tầng API của `service1` | `AdvisoryController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `service1` | `AdvisoryService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Nhóm lưu trữ của `service1`: repository/MongoDB và bộ nhớ đệm Hazelcast | `GeoCache`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Mục tiêu và điều kiện trên app:** Người dùng mở Cảnh báo từ Bản đồ và xem danh sách cảnh báo được nhóm theo tỉnh trên app. App truy cập được dịch vụ cảnh báo; hệ thống đã có danh sách cảnh báo của các tỉnh.

**Kịch bản trên app:**

1. Người dùng mở Cảnh báo từ Bản đồ trên giao diện.
2. Giao diện gọi hàm "`WeatherMapRepositories.loadAdvisories()`" để tải danh sách cảnh báo.
3. Bộ xử lý trên app gọi hàm "`AdvisoryController.all()`" để lấy danh sách cảnh báo.
4. Bộ điều khiển gọi hàm "`AdvisoryService.all()`" để lấy cảnh báo.
5. Dịch vụ xử lý gọi hàm "`GeoCache.getJson(...)`" để đọc snapshot cảnh báo và dữ liệu liên quan.
6. Dịch vụ xử lý trả danh sách cảnh báo và thời điểm cập nhật cho bộ điều khiển.
7. Bộ điều khiển trả kết quả cho bộ xử lý trên app.
8. Bộ xử lý trên app trả các nhóm cảnh báo theo tỉnh cho giao diện.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Cảnh báo trên app
    participant M as «control» WeatherMapRepositories / WeatherMapService
    participant C as «control» AdvisoryController
    participant S as «control» AdvisoryService
    participant D as Repository / MongoDB và Hazelcast
    U->>UI: Mở Cảnh báo từ Bản đồ
    UI->>M: WeatherMapRepositories.loadAdvisories()
    M->>C: AdvisoryController.all()
    C->>S: AdvisoryService.all()
    S->>D: GeoCache.getJson(...)
    S-->>C: Danh sách cảnh báo và thời điểm cập nhật
    C-->>M: Kết quả
    M-->>UI: Các nhóm cảnh báo theo tỉnh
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng trên app" as U
participant "«boundary»\nCảnh báo trên app" as UI
participant "«control»\nWeatherMapRepositories /\nWeatherMapService" as M
participant "«control»\nAdvisoryController" as C
participant "«control»\nAdvisoryService" as S
participant "Repository / MongoDB và\nHazelcast" as D
U -> UI : Mở Cảnh báo từ Bản đồ
UI -> M : WeatherMapRepositories.loadAdvisories()
M -> C : AdvisoryController.all()
C -> S : AdvisoryService.all()
S -> D : GeoCache.getJson(...)
S --> C : Danh sách cảnh báo và thời điểm cập nhật
C --> M : Kết quả
M --> UI : Các nhóm cảnh báo theo tỉnh
@enduml
```

**Kết quả trên app:** App hiển thị các nhóm cảnh báo theo tỉnh và thời điểm cập nhật.

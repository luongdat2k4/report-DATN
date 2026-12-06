### 4.4. Module xem dự báo thời tiết theo vị trí

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.4 và biểu đồ hoạt động tại mục 3.4.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.4.

**Phạm vi biểu đồ:** Người dùng chọn một địa điểm và xem dự báo theo giờ trên web.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện dự báo và tra cứu thời tiết trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API của `service2` | `ForecastController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `service2` | `HourlyForecastService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `service2` và MongoDB `weather_db` | `AdministrativeBoundaryRepository`, `HourlyForecastRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng chọn một địa điểm và xem dự báo theo giờ trên web. Địa điểm và thời gian được chọn hợp lệ; hệ thống có đủ dữ liệu dự báo theo giờ cho địa điểm này.

**Kịch bản trên web:**

1. Người dùng chọn địa điểm và xem dự báo theo giờ trên giao diện.
2. Giao diện gọi hàm "`ForecastController.hourly(...)`" để lấy dự báo theo giờ cho địa điểm đã chọn.
3. Bộ điều khiển gọi hàm "`HourlyForecastService.hourly(...)`" để xử lý dữ liệu dự báo theo giờ.
4. Dịch vụ xử lý gọi hàm "`AdministrativeBoundaryRepository.findDetailById(locationId)`" để đọc thông tin vị trí.
5. Kho dữ liệu trả vị trí phù hợp cho dịch vụ xử lý.
6. Dịch vụ xử lý gọi hàm "`HourlyForecastRepository.findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)`" để đọc dữ liệu dự báo theo giờ.
7. Kho dữ liệu trả các bản ghi phù hợp cho dịch vụ xử lý.
8. Dịch vụ xử lý thực hiện lời gọi "`ForecastMapper.toHourly(...)`" để ánh xạ dữ liệu dự báo theo giờ sang kết quả trả về.
9. Dịch vụ xử lý trả chuỗi chỉ số và thông tin thời gian cho bộ điều khiển.
10. Bộ điều khiển trả kết quả tra cứu cho giao diện.
11. Giao diện hiển thị dự báo theo giờ trên biểu đồ và bảng cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện dự báo và tra cứu thời tiết trên web
    participant C as «control» ForecastController
    participant S as «control» HourlyForecastService
    participant D as Repository / weather_db (Lifeline gộp)
    U->>UI: Chọn địa điểm và xem dự báo theo giờ
    UI->>C: ForecastController.hourly(...)
    C->>S: HourlyForecastService.hourly(...)
    S->>D: AdministrativeBoundaryRepository.findDetailById(locationId)
    D-->>S: Vị trí phù hợp
    S->>D: HourlyForecastRepository.findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)
    D-->>S: Các bản ghi phù hợp
    S->>S: ForecastMapper.toHourly(...)
    S-->>C: Chuỗi chỉ số và thông tin thời gian
    C-->>UI: Kết quả tra cứu
    UI-->>U: Hiển thị dự báo theo giờ trên biểu đồ và bảng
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng" as U
participant "«boundary»\nGiao diện dự báo và tra cứu\nthời tiết trên web" as UI
participant "«control»\nForecastController" as C
participant "«control»\nHourlyForecastService" as S
participant "Repository / weather_db\n(Lifeline gộp)" as D
U -> UI : Chọn địa điểm và xem dự báo theo giờ
UI -> C : ForecastController.hourly(...)
C -> S : HourlyForecastService.hourly(...)
S -> D : AdministrativeBoundaryRepository.findDetailById(locationId)
activate D
D --> S : Vị trí phù hợp
deactivate D
S -> D : HourlyForecastRepository.findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)
activate D
D --> S : Các bản ghi phù hợp
deactivate D
activate S
S -> S : ForecastMapper.toHourly(...)
deactivate S
S --> C : Chuỗi chỉ số và thông tin thời gian
C --> UI : Kết quả tra cứu
UI --> U : Hiển thị dự báo theo giờ trên biểu đồ và\nbảng
@enduml
```

**Kết quả:** Giao diện hiển thị chuỗi dự báo theo giờ cùng các chỉ số và thông tin thời gian.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Dự báo trên app: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `WeatherRepositories / WeatherService`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | API service2 | `LocationController / ForecastController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Nghiệp vụ service2 | `LocationService / HourlyForecastService / DailyForecastService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** | Repository và MongoDB weather_db | `AdministrativeBoundaryRepository`, `HourlyForecastRepository`, `DailyForecastRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |
| G | **Lifeline thường** | Định vị thiết bị | `LocationHelper`: lấy tọa độ, xử lý quyền và dịch vụ vị trí. |

**Mục tiêu và điều kiện trên app:** App xác định địa điểm từ vị trí thiết bị và hiển thị dự báo theo giờ, theo ngày trên màn hình Dự báo. Thiết bị đã được cấp quyền định vị và lấy được tọa độ trong vùng hỗ trợ; dữ liệu dự báo giờ và ngày đều sẵn sàng.

**Kịch bản trên app:**

1. Người dùng mở Dự báo trên giao diện.
2. Giao diện gọi hàm "`WeatherRepositories.loadForecast()`" để tải dự báo.
3. Bộ xử lý trên app gọi hàm "`LocationHelper.getCurrentPosition()`" để lấy vị trí thiết bị.
4. Thành phần định vị trên thiết bị trả tọa độ thiết bị cho bộ xử lý trên app.
5. Bộ xử lý trên app gọi hàm "`LocationController.resolve(lat, lon)`" để xác định địa điểm từ tọa độ thiết bị.
6. Bộ điều khiển gọi hàm "`LocationService.resolve(lat, lon)`" để xác định địa điểm.
7. Dịch vụ xử lý gọi hàm "`AdministrativeBoundaryRepository.findFirstIntersecting(...)`" để xác định đơn vị hành chính chứa tọa độ thiết bị.
8. Dịch vụ xử lý trả địa điểm phù hợp cho bộ điều khiển.
9. Bộ điều khiển trả kết quả xác định cho bộ xử lý trên app.
10. Bộ xử lý trên app gọi các hàm "`ForecastController.hourly(...)`", "`ForecastController.daily(...)`" để lấy dự báo theo giờ và theo ngày.
11. Bộ điều khiển gọi các hàm "`HourlyForecastService.hourly(...)`", "`DailyForecastService.daily(...)`" để xử lý các yêu cầu dự báo theo giờ và theo ngày.
12. Dịch vụ xử lý gọi các hàm "`HourlyForecastRepository.findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)`", "`DailyForecastRepository.findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastDateAscIssuedAtDesc(...)`" để đọc các bản ghi dự báo giờ và ngày.
13. Dịch vụ xử lý trả dự báo theo giờ và theo ngày cho bộ điều khiển.
14. Bộ điều khiển trả kết quả dự báo đầy đủ cho bộ xử lý trên app.
15. Bộ xử lý trên app trả thời tiết, danh sách giờ / ngày và biểu đồ cho giao diện.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Dự báo trên app
    participant M as «control» WeatherRepositories / WeatherService
    participant G as Định vị thiết bị
    participant C as «control» LocationController / ForecastController
    participant S as «control» LocationService / HourlyForecastService / DailyForecastService
    participant D as Repository / weather_db
    U->>UI: Mở Dự báo
    UI->>M: WeatherRepositories.loadForecast()
    M->>G: LocationHelper.getCurrentPosition()
    G-->>M: Tọa độ thiết bị
    M->>C: LocationController.resolve(lat, lon)
    C->>S: LocationService.resolve(lat, lon)
    S->>D: AdministrativeBoundaryRepository.findFirstIntersecting(...)
    S-->>C: Địa điểm phù hợp
    C-->>M: Kết quả xác định
    M->>C: ForecastController.hourly(...)#59; ForecastController.daily(...)
    C->>S: HourlyForecastService.hourly(...)#59; DailyForecastService.daily(...)
    S->>D: HourlyForecastRepository.findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...)#59; DailyForecastRepository.findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastDateAscIssuedAtDesc(...)
    S-->>C: Dự báo theo giờ và theo ngày
    C-->>M: Kết quả dự báo đầy đủ
    M-->>UI: Thời tiết, danh sách giờ / ngày và biểu đồ
    Note over M,C: Các lời gọi lấy dự báo giờ và ngày được gộp để thể hiện một lần tải dự báo trên app.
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng trên app" as U
participant "«boundary»\nDự báo trên app" as UI
participant "«control»\nWeatherRepositories /\nWeatherService" as M
participant "Định vị thiết bị" as G
participant "«control»\nLocationController /\nForecastController" as C
participant "«control»\nLocationService /\nHourlyForecastService /\nDailyForecastService" as S
participant "Repository / weather_db" as D
U -> UI : Mở Dự báo
UI -> M : WeatherRepositories.loadForecast()
M -> G : LocationHelper.getCurrentPosition()
activate G
G --> M : Tọa độ thiết bị
deactivate G
M -> C : LocationController.resolve(lat, lon)
C -> S : LocationService.resolve(lat, lon)
S -> D : AdministrativeBoundaryRepository.findFirstIntersecting(...)
S --> C : Địa điểm phù hợp
C --> M : Kết quả xác định
M -> C : ForecastController.hourly(...);\nForecastController.daily(...)
C -> S : HourlyForecastService.hourly(...);\nDailyForecastService.daily(...)
S -> D : HourlyForecastRepository.findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastTimeAscIssuedAtDesc(...);\nDailyForecastRepository.findByRegionCodeAndSourceTypeAndSourceCodeOrderByForecastDateAscIssuedAtDesc(...)
S --> C : Dự báo theo giờ và theo ngày
C --> M : Kết quả dự báo đầy đủ
M --> UI : Thời tiết, danh sách giờ / ngày và biểu đồ
note over M,C : Các lời gọi lấy dự báo giờ và ngày được gộp để thể hiện một lần\ntải dự báo trên app.
@enduml
```

**Kết quả trên app:** Màn hình Dự báo hiển thị thông tin thời tiết, danh sách giờ, danh sách ngày và biểu đồ của địa điểm đã xác định.

### 4.3. Module xem bản đồ thời tiết thời gian thực

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.3 cùng biểu đồ hoạt động tại mục 3.3. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.3.

**Phạm vi đối chiếu với use case:** Hình mô tả việc mở bản đồ, chọn lớp, khu vực và thời điểm tại mục 2.3; thể hiện nhánh không có dữ liệu và cảnh báo dữ liệu cũ. Tìm kiếm, định vị và các lớp phủ chuyên biệt là các tương tác bổ sung của cùng use case.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện bản đồ thời tiết: bản đồ, bộ chọn lớp dữ liệu, khu vực, mốc thời gian và chú giải; hiển thị dữ liệu cùng cảnh báo thời điểm cập nhật. |
| C | **Control** | Tầng API của `service1` | Nhóm `MapController`, `BoundaryController`, `WeatherMapController`: cung cấp cấu hình, ranh giới và giá trị thời tiết. |
| S | **Control** | Tầng nghiệp vụ của `service1` | Nhóm `MapConfigService`, `BoundaryService`, `WeatherQueryService`, `GridService`: dựng cấu hình và truy vấn dữ liệu hiển thị. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `service1` và MongoDB `weather_db` | Tiêu biểu: `WeatherLayerConfigRepository` → `weather_layer_configs`; `AdministrativeBoundaryRepository` → `administrative_boundaries`; `GridPointRepository` → `grid_points`; `RegionWeatherCurrentRepository` → `region_weather_current`; `WeatherGridForecastRepository` → `weather_grid_forecast`. Một số dữ liệu tham chiếu/cấu hình còn được đọc từ tài nguyên và cấu hình ứng dụng; cache được lược giản trong hình. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Hiển thị lớp dữ liệu thời tiết tại khu vực và mốc thời gian người dùng chọn. Chức năng công khai; cấu hình lớp và dữ liệu tương ứng đã được tác vụ nền thu thập. Thiết bị hỗ trợ bản đồ.

**Kịch bản trên web:**

1. Người dùng mở chức năng Bản đồ trên giao diện bản đồ thời tiết.
2. Giao diện bản đồ thời tiết gọi các hàm "`MapController.config()`", "`BoundaryController.provinces(...)`", "`WeatherMapController.times()`" để lấy cấu hình lớp, ranh giới và mốc khả dụng.
3. Bộ điều khiển gọi các hàm "`MapConfigService.config()`", "`BoundaryService.provinces()`", "`WeatherQueryService.times()`" để đọc cấu hình và dữ liệu tham chiếu.
4. Dịch vụ xử lý gọi các hàm "`WeatherLayerConfigRepository.findAll()`", "`GeoResourceRepository.provinces()`", "`WeatherGridForecastRepository.findFirstByOrderByTimeDesc()`" để truy vấn cấu hình và ranh giới.
5. Kho dữ liệu trả dữ liệu tham chiếu cho dịch vụ xử lý.
6. Dịch vụ xử lý trả cấu hình bản đồ cho bộ điều khiển bản đồ.
7. Bộ điều khiển bản đồ trả thông tin dựng bản đồ về giao diện bản đồ thời tiết.
8. Giao diện bản đồ thời tiết hiển thị bản đồ và danh sách lớp cho người dùng.
9. Người dùng chọn lớp dữ liệu, khu vực và thời điểm trên giao diện bản đồ thời tiết.
10. Giao diện bản đồ thời tiết gọi các hàm "`WeatherMapController.layer(...)`" hoặc "`WeatherMapController.grid(...)`" để truy vấn dữ liệu bản đồ.
11. Bộ điều khiển gọi các hàm "`WeatherQueryService.layer(...)`" hoặc "`WeatherQueryService.grid(...)`" để kiểm tra lựa chọn và lấy dữ liệu.
12. Dịch vụ xử lý gọi các hàm "`GeoCache.getJson(...)`", "`WeatherGridForecastRepository.findAllAtTime(...)`" để đọc dữ liệu lưới hoặc theo đơn vị hành chính.
13. Kho dữ liệu trả dữ liệu cùng thời điểm cập nhật cho dịch vụ xử lý.
14. Nếu lựa chọn không hợp lệ hoặc không có dữ liệu, dịch vụ xử lý trả lỗi hoặc kết quả không có dữ liệu cho bộ điều khiển bản đồ.
15. Bộ điều khiển bản đồ chuyển thông tin phản hồi về giao diện bản đồ thời tiết.
16. Nếu mốc thời gian nằm ngoài phạm vi hỗ trợ, giao diện bản đồ thời tiết thực hiện lời gọi "`setSelected(null)`" để đưa lựa chọn thời gian về mốc Hiện tại khi mốc đang chọn không còn trong danh sách.
17. Giao diện bản đồ thời tiết thông báo cho người dùng và hiển thị lựa chọn hợp lệ.
18. Nếu có dữ liệu, dịch vụ xử lý trả giá trị của lớp và thông tin thời điểm cho bộ điều khiển bản đồ.
19. Bộ điều khiển bản đồ trả dữ liệu hiển thị bản đồ về giao diện bản đồ thời tiết.
20. Giao diện bản đồ thời tiết cập nhật màu, chú giải và đơn vị đo để người dùng quan sát.
21. Nếu dữ liệu cũ so với ngưỡng hiển thị, giao diện bản đồ thời tiết cảnh báo thời điểm cập nhật cho người dùng.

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
    U->>UI: Chọn lớp, khu vực và thời điểm
    UI->>C: WeatherMapController.layer(...) / WeatherMapController.grid(...)
    C->>S: WeatherQueryService.layer(...) / WeatherQueryService.grid(...)
    S->>D: GeoCache.getJson(...)#59; WeatherGridForecastRepository.findAllAtTime(...)
    D-->>S: Dữ liệu và thời điểm cập nhật
    alt Lựa chọn không hợp lệ hoặc không có dữ liệu
        S-->>C: Lỗi hoặc kết quả không có dữ liệu
        C-->>UI: Thông tin phản hồi
        opt Mốc thời gian ngoài phạm vi
            UI->>UI: setSelected(null)
        end
        UI-->>U: Thông báo và hiển thị lựa chọn hợp lệ
    else Có dữ liệu
        S-->>C: Giá trị lớp và thông tin thời điểm
        C-->>UI: Dữ liệu hiển thị bản đồ
        UI-->>U: Cập nhật màu, chú giải và đơn vị
        opt Dữ liệu cũ so với ngưỡng hiển thị
            UI-->>U: Cảnh báo thời điểm cập nhật
        end
    end
```

**Hình 22a: Biểu đồ tuần tự module xem bản đồ thời tiết thời gian thực trên web**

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
U -> UI : Chọn lớp, khu vực và thời điểm
UI -> C : WeatherMapController.layer(...) /\nWeatherMapController.grid(...)
C -> S : WeatherQueryService.layer(...) /\nWeatherQueryService.grid(...)
S -> D : GeoCache.getJson(...);\nWeatherGridForecastRepository.findAllAtTime(...)
activate D
D --> S : Dữ liệu và thời điểm cập nhật
deactivate D
alt Lựa chọn không hợp lệ hoặc không có dữ liệu
    S --> C : Lỗi hoặc kết quả không có dữ liệu
    C --> UI : Thông tin phản hồi
    opt Mốc thời gian ngoài phạm vi
        activate UI
        UI -> UI : setSelected(null)
        deactivate UI
    end
    UI --> U : Thông báo và hiển thị lựa chọn hợp lệ
else Có dữ liệu
    S --> C : Giá trị lớp và thông tin thời điểm
    C --> UI : Dữ liệu hiển thị bản đồ
    UI --> U : Cập nhật màu, chú giải và đơn vị
    opt Dữ liệu cũ so với ngưỡng hiển thị
        UI --> U : Cảnh báo thời điểm cập nhật
    end
end
@enduml
```

**Kết quả:** Bản đồ thể hiện dữ liệu của đúng lựa chọn; các yêu cầu xem không mặc định kích hoạt tải trực tiếp từ nguồn thời tiết ngoài.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `WeatherMapScreen`, `WeatherMapViewWidget`, `MapDetailSheetWidget`: Bản đồ và bảng chi tiết trên app. |
| M | **Control** | Xử lý và giao tiếp API phía app | `WeatherMapRepositories`, `WeatherMapService`. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | Tầng API của `service1` | Nhóm `MapController`, `BoundaryController`, `WeatherMapController`: cung cấp cấu hình, ranh giới và giá trị thời tiết. |
| S | **Control** | Tầng nghiệp vụ của `service1` | Nhóm `MapConfigService`, `BoundaryService`, `WeatherQueryService`, `GridService`: dựng cấu hình và truy vấn dữ liệu hiển thị. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `service1` và MongoDB `weather_db` | Tiêu biểu: `WeatherLayerConfigRepository` → `weather_layer_configs`; `AdministrativeBoundaryRepository` → `administrative_boundaries`; `GridPointRepository` → `grid_points`; `RegionWeatherCurrentRepository` → `region_weather_current`; `WeatherGridForecastRepository` → `weather_grid_forecast`. Một số dữ liệu tham chiếu/cấu hình còn được đọc từ tài nguyên và cấu hình ứng dụng; cache được lược giản trong hình. |
| G | **Lifeline thường** | Định vị thiết bị | `LocationHelper`: cung cấp tọa độ khi người dùng cho phép. |

**Mục tiêu và điều kiện trên app:** Người dùng đã vào app mở Bản đồ để xem lớp thời tiết, chọn khu vực và giờ. Dữ liệu bản đồ được đọc từ hệ thống; không mặc định gọi nguồn thời tiết ngoài ở mỗi thao tác.

**Kịch bản trên app:**

1. Người dùng chọn Bản đồ trên giao diện bản đồ trên app.
2. Giao diện bản đồ thời tiết trên app gọi hàm "`WeatherMapRepositories.loadMap()`" để tải bản đồ.
3. Trong luồng cấu hình và ranh giới chạy song song, bộ xử lý bản đồ thời tiết trên app gọi các hàm "`MapController.config()`", "`BoundaryController.provinces(...)`" để lấy cấu hình và ranh giới tỉnh.
4. Bộ điều khiển gọi các hàm "`MapConfigService.config()`", "`BoundaryService.provinces()`" để đọc cấu hình và ranh giới.
5. Dịch vụ xử lý gọi các hàm "`WeatherLayerConfigRepository.findAll()`", "`GeoResourceRepository.provinces()`" để truy vấn dữ liệu tham chiếu.
6. Dịch vụ bản đồ và địa lý trả cấu hình và ranh giới cho bộ điều khiển bản đồ và địa lý.
7. Bộ điều khiển bản đồ và địa lý trả dữ liệu dựng bản đồ cho bộ xử lý bản đồ trên app.
8. Trong luồng thời tiết và thanh thời gian chạy song song, bộ xử lý bản đồ thời tiết trên app gọi các hàm "`WeatherMapController.all(level)`", "`WeatherMapController.times()`" để lấy thời tiết tổng hợp và các mốc giờ.
9. Bộ điều khiển gọi các hàm "`WeatherQueryService.all(level)`", "`WeatherQueryService.times()`" để lấy dữ liệu hiển thị.
10. Dịch vụ xử lý gọi các hàm "`GeoCache.getJson(...)`", "`WeatherGridForecastRepository.findFirstByOrderByTimeDesc()`" để đọc dữ liệu thời tiết.
11. Dịch vụ bản đồ và địa lý trả dữ liệu và mốc giờ cho bộ điều khiển bản đồ và địa lý.
12. Bộ điều khiển bản đồ và địa lý trả kết quả cho bộ xử lý bản đồ trên app.
13. Nếu không có ranh giới để hiển thị, bộ xử lý bản đồ trên app trả lỗi / không có dữ liệu cho giao diện bản đồ trên app.
14. Giao diện bản đồ trên app hiển thị thử lại hoặc quay về cho người dùng.
15. Nếu dựng được bản đồ, bộ xử lý bản đồ trên app trả phản hồi để giao diện bản đồ trên app hiển thị bản đồ và lớp mặc định.
16. Nếu người dùng đổi lớp hoặc thời điểm, người dùng chọn lớp, giờ hoặc phát / dừng trên giao diện bản đồ trên app.
17. Giao diện bản đồ thời tiết trên app gọi các hàm "`WeatherMapRepositories.selectLayer(key)`" hoặc "`WeatherMapRepositories.seek(index)`" hoặc "`WeatherMapRepositories.togglePlay()`" để cập nhật lựa chọn.
18. Nếu dữ liệu cần xem chưa được tải, bộ xử lý bản đồ thời tiết trên app gọi hàm "`WeatherMapController.layer(...)`" để lấy giá trị theo lớp, cấp hành chính và giờ.
19. Bộ điều khiển gọi hàm "`WeatherQueryService.layer(...)`" để truy vấn dữ liệu.
20. Dịch vụ xử lý gọi các hàm "`GeoCache.getJson(...)`", "`WeatherGridForecastRepository.findAllAtTime(...)`" để đọc giá trị phù hợp.
21. Dịch vụ bản đồ và địa lý trả dữ liệu hoặc trạng thái thiếu cho bộ điều khiển bản đồ và địa lý.
22. Bộ điều khiển bản đồ và địa lý trả kết quả cho bộ xử lý bản đồ trên app.
23. Nếu người dùng đổi lớp hoặc thời điểm, bộ xử lý bản đồ trên app trả màu bản đồ, chú giải và thời điểm cho giao diện bản đồ trên app.
24. Nếu người dùng tìm địa danh hoặc chạm khu vực, người dùng chọn gợi ý hoặc chạm tỉnh / xã trên giao diện bản đồ trên app.
25. Giao diện bản đồ thời tiết trên app gọi các hàm "`WeatherMapRepositories.pickSearchResult(item)`" hoặc "`WeatherMapRepositories.selectProvince(...)`" hoặc "`WeatherMapRepositories.selectCommune(...)`" để xác định khu vực và thông tin thời tiết.
26. Nếu cần tìm kiếm / bổ sung dữ liệu, bộ xử lý bản đồ thời tiết trên app gọi các hàm "`GeoController.search(...)`" hoặc "`GeoController.reverse(lat, lon)`" để tìm địa danh hoặc lấy thông tin khu vực.
27. Bộ điều khiển bản đồ và địa lý trả khu vực và dữ liệu khả dụng cho bộ xử lý bản đồ trên app.
28. Nếu người dùng tìm địa danh hoặc chạm khu vực, bộ xử lý bản đồ trên app trả phản hồi để giao diện bản đồ trên app mở bảng thông tin phía dưới.
29. Nếu người dùng chọn định vị, người dùng chọn vị trí thiết bị trên giao diện bản đồ trên app.
30. Giao diện bản đồ thời tiết trên app gọi hàm "`WeatherMapRepositories.locate()`" để định vị.
31. Bộ xử lý bản đồ thời tiết trên app gọi hàm "`LocationHelper.getCurrentPosition()`" để xin quyền và lấy tọa độ.
32. Thành phần định vị thiết bị trả tọa độ hoặc lỗi cho bộ xử lý bản đồ trên app.
33. Nếu lấy được vị trí, bộ xử lý bản đồ thời tiết trên app gọi hàm "`GeoController.myLocation(...)`" để xác định khu vực tại tọa độ.
34. Bộ điều khiển bản đồ và địa lý trả khu vực và thông tin liên quan cho bộ xử lý bản đồ trên app.
35. Bộ xử lý bản đồ trên app trả phản hồi để giao diện bản đồ trên app chuyển bản đồ và mở bảng thông tin.
36. Nếu không lấy được vị trí, bộ xử lý bản đồ trên app trả phản hồi để giao diện bản đồ trên app thông báo lỗi, giữ cách chọn thủ công.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Bản đồ / bảng chi tiết
    participant M as «control» WeatherMapRepositories / WeatherMapService
    participant G as Định vị thiết bị
    participant C as «control» MapController / BoundaryController / WeatherMapController / GeoController
    participant S as «control» MapConfigService / BoundaryService / WeatherQueryService / SearchService / ReverseGeocodeService / LocationContextService
    participant D as Repository / weather_db và bộ nhớ đệm
    U->>UI: Chọn Bản đồ
    UI->>M: WeatherMapRepositories.loadMap()
    par Cấu hình và ranh giới
        M->>C: MapController.config()#59; BoundaryController.provinces(...)
        C->>S: MapConfigService.config()#59; BoundaryService.provinces()
        S->>D: WeatherLayerConfigRepository.findAll()#59; GeoResourceRepository.provinces()
        S-->>C: Cấu hình và ranh giới
        C-->>M: Dữ liệu dựng bản đồ
    and Thời tiết và thanh thời gian
        M->>C: WeatherMapController.all(level)#59; WeatherMapController.times()
        C->>S: WeatherQueryService.all(level)#59; WeatherQueryService.times()
        S->>D: GeoCache.getJson(...)#59; WeatherGridForecastRepository.findFirstByOrderByTimeDesc()
        S-->>C: Dữ liệu và mốc giờ
        C-->>M: Kết quả
    end
    alt Không có ranh giới để hiển thị
        M-->>UI: Lỗi / không có dữ liệu
        UI-->>U: Thử lại hoặc quay về
    else Dựng được bản đồ
        M-->>UI: Hiển thị bản đồ và lớp mặc định
        opt Người dùng đổi lớp hoặc thời điểm
            U->>UI: Chọn lớp, giờ hoặc phát / dừng
            UI->>M: WeatherMapRepositories.selectLayer(key) / WeatherMapRepositories.seek(index) / WeatherMapRepositories.togglePlay()
            opt Dữ liệu cần xem chưa được tải
                M->>C: WeatherMapController.layer(...)
                C->>S: WeatherQueryService.layer(...)
                S->>D: GeoCache.getJson(...)#59; WeatherGridForecastRepository.findAllAtTime(...)
                S-->>C: Dữ liệu hoặc trạng thái thiếu
                C-->>M: Kết quả
            end
            M-->>UI: Màu bản đồ, chú giải và thời điểm
        end
        opt Người dùng tìm địa danh hoặc chạm khu vực
            U->>UI: Chọn gợi ý hoặc chạm tỉnh / xã
            UI->>M: WeatherMapRepositories.pickSearchResult(item) / WeatherMapRepositories.selectProvince(...) / WeatherMapRepositories.selectCommune(...)
            opt Cần tìm kiếm / bổ sung dữ liệu
                M->>C: GeoController.search(...) / GeoController.reverse(lat, lon)
                C-->>M: Khu vực và dữ liệu khả dụng
            end
            M-->>UI: Mở bảng thông tin phía dưới
        end
        opt Người dùng chọn định vị
            U->>UI: Chọn vị trí thiết bị
            UI->>M: WeatherMapRepositories.locate()
            M->>G: LocationHelper.getCurrentPosition()
            G-->>M: Tọa độ hoặc lỗi
            alt Lấy được vị trí
                M->>C: GeoController.myLocation(...)
                C-->>M: Khu vực và thông tin liên quan
                M-->>UI: Chuyển bản đồ và mở bảng thông tin
            else Không lấy được vị trí
                M-->>UI: Thông báo lỗi, giữ cách chọn thủ công
            end
        end
        Note over M,C: Cảnh báo được tải riêng theo mục 4.5
    end
```

**Hình 22b: Biểu đồ tuần tự xem bản đồ thời tiết thời gian thực trên ứng dụng di động**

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
participant "«boundary»\nBản đồ / bảng chi tiết" as UI
participant "«control»\nWeatherMapRepositories /\nWeatherMapService" as M
participant "Định vị thiết bị" as G
participant "«control»\nMapController /\nBoundaryController /\nWeatherMapController /\nGeoController" as C
participant "«control»\nMapConfigService /\nBoundaryService /\nWeatherQueryService /\nSearchService /\nReverseGeocodeService /\nLocationContextService" as S
participant "Repository / weather_db và\nbộ nhớ đệm" as D
U -> UI : Chọn Bản đồ
UI -> M : WeatherMapRepositories.loadMap()
par Cấu hình và ranh giới
    M -> C : MapController.config();\nBoundaryController.provinces(...)
    C -> S : MapConfigService.config();\nBoundaryService.provinces()
    S -> D : WeatherLayerConfigRepository.findAll();\nGeoResourceRepository.provinces()
    S --> C : Cấu hình và ranh giới
    C --> M : Dữ liệu dựng bản đồ
else Thời tiết và thanh thời gian
    M -> C : WeatherMapController.all(level);\nWeatherMapController.times()
    C -> S : WeatherQueryService.all(level);\nWeatherQueryService.times()
    S -> D : GeoCache.getJson(...);\nWeatherGridForecastRepository.findFirstByOrderByTimeDesc()
    S --> C : Dữ liệu và mốc giờ
    C --> M : Kết quả
end
alt Không có ranh giới để hiển thị
    M --> UI : Lỗi / không có dữ liệu
    UI --> U : Thử lại hoặc quay về
else Dựng được bản đồ
    M --> UI : Hiển thị bản đồ và lớp mặc định
    opt Người dùng đổi lớp hoặc thời điểm
        U -> UI : Chọn lớp, giờ hoặc phát / dừng
        UI -> M : WeatherMapRepositories.selectLayer(key) /\nWeatherMapRepositories.seek(index) /\nWeatherMapRepositories.togglePlay()
        opt Dữ liệu cần xem chưa được tải
            M -> C : WeatherMapController.layer(...)
            C -> S : WeatherQueryService.layer(...)
            S -> D : GeoCache.getJson(...);\nWeatherGridForecastRepository.findAllAtTime(...)
            S --> C : Dữ liệu hoặc trạng thái thiếu
            C --> M : Kết quả
        end
        M --> UI : Màu bản đồ, chú giải và thời điểm
    end
    opt Người dùng tìm địa danh hoặc chạm khu vực
        U -> UI : Chọn gợi ý hoặc chạm tỉnh / xã
        UI -> M : WeatherMapRepositories.pickSearchResult(item) /\nWeatherMapRepositories.selectProvince(...) /\nWeatherMapRepositories.selectCommune(...)
        opt Cần tìm kiếm / bổ sung dữ liệu
            M -> C : GeoController.search(...) /\nGeoController.reverse(lat, lon)
            activate C
            C --> M : Khu vực và dữ liệu khả dụng
            deactivate C
        end
        M --> UI : Mở bảng thông tin phía dưới
    end
    opt Người dùng chọn định vị
        U -> UI : Chọn vị trí thiết bị
        UI -> M : WeatherMapRepositories.locate()
        M -> G : LocationHelper.getCurrentPosition()
        activate G
        G --> M : Tọa độ hoặc lỗi
        deactivate G
        alt Lấy được vị trí
            M -> C : GeoController.myLocation(...)
            activate C
            C --> M : Khu vực và thông tin liên quan
            deactivate C
            M --> UI : Chuyển bản đồ và mở bảng thông tin
        else Không lấy được vị trí
            M --> UI : Thông báo lỗi, giữ cách chọn thủ công
        end
    end
    note over M,C : Cảnh báo được tải riêng theo mục 4.5
end
@enduml
```

**Kết quả trên app:** Bản đồ app cập nhật theo lựa chọn và mở thông tin trong bảng phía dưới; dữ liệu đã tải có thể được tái sử dụng, nên không phải mỗi thao tác đều tạo một yêu cầu HTTP mới.

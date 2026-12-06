### 4.7. Module xem kết quả và đánh giá sai số của mô phỏng

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.7 và biểu đồ hoạt động tại mục 3.7.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.7.

**Phạm vi biểu đồ:** Người dùng xem kết quả của một phiên mô phỏng đã hoàn tất và tính đánh giá sai số với quan trắc.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `SessionController` | **Control** | API backend — simulation-service | Đối tượng SessionController; tiếp nhận `regionSeries(user, id, regionCode)`, `evaluate(user, id)`. |
| `SessionService` | **Control** | Xử lý backend — simulation-service | Đối tượng SessionService; tiếp nhận `regionSeries(user, id, regionCode)`. |
| `SimulationSessionRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng SimulationSessionRepository; tiếp nhận `findById(id)`, `findById(sessionId)`, `saveEvaluation(...)`. |
| `SimulationResultRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng SimulationResultRepository; tiếp nhận `findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)`, `findBySessionIdOrderByRegionCodeAscForecastHourAsc(...)`. |
| `EvaluationService` | **Control** | Xử lý backend — simulation-service | Đối tượng EvaluationService; tiếp nhận `evaluate(user, sessionId)`, `summarize(rows, hoursTotal, now)`. |
| `ObservedWeatherHistoryRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng ObservedWeatherHistoryRepository; tiếp nhận `findHourly(...)`. |
| `SimulationEvaluationRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng SimulationEvaluationRepository; tiếp nhận `deleteBySessionIdIn(...)`, `insert(rows)`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Mục tiêu và điều kiện:** Người dùng xem kết quả của một phiên mô phỏng đã hoàn tất và tính đánh giá sai số với quan trắc. Người dùng được phép truy cập phiên COMPLETED; tỉnh thuộc phiên và có đủ các cặp dữ liệu mô phỏng, quan trắc hợp lệ để tính đánh giá.

**Kịch bản trên web:**

Kịch bản bắt đầu khi giao diện đã mở phần kết quả của một phiên COMPLETED và dữ liệu quan trắc phù hợp đã có để tính đánh giá.

1. Người dùng thao tác trên Giao diện kết quả và đánh giá mô phỏng trên web: Chọn phiên và tỉnh cần xem.
2. Giao diện kết quả và đánh giá mô phỏng trên web gọi phương thức `regionSeries(user, id, regionCode)` của SessionController.
3. SessionController gọi phương thức `regionSeries(user, id, regionCode)` của SessionService.
4. SessionService gọi phương thức `findById(id)` của SimulationSessionRepository.
5. SimulationSessionRepository trả về cho SessionService: Thông tin phiên COMPLETED.
6. SessionService gọi phương thức `findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)` của SimulationResultRepository.
7. SimulationResultRepository trả về cho SessionService: Giá trị mô phỏng và đường nền.
8. SessionService trả về cho SessionController: Chuỗi mô phỏng và đường nền.
9. SessionController trả về cho Giao diện kết quả và đánh giá mô phỏng trên web: Chuỗi mô phỏng và đường nền.
10. Giao diện kết quả và đánh giá mô phỏng trên web hiển thị cho người dùng: Bản đồ, chỉ số và chênh lệch với đường nền.
11. Người dùng thao tác trên Giao diện kết quả và đánh giá mô phỏng trên web: Chọn Đánh giá.
12. Giao diện kết quả và đánh giá mô phỏng trên web gọi phương thức `evaluate(user, id)` của SessionController.
13. SessionController gọi phương thức `evaluate(user, sessionId)` của EvaluationService.
14. EvaluationService gọi phương thức `findById(sessionId)` của SimulationSessionRepository.
15. SimulationSessionRepository trả về cho EvaluationService: Phiên COMPLETED được phép truy cập.
16. EvaluationService gọi phương thức `findBySessionIdOrderByRegionCodeAscForecastHourAsc(...)` của SimulationResultRepository.
17. SimulationResultRepository trả về cho EvaluationService: Các kết quả mô phỏng.
18. EvaluationService gọi phương thức `findHourly(...)` của ObservedWeatherHistoryRepository.
19. ObservedWeatherHistoryRepository trả về cho EvaluationService: Quan trắc thực tế phù hợp.
20. EvaluationService gọi phương thức `deleteBySessionIdIn(...)` của SimulationEvaluationRepository.
21. SimulationEvaluationRepository trả về cho EvaluationService: Đã xóa đánh giá cũ.
22. EvaluationService gọi phương thức `insert(rows)` của SimulationEvaluationRepository.
23. SimulationEvaluationRepository trả về cho EvaluationService: Các dòng đánh giá.
24. EvaluationService gọi phương thức nội bộ `summarize(rows, hoursTotal, now)`.
25. EvaluationService trả về cho EvaluationService: Tổng hợp chỉ số và độ phủ.
26. EvaluationService gọi phương thức `saveEvaluation(...)` của SimulationSessionRepository.
27. SimulationSessionRepository trả về cho EvaluationService: Đã lưu tổng hợp đánh giá.
28. EvaluationService trả về cho SessionController: Chỉ số đánh giá và độ phủ.
29. SessionController trả về cho Giao diện kết quả và đánh giá mô phỏng trên web: Chỉ số đánh giá và độ phủ.
30. Giao diện kết quả và đánh giá mô phỏng trên web hiển thị cho người dùng: Hiển thị đánh giá.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện kết quả và đánh giá mô phỏng trên web
    participant SessionController as «control» SessionController
    participant SessionService as «control» SessionService
    participant SimulationSessionRepository as «repository» SimulationSessionRepository
    participant SimulationResultRepository as «repository» SimulationResultRepository
    participant EvaluationService as «control» EvaluationService
    participant ObservedWeatherHistoryRepository as «repository» ObservedWeatherHistoryRepository
    participant SimulationEvaluationRepository as «repository» SimulationEvaluationRepository
    U->>UI: Chọn phiên và tỉnh cần xem
    UI->>SessionController: regionSeries(user, id, regionCode)
    SessionController->>SessionService: regionSeries(user, id, regionCode)
    SessionService->>SimulationSessionRepository: findById(id)
    SimulationSessionRepository-->>SessionService: Thông tin phiên COMPLETED
    Note over SessionService: Kiểm tra quyền sở hữu/truy cập và tỉnh thuộc phạm vi phiên.
    SessionService->>SimulationResultRepository: findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)
    SimulationResultRepository-->>SessionService: Giá trị mô phỏng và đường nền
    SessionService-->>SessionController: Chuỗi mô phỏng và đường nền
    SessionController-->>UI: Chuỗi mô phỏng và đường nền
    UI-->>U: Bản đồ, chỉ số và chênh lệch với đường nền
    U->>UI: Chọn Đánh giá
    UI->>SessionController: evaluate(user, id)
    SessionController->>EvaluationService: evaluate(user, sessionId)
    EvaluationService->>SimulationSessionRepository: findById(sessionId)
    SimulationSessionRepository-->>EvaluationService: Phiên COMPLETED được phép truy cập
    EvaluationService->>SimulationResultRepository: findBySessionIdOrderByRegionCodeAscForecastHourAsc(...)
    SimulationResultRepository-->>EvaluationService: Các kết quả mô phỏng
    EvaluationService->>ObservedWeatherHistoryRepository: findHourly(...)
    ObservedWeatherHistoryRepository-->>EvaluationService: Quan trắc thực tế phù hợp
    Note over EvaluationService: Ghép các mốc có quan trắc và tính sai số theo chỉ số.
    EvaluationService->>SimulationEvaluationRepository: deleteBySessionIdIn(...)
    SimulationEvaluationRepository-->>EvaluationService: Đã xóa đánh giá cũ
    EvaluationService->>SimulationEvaluationRepository: insert(rows)
    SimulationEvaluationRepository-->>EvaluationService: Các dòng đánh giá
    EvaluationService->>EvaluationService: summarize(rows, hoursTotal, now)
    EvaluationService-->>EvaluationService: Tổng hợp chỉ số và độ phủ
    EvaluationService->>SimulationSessionRepository: saveEvaluation(...)
    SimulationSessionRepository-->>EvaluationService: Đã lưu tổng hợp đánh giá
    EvaluationService-->>SessionController: Chỉ số đánh giá và độ phủ
    SessionController-->>UI: Chỉ số đánh giá và độ phủ
    UI-->>U: Hiển thị đánh giá
```

**Hình 26a: Biểu đồ tuần tự xem kết quả và tính đánh giá sai số trên web**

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
participant "«boundary»\nGiao diện kết quả và đánh giá mô phỏng trên web" as UI
participant "«control»\nSessionController" as SessionController
participant "«control»\nSessionService" as SessionService
participant "«repository»\nSimulationSessionRepository" as SimulationSessionRepository
participant "«repository»\nSimulationResultRepository" as SimulationResultRepository
participant "«control»\nEvaluationService" as EvaluationService
participant "«repository»\nObservedWeatherHistoryRepository" as ObservedWeatherHistoryRepository
participant "«repository»\nSimulationEvaluationRepository" as SimulationEvaluationRepository
U -> UI : Chọn phiên và tỉnh cần xem
UI -> SessionController : regionSeries(user, id, regionCode)
SessionController -> SessionService : regionSeries(user, id, regionCode)
SessionService -> SimulationSessionRepository : findById(id)
SimulationSessionRepository --> SessionService : Thông tin phiên COMPLETED
note over SessionService : Kiểm tra quyền sở hữu/truy cập và tỉnh thuộc phạm vi phiên.
SessionService -> SimulationResultRepository : findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)
SimulationResultRepository --> SessionService : Giá trị mô phỏng và đường nền
SessionService --> SessionController : Chuỗi mô phỏng và đường nền
SessionController --> UI : Chuỗi mô phỏng và đường nền
UI --> U : Bản đồ, chỉ số và chênh lệch với đường nền
U -> UI : Chọn Đánh giá
UI -> SessionController : evaluate(user, id)
SessionController -> EvaluationService : evaluate(user, sessionId)
EvaluationService -> SimulationSessionRepository : findById(sessionId)
SimulationSessionRepository --> EvaluationService : Phiên COMPLETED được phép truy cập
EvaluationService -> SimulationResultRepository : findBySessionIdOrderByRegionCodeAscForecastHourAsc(...)
SimulationResultRepository --> EvaluationService : Các kết quả mô phỏng
EvaluationService -> ObservedWeatherHistoryRepository : findHourly(...)
ObservedWeatherHistoryRepository --> EvaluationService : Quan trắc thực tế phù hợp
note over EvaluationService : Ghép các mốc có quan trắc và tính sai số theo chỉ số.
EvaluationService -> SimulationEvaluationRepository : deleteBySessionIdIn(...)
SimulationEvaluationRepository --> EvaluationService : Đã xóa đánh giá cũ
EvaluationService -> SimulationEvaluationRepository : insert(rows)
SimulationEvaluationRepository --> EvaluationService : Các dòng đánh giá
EvaluationService -> EvaluationService : summarize(rows, hoursTotal, now)
EvaluationService --> EvaluationService : Tổng hợp chỉ số và độ phủ
EvaluationService -> SimulationSessionRepository : saveEvaluation(...)
SimulationSessionRepository --> EvaluationService : Đã lưu tổng hợp đánh giá
EvaluationService --> SessionController : Chỉ số đánh giá và độ phủ
SessionController --> UI : Chỉ số đánh giá và độ phủ
UI --> U : Hiển thị đánh giá
@enduml
```

**Kết quả:** Giao diện hiển thị kết quả mô phỏng, đường nền, các chỉ số sai số và mức độ phủ của đánh giá.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `MapSimulationMixin` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng MapSimulationMixin; tiếp nhận `_loadResult(token, session)`. |
| `WeatherMapService` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng WeatherMapService; tiếp nhận `getSimulationSeries(id, regionCode)`. |
| `SessionController` | **Control** | API backend — simulation-service | Đối tượng SessionController; tiếp nhận `regionSeries(user, id, regionCode)`. |
| `SessionService` | **Control** | Xử lý backend — simulation-service | Đối tượng SessionService; tiếp nhận `regionSeries(user, id, regionCode)`. |
| `SimulationSessionRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng SimulationSessionRepository; tiếp nhận `findById(id)`. |
| `SimulationResultRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng SimulationResultRepository; tiếp nhận `findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)`. |

**Mục tiêu và điều kiện trên app:** App tải chuỗi kết quả của phiên vừa hoàn tất và hiển thị chỉ số mô phỏng trên bản đồ tại giờ đầu tiên. Phiên app đang theo dõi đã COMPLETED, người dùng được phép đọc phiên và tỉnh được yêu cầu có chuỗi kết quả đầy đủ.

**Kịch bản trên app:**

1. MapSimulationMixin gọi phương thức nội bộ `_loadResult(token, session)`.
2. MapSimulationMixin gọi phương thức `getSimulationSeries(id, regionCode)` của WeatherMapService.
3. WeatherMapService gọi phương thức `regionSeries(user, id, regionCode)` của SessionController.
4. SessionController gọi phương thức `regionSeries(user, id, regionCode)` của SessionService.
5. SessionService gọi phương thức `findById(id)` của SimulationSessionRepository.
6. SimulationSessionRepository trả về cho SessionService: Thông tin phiên COMPLETED.
7. SessionService gọi phương thức `findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)` của SimulationResultRepository.
8. SimulationResultRepository trả về cho SessionService: Giá trị mô phỏng và đường nền.
9. SessionService trả về cho SessionController: Chuỗi mô phỏng và đường nền.
10. SessionController trả về cho WeatherMapService: Chuỗi mô phỏng và đường nền.
11. WeatherMapService trả về cho MapSimulationMixin: Chuỗi mô phỏng và đường nền.
12. MapSimulationMixin trả về cho MapSimulationMixin: Trạng thái kết quả đã cập nhật.
13. Kết quả trên Bản đồ hiển thị cho người dùng: Bản đồ, chỉ số và chênh lệch với đường nền.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Kết quả trên Bản đồ
    participant MapSimulationMixin as «control» MapSimulationMixin
    participant WeatherMapService as «control» WeatherMapService
    participant SessionController as «control» SessionController
    participant SessionService as «control» SessionService
    participant SimulationSessionRepository as «repository» SimulationSessionRepository
    participant SimulationResultRepository as «repository» SimulationResultRepository
    Note over UI,MapSimulationMixin: Tiếp nối phiên đã COMPLETED tại mục 4.6, UI và mixin thuộc màn hình bản đồ.
    MapSimulationMixin->>MapSimulationMixin: _loadResult(token, session)
    MapSimulationMixin->>WeatherMapService: getSimulationSeries(id, regionCode)
    WeatherMapService->>SessionController: regionSeries(user, id, regionCode)
    SessionController->>SessionService: regionSeries(user, id, regionCode)
    SessionService->>SimulationSessionRepository: findById(id)
    SimulationSessionRepository-->>SessionService: Thông tin phiên COMPLETED
    Note over SessionService: Kiểm tra quyền sở hữu/truy cập và tỉnh thuộc phạm vi phiên.
    SessionService->>SimulationResultRepository: findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)
    SimulationResultRepository-->>SessionService: Giá trị mô phỏng và đường nền
    SessionService-->>SessionController: Chuỗi mô phỏng và đường nền
    SessionController-->>WeatherMapService: Chuỗi mô phỏng và đường nền
    WeatherMapService-->>MapSimulationMixin: Chuỗi mô phỏng và đường nền
    MapSimulationMixin-->>MapSimulationMixin: Trạng thái kết quả đã cập nhật
    UI-->>U: Bản đồ, chỉ số và chênh lệch với đường nền
```

**Hình 26b: Biểu đồ tuần tự xem kết quả mô phỏng trên bản đồ trên ứng dụng di động**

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
participant "«boundary»\nKết quả trên Bản đồ" as UI
participant "«control»\nMapSimulationMixin" as MapSimulationMixin
participant "«control»\nWeatherMapService" as WeatherMapService
participant "«control»\nSessionController" as SessionController
participant "«control»\nSessionService" as SessionService
participant "«repository»\nSimulationSessionRepository" as SimulationSessionRepository
participant "«repository»\nSimulationResultRepository" as SimulationResultRepository
note over UI,MapSimulationMixin : Tiếp nối phiên đã COMPLETED tại mục 4.6, UI và mixin thuộc màn hình bản đồ.
MapSimulationMixin -> MapSimulationMixin : _loadResult(token, session)
MapSimulationMixin -> WeatherMapService : getSimulationSeries(id, regionCode)
WeatherMapService -> SessionController : regionSeries(user, id, regionCode)
SessionController -> SessionService : regionSeries(user, id, regionCode)
SessionService -> SimulationSessionRepository : findById(id)
SimulationSessionRepository --> SessionService : Thông tin phiên COMPLETED
note over SessionService : Kiểm tra quyền sở hữu/truy cập và tỉnh thuộc phạm vi phiên.
SessionService -> SimulationResultRepository : findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)
SimulationResultRepository --> SessionService : Giá trị mô phỏng và đường nền
SessionService --> SessionController : Chuỗi mô phỏng và đường nền
SessionController --> WeatherMapService : Chuỗi mô phỏng và đường nền
WeatherMapService --> MapSimulationMixin : Chuỗi mô phỏng và đường nền
MapSimulationMixin --> MapSimulationMixin : Trạng thái kết quả đã cập nhật
UI --> U : Bản đồ, chỉ số và chênh lệch với đường nền
@enduml
```

**Kết quả trên app:** App lưu chuỗi kết quả, chọn giờ đầu tiên và hiển thị chỉ số, chênh lệch với đường nền cùng màu của tỉnh trên bản đồ.

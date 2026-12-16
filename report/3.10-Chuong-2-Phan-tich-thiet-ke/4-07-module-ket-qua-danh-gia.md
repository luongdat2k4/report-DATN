### 4.7. Module xem kết quả và đánh giá sai số của mô phỏng

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.7. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn: Xem kết quả và đánh giá sai số.**

**Điều kiện:** Người dùng có quyền truy cập; phiên COMPLETED đã có kết quả. Có quan trắc phù hợp để đánh giá.

**Các đối tượng chính:** Xem kết quả và đánh giá sai số (web); SessionController; SessionService; EvaluationService.

**Kịch bản:**

1. Người dùng chọn phiên và tỉnh để xem kết quả.
2. Giao diện gọi `SessionController.regionSeries(...)`, controller chuyển tới SessionService.
3. SessionService lấy chuỗi kết quả và dữ liệu nền; giao diện hiển thị dữ liệu đối chiếu.
4. Người dùng chọn Đánh giá; SessionController gọi `EvaluationService.evaluate(user, sessionId)`.
5. EvaluationService tính, lưu và trả độ đo sai số cùng độ phủ quan trắc để hiển thị.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Xem kết quả và đánh giá sai số (web)
    participant SessionController as «control» SessionController
    participant SessionService as «control» SessionService
    participant EvaluationService as «control» EvaluationService
    U->>UI: Chọn phiên và tỉnh cần xem
    activate UI
    UI->>SessionController: regionSeries(user, id, regionCode)
    activate SessionController
    SessionController->>SessionService: regionSeries(user, id, regionCode)
    activate SessionService
    SessionService-->>SessionController: Chuỗi kết quả và đường nền
    deactivate SessionService
    SessionController-->>UI: Chuỗi kết quả và đường nền
    deactivate SessionController
    U->>UI: Chọn Đánh giá
    UI->>SessionController: evaluate(user, id)
    activate SessionController
    SessionController->>EvaluationService: evaluate(user, sessionId)
    activate EvaluationService
    Note over EvaluationService: Ghép quan trắc phù hợp, tính sai số và lưu đánh giá.
    EvaluationService-->>SessionController: Độ đo sai số và độ phủ
    deactivate EvaluationService
    SessionController-->>UI: Đánh giá sai số
    deactivate SessionController
    UI-->>U: Hiển thị kết quả và đánh giá
    deactivate UI
```

**Hình 2.42: Biểu đồ tuần tự xem kết quả và đánh giá sai số trên web**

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
boundary "Xem kết quả và đánh giá sai số (web)" as UI
control "SessionController" as SessionController
control "SessionService" as SessionService
control "EvaluationService" as EvaluationService
U -> UI : Chọn phiên và tỉnh cần xem
activate UI
UI -> SessionController : regionSeries(user, id, regionCode)
activate SessionController
SessionController -> SessionService : regionSeries(user, id, regionCode)
activate SessionService
SessionService --> SessionController : Chuỗi kết quả và đường nền
deactivate SessionService
SessionController --> UI : Chuỗi kết quả và đường nền
deactivate SessionController
U -> UI : Chọn Đánh giá
UI -> SessionController : evaluate(user, id)
activate SessionController
SessionController -> EvaluationService : evaluate(user, sessionId)
activate EvaluationService
note over EvaluationService : Ghép quan trắc phù hợp, tính sai số và lưu đánh giá.
EvaluationService --> SessionController : Độ đo sai số và độ phủ
deactivate EvaluationService
SessionController --> UI : Đánh giá sai số
deactivate SessionController
UI --> U : Hiển thị kết quả và đánh giá
deactivate UI
@enduml
```

**Kết quả:** Giao diện hiển thị kết quả, độ đo sai số và độ phủ dữ liệu.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn: Xem kết quả trên bản đồ.**

**Điều kiện:** Người dùng có quyền truy cập; phiên COMPLETED đã có kết quả.

**Các đối tượng chính:** Xem kết quả trên bản đồ (app); MapSimulationMixin; WeatherMapService; SessionController; SessionService.

**Kịch bản:**

1. App tiếp nhận phiên hoàn tất và gọi `MapSimulationMixin._loadResult(token, session)`.
2. MapSimulationMixin gọi `WeatherMapService.getSimulationSeries(id, regionCode)`.
3. SessionService lấy chuỗi kết quả và dữ liệu nền; giao diện hiển thị dữ liệu đối chiếu.
4. Người dùng xem chỉ số theo giờ và lớp dữ liệu trên bản đồ.
5. App cập nhật bản đồ theo dữ liệu kết quả đã tải.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Xem kết quả trên bản đồ (app)
    participant MapSimulationMixin as «control» MapSimulationMixin
    participant WeatherMapService as «control» WeatherMapService
    participant SessionController as «control» SessionController
    participant SessionService as «control» SessionService
    U->>UI: Xem kết quả sau khi phiên hoàn tất
    activate UI
    Note over MapSimulationMixin: Tiếp nối callback _poll: gọi nội bộ _loadResult(token, session).
    MapSimulationMixin->>WeatherMapService: getSimulationSeries(id, regionCode)
    activate WeatherMapService
    WeatherMapService->>SessionController: regionSeries(user, id, regionCode)
    activate SessionController
    SessionController->>SessionService: regionSeries(user, id, regionCode)
    activate SessionService
    SessionService-->>SessionController: Chuỗi kết quả và đường nền
    deactivate SessionService
    SessionController-->>WeatherMapService: Chuỗi kết quả và đường nền
    deactivate SessionController
    WeatherMapService-->>MapSimulationMixin: Chuỗi kết quả và đường nền
    deactivate WeatherMapService
    Note over UI: Cập nhật dữ liệu kết quả từ MapSimulationMixin.
    UI-->>U: Hiển thị kết quả trên bản đồ
    deactivate UI
```

**Hình 2.43: Biểu đồ tuần tự xem kết quả trên bản đồ trên ứng dụng di động**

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
boundary "Xem kết quả trên bản đồ (app)" as UI
control "MapSimulationMixin" as MapSimulationMixin
control "WeatherMapService" as WeatherMapService
control "SessionController" as SessionController
control "SessionService" as SessionService
U -> UI : Xem kết quả sau khi phiên hoàn tất
activate UI
note over MapSimulationMixin : Tiếp nối callback _poll: gọi nội bộ _loadResult(token, session).
MapSimulationMixin -> WeatherMapService : getSimulationSeries(id, regionCode)
activate WeatherMapService
WeatherMapService -> SessionController : regionSeries(user, id, regionCode)
activate SessionController
SessionController -> SessionService : regionSeries(user, id, regionCode)
activate SessionService
SessionService --> SessionController : Chuỗi kết quả và đường nền
deactivate SessionService
SessionController --> WeatherMapService : Chuỗi kết quả và đường nền
deactivate SessionController
WeatherMapService --> MapSimulationMixin : Chuỗi kết quả và đường nền
deactivate WeatherMapService
note over UI : Cập nhật dữ liệu kết quả từ MapSimulationMixin.
UI --> U : Hiển thị kết quả trên bản đồ
deactivate UI
@enduml
```

**Kết quả:** Kết quả được hiển thị trên bản đồ.

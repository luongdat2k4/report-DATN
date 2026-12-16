### 4.8. Module tra cứu và xuất dữ liệu khí tượng

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.8. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn: Tra cứu và xuất Excel.**

**Điều kiện:** Người dùng có quyền nghiên cứu hoặc quản trị; bộ lọc hợp lệ, có dữ liệu, công việc xuất hoàn tất và tệp còn hiệu lực.

**Các đối tượng chính:** Tra cứu và xuất Excel (web); ObservationController; ExportController.

**Kịch bản:**

1. Người dùng đặt bộ lọc và tra cứu quan trắc; giao diện hiển thị kết quả.
2. Giao diện gọi `ExportController.create(user, request, locale)` khi người dùng chọn Xuất Excel.
3. Hệ thống trả công việc chờ; ExportGenerationService sinh Excel trong nền.
4. Giao diện gọi `ExportController.get(user, id)`; hình chọn lượt nhận COMPLETED.
5. Người dùng chọn tải; hệ thống trả tệp hợp lệ.
6. Trình duyệt tải tệp Excel về máy.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Tra cứu và xuất Excel (web)
    participant ObservationController as «control» ObservationController
    participant ExportController as «control» ExportController
    U->>UI: Đặt bộ lọc và tra cứu
    activate UI
    UI->>ObservationController: list(...)
    activate ObservationController
    ObservationController-->>UI: Dữ liệu quan trắc
    deactivate ObservationController
    U->>UI: Chọn Xuất Excel
    UI->>ExportController: create(user, request, locale)
    activate ExportController
    ExportController-->>UI: Công việc PENDING
    deactivate ExportController
    Note over ExportController: ExportGenerationService sinh Excel trong nền, hình chọn lượt theo dõi nhận COMPLETED.
    UI->>ExportController: get(user, id)
    activate ExportController
    ExportController-->>UI: Công việc COMPLETED
    deactivate ExportController
    U->>UI: Chọn tải tệp
    UI->>ExportController: download(user, id)
    activate ExportController
    ExportController-->>UI: Tệp Excel hợp lệ
    deactivate ExportController
    UI-->>U: Tải tệp Excel về máy
    deactivate UI
```

**Hình 2.44: Biểu đồ tuần tự tra cứu và xuất Excel trên web**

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
boundary "Tra cứu và xuất Excel (web)" as UI
control "ObservationController" as ObservationController
control "ExportController" as ExportController
U -> UI : Đặt bộ lọc và tra cứu
activate UI
UI -> ObservationController : list(...)
activate ObservationController
ObservationController --> UI : Dữ liệu quan trắc
deactivate ObservationController
U -> UI : Chọn Xuất Excel
UI -> ExportController : create(user, request, locale)
activate ExportController
ExportController --> UI : Công việc PENDING
deactivate ExportController
note over ExportController : ExportGenerationService sinh Excel trong nền, hình chọn lượt theo dõi nhận COMPLETED.
UI -> ExportController : get(user, id)
activate ExportController
ExportController --> UI : Công việc COMPLETED
deactivate ExportController
U -> UI : Chọn tải tệp
UI -> ExportController : download(user, id)
activate ExportController
ExportController --> UI : Tệp Excel hợp lệ
deactivate ExportController
UI --> U : Tải tệp Excel về máy
deactivate UI
@enduml
```

**Kết quả:** Người dùng nhận được tệp Excel của dữ liệu đã tra cứu.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn: Tra cứu và xuất Excel.**

**Điều kiện:** Người dùng có quyền nghiên cứu hoặc quản trị; bộ lọc hợp lệ, có dữ liệu, công việc xuất hoàn tất và tệp còn hiệu lực.

**Các đối tượng chính:** Tra cứu và xuất Excel (app); _ObservationsTabState; DataAiService; _ExportsTabState; SharePlus.

**Kịch bản:**

1. Người dùng đặt bộ lọc và tra cứu quan trắc; giao diện hiển thị kết quả.
2. App gọi `DataAiService.createExport(payload)` khi người dùng chọn Xuất Excel.
3. Hệ thống trả công việc chờ; ExportGenerationService sinh Excel trong nền.
4. App lấy danh sách công việc qua `DataAiService.exports(query)`; hình chọn lượt có COMPLETED.
5. Người dùng chọn tải; hệ thống trả tệp hợp lệ.
6. App ghi tệp tạm và mở bảng chia sẻ để lưu hoặc gửi.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Tra cứu và xuất Excel (app)
    participant ObservationsState as «control» _ObservationsTabState
    participant DataAiService as «control» DataAiService
    participant ExportsState as «control» _ExportsTabState
    participant SharePlus as «boundary» SharePlus
    U->>UI: Đặt bộ lọc và tra cứu
    activate UI
    UI->>ObservationsState: _search()
    activate ObservationsState
    ObservationsState->>DataAiService: observations(query)
    activate DataAiService
    DataAiService-->>ObservationsState: Dữ liệu quan trắc
    deactivate DataAiService
    ObservationsState-->>UI: Hoàn tất
    deactivate ObservationsState
    U->>UI: Chọn Xuất Excel
    UI->>ObservationsState: _export()
    activate ObservationsState
    ObservationsState->>DataAiService: createExport(payload)
    activate DataAiService
    DataAiService-->>ObservationsState: Công việc PENDING
    deactivate DataAiService
    ObservationsState-->>UI: Hoàn tất
    deactivate ObservationsState
    Note over DataAiService: Backend sinh Excel trong nền, lượt tải danh sách đang xét nhận COMPLETED.
    ExportsState->>DataAiService: exports(query)
    activate DataAiService
    DataAiService-->>ExportsState: Danh sách có công việc COMPLETED
    deactivate DataAiService
    U->>UI: Chọn tải tệp
    UI->>ExportsState: _download(job)
    activate ExportsState
    ExportsState->>DataAiService: downloadExport(id)
    activate DataAiService
    DataAiService-->>ExportsState: Tệp Excel
    deactivate DataAiService
    Note over DataAiService: Ghi tệp Excel vào thư mục tạm.
    ExportsState->>SharePlus: share(params)
    activate SharePlus
    SharePlus-->>ExportsState: Kết quả chia sẻ
    deactivate SharePlus
    ExportsState-->>UI: Hoàn tất
    deactivate ExportsState
    UI-->>U: Mở bảng chia sẻ tệp Excel
    deactivate UI
```

**Hình 2.45: Biểu đồ tuần tự tra cứu và xuất Excel trên ứng dụng di động**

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
boundary "Tra cứu và xuất Excel (app)" as UI
control "_ObservationsTabState" as ObservationsState
control "DataAiService" as DataAiService
control "_ExportsTabState" as ExportsState
boundary "SharePlus" as SharePlus
U -> UI : Đặt bộ lọc và tra cứu
activate UI
UI -> ObservationsState : _search()
activate ObservationsState
ObservationsState -> DataAiService : observations(query)
activate DataAiService
DataAiService --> ObservationsState : Dữ liệu quan trắc
deactivate DataAiService
ObservationsState --> UI : Hoàn tất
deactivate ObservationsState
U -> UI : Chọn Xuất Excel
UI -> ObservationsState : _export()
activate ObservationsState
ObservationsState -> DataAiService : createExport(payload)
activate DataAiService
DataAiService --> ObservationsState : Công việc PENDING
deactivate DataAiService
ObservationsState --> UI : Hoàn tất
deactivate ObservationsState
note over DataAiService : Backend sinh Excel trong nền, lượt tải danh sách đang xét nhận COMPLETED.
ExportsState -> DataAiService : exports(query)
activate DataAiService
DataAiService --> ExportsState : Danh sách có công việc COMPLETED
deactivate DataAiService
U -> UI : Chọn tải tệp
UI -> ExportsState : _download(job)
activate ExportsState
ExportsState -> DataAiService : downloadExport(id)
activate DataAiService
DataAiService --> ExportsState : Tệp Excel
deactivate DataAiService
note over DataAiService : Ghi tệp Excel vào thư mục tạm.
ExportsState -> SharePlus : share(params)
activate SharePlus
SharePlus --> ExportsState : Kết quả chia sẻ
deactivate SharePlus
ExportsState --> UI : Hoàn tất
deactivate ExportsState
UI --> U : Mở bảng chia sẻ tệp Excel
deactivate UI
@enduml
```

**Kết quả:** Người dùng nhận được tệp Excel của dữ liệu đã tra cứu.

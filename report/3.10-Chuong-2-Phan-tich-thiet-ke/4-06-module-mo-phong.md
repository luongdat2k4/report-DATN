### 4.6. Module tạo và chạy kịch bản mô phỏng thời tiết

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.6 và biểu đồ hoạt động tại mục 3.6.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.6.

**Phạm vi biểu đồ:** Người dùng lưu một kịch bản hợp lệ, chạy mô phỏng và nhận trạng thái COMPLETED để mở phần kết quả.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `ScenarioController` | **Control** | API backend — simulation-service | Đối tượng ScenarioController; tiếp nhận `create(user, request)`, `run(user, id, request)`. |
| `ScenarioService` | **Control** | Xử lý backend — simulation-service | Đối tượng ScenarioService; tiếp nhận `create(user, request)`. |
| `SimulationScenarioRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng SimulationScenarioRepository; tiếp nhận `insert(scenario)`, `findById(scenarioId)`. |
| `SimulationRunService` | **Control** | Xử lý backend — simulation-service | Đối tượng SimulationRunService; tiếp nhận `run(user, scenarioId, request)`. |
| `EngineStatusService` | **Control** | Xử lý backend — simulation-service | Đối tượng EngineStatusService; tiếp nhận `current()`. |
| `AiModelVersionRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng AiModelVersionRepository; tiếp nhận `findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)`. |
| `SimulationSessionRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng SimulationSessionRepository; tiếp nhận `insert(session)`, `findById(sessionId)`, `markRunning(...)`, `markCompleted(...)`, `findById(id)`. |
| `SimulationExecutionService` | **Control** | Xử lý backend — simulation-service | Đối tượng SimulationExecutionService; tiếp nhận `execute(sessionId)`, `buildRequest(session, baseline)`. |
| `BaselineService` | **Control** | Xử lý backend — simulation-service | Đối tượng BaselineService; tiếp nhận `loadBaseline(codes, start, hours)`. |
| `HourlyForecastRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng HourlyForecastRepository; tiếp nhận `findRange(...)`. |
| `AI` | **Lifeline «service»** | Dịch vụ Python FastAPI | Đối tượng ai-engine; tiếp nhận `POST /v1/simulate`. |
| `AiEngineClient` | **Lifeline «client»** | Xử lý backend | Đối tượng AiEngineClient; tiếp nhận `simulate(request)`. |
| `SimulationResultRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng SimulationResultRepository; tiếp nhận `insert(results)`. |
| `SessionController` | **Control** | API backend — simulation-service | Đối tượng SessionController; tiếp nhận `get(user, id)`. |
| `SessionService` | **Control** | Xử lý backend — simulation-service | Đối tượng SessionService; tiếp nhận `get(user, id)`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Mục tiêu và điều kiện:** Người dùng lưu một kịch bản hợp lệ, chạy mô phỏng và nhận trạng thái COMPLETED để mở phần kết quả. Người dùng có quyền RESEARCHER hoặc ADMIN; kịch bản hợp lệ, mô hình SIMULATION đã được nạp, dữ liệu đường nền đầy đủ và hàng đợi tiếp nhận tác vụ.

**Kịch bản trên web:**

1. Người dùng thao tác trên Giao diện mô phỏng trên web: Chọn vùng, thời gian và điều chỉnh tham số.
2. Giao diện mô phỏng trên web gọi phương thức `create(user, request)` của ScenarioController.
3. ScenarioController gọi phương thức `create(user, request)` của ScenarioService.
4. ScenarioService gọi phương thức `insert(scenario)` của SimulationScenarioRepository.
5. SimulationScenarioRepository trả về cho ScenarioService: Kịch bản đã lưu.
6. ScenarioService trả về cho ScenarioController: Kịch bản và mã định danh.
7. ScenarioController trả về cho Giao diện mô phỏng trên web: Kịch bản và mã định danh.
8. Người dùng thao tác trên Giao diện mô phỏng trên web: Chọn Chạy mô phỏng.
9. Giao diện mô phỏng trên web gọi phương thức `run(user, id, request)` của ScenarioController.
10. ScenarioController gọi phương thức `run(user, scenarioId, request)` của SimulationRunService.
11. SimulationRunService gọi phương thức `findById(scenarioId)` của SimulationScenarioRepository.
12. SimulationScenarioRepository trả về cho SimulationRunService: Kịch bản thuộc người dùng.
13. SimulationRunService gọi phương thức `current()` của EngineStatusService.
14. EngineStatusService trả về cho SimulationRunService: Trạng thái engine.
15. SimulationRunService gọi phương thức `findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)` của AiModelVersionRepository.
16. AiModelVersionRepository trả về cho SimulationRunService: Mô hình SIMULATION đang DEPLOYED.
17. SimulationRunService gọi phương thức `insert(session)` của SimulationSessionRepository.
18. SimulationSessionRepository trả về cho SimulationRunService: Phiên QUEUED vừa tạo.
19. SimulationRunService giao tác vụ bất đồng bộ bằng phương thức `execute(sessionId)` của SimulationExecutionService.
20. SimulationRunService trả về cho ScenarioController: Mã phiên và trạng thái QUEUED.
21. ScenarioController trả về cho Giao diện mô phỏng trên web: Mã phiên và trạng thái QUEUED.
22. SimulationExecutionService gọi phương thức `findById(sessionId)` của SimulationSessionRepository.
23. SimulationSessionRepository trả về cho SimulationExecutionService: Thông tin phiên.
24. SimulationExecutionService gọi phương thức `markRunning(...)` của SimulationSessionRepository.
25. SimulationSessionRepository trả về cho SimulationExecutionService: Đã chuyển sang RUNNING.
26. SimulationExecutionService gọi phương thức `loadBaseline(codes, start, hours)` của BaselineService.
27. BaselineService gọi phương thức `findRange(...)` của HourlyForecastRepository.
28. HourlyForecastRepository trả về cho BaselineService: Các điểm đường nền từ dự báo.
29. BaselineService trả về cho SimulationExecutionService: Dữ liệu đường nền.
30. SimulationExecutionService gọi phương thức nội bộ `buildRequest(session, baseline)`.
31. SimulationExecutionService trả về cho SimulationExecutionService: Yêu cầu suy luận.
32. SimulationExecutionService gọi phương thức `simulate(request)` của AiEngineClient.
33. AiEngineClient gửi yêu cầu HTTP `POST /v1/simulate` tới ai-engine.
34. ai-engine trả về cho AiEngineClient: Chuỗi kết quả mô phỏng.
35. AiEngineClient trả về cho SimulationExecutionService: Chuỗi kết quả mô phỏng.
36. SimulationExecutionService gọi phương thức `insert(results)` của SimulationResultRepository.
37. SimulationResultRepository trả về cho SimulationExecutionService: Các kết quả đã lưu.
38. SimulationExecutionService gọi phương thức `markCompleted(...)` của SimulationSessionRepository.
39. SimulationSessionRepository trả về cho SimulationExecutionService: Đã chuyển sang COMPLETED.
40. Giao diện mô phỏng trên web gọi phương thức `get(user, id)` của SessionController.
41. SessionController gọi phương thức `get(user, id)` của SessionService.
42. SessionService gọi phương thức `findById(id)` của SimulationSessionRepository.
43. SimulationSessionRepository trả về cho SessionService: Phiên đã hoàn tất.
44. SessionService trả về cho SessionController: Thông tin phiên COMPLETED.
45. SessionController trả về cho Giao diện mô phỏng trên web: Thông tin phiên COMPLETED.
46. Giao diện mô phỏng trên web hiển thị cho người dùng: Mở kết quả mô phỏng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện mô phỏng trên web
    participant ScenarioController as «control» ScenarioController
    participant ScenarioService as «control» ScenarioService
    participant SimulationScenarioRepository as «repository» SimulationScenarioRepository
    participant SimulationRunService as «control» SimulationRunService
    participant EngineStatusService as «control» EngineStatusService
    participant AiModelVersionRepository as «repository» AiModelVersionRepository
    participant SimulationSessionRepository as «repository» SimulationSessionRepository
    participant SimulationExecutionService as «control» SimulationExecutionService
    participant BaselineService as «control» BaselineService
    participant HourlyForecastRepository as «repository» HourlyForecastRepository
    participant AI as «service» ai-engine
    participant AiEngineClient as «client» AiEngineClient
    participant SimulationResultRepository as «repository» SimulationResultRepository
    participant SessionController as «control» SessionController
    participant SessionService as «control» SessionService
    U->>UI: Chọn vùng, thời gian và điều chỉnh tham số
    UI->>ScenarioController: create(user, request)
    ScenarioController->>ScenarioService: create(user, request)
    Note over ScenarioService: Kiểm tra quyền, vùng và tham số trước khi lưu.
    ScenarioService->>SimulationScenarioRepository: insert(scenario)
    SimulationScenarioRepository-->>ScenarioService: Kịch bản đã lưu
    ScenarioService-->>ScenarioController: Kịch bản và mã định danh
    ScenarioController-->>UI: Kịch bản và mã định danh
    U->>UI: Chọn Chạy mô phỏng
    UI->>ScenarioController: run(user, id, request)
    ScenarioController->>SimulationRunService: run(user, scenarioId, request)
    SimulationRunService->>SimulationScenarioRepository: findById(scenarioId)
    SimulationScenarioRepository-->>SimulationRunService: Kịch bản thuộc người dùng
    SimulationRunService->>EngineStatusService: current()
    EngineStatusService-->>SimulationRunService: Trạng thái engine
    SimulationRunService->>AiModelVersionRepository: findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)
    AiModelVersionRepository-->>SimulationRunService: Mô hình SIMULATION đang DEPLOYED
    SimulationRunService->>SimulationSessionRepository: insert(session)
    SimulationSessionRepository-->>SimulationRunService: Phiên QUEUED vừa tạo
    SimulationRunService-)SimulationExecutionService: execute(sessionId)
    SimulationRunService-->>ScenarioController: Mã phiên và trạng thái QUEUED
    ScenarioController-->>UI: Mã phiên và trạng thái QUEUED
    SimulationExecutionService->>SimulationSessionRepository: findById(sessionId)
    SimulationSessionRepository-->>SimulationExecutionService: Thông tin phiên
    SimulationExecutionService->>SimulationSessionRepository: markRunning(...)
    SimulationSessionRepository-->>SimulationExecutionService: Đã chuyển sang RUNNING
    SimulationExecutionService->>BaselineService: loadBaseline(codes, start, hours)
    BaselineService->>HourlyForecastRepository: findRange(...)
    HourlyForecastRepository-->>BaselineService: Các điểm đường nền từ dự báo
    Note over BaselineService: Luồng đang xét có đủ dữ liệu dự báo, nhánh bù bằng archive/quan trắc được lược bỏ.
    BaselineService-->>SimulationExecutionService: Dữ liệu đường nền
    SimulationExecutionService->>SimulationExecutionService: buildRequest(session, baseline)
    SimulationExecutionService-->>SimulationExecutionService: Yêu cầu suy luận
    SimulationExecutionService->>AiEngineClient: simulate(request)
    AiEngineClient->>AI: POST /v1/simulate
    AI-->>AiEngineClient: Chuỗi kết quả mô phỏng
    AiEngineClient-->>SimulationExecutionService: Chuỗi kết quả mô phỏng
    SimulationExecutionService->>SimulationResultRepository: insert(results)
    SimulationResultRepository-->>SimulationExecutionService: Các kết quả đã lưu
    SimulationExecutionService->>SimulationSessionRepository: markCompleted(...)
    SimulationSessionRepository-->>SimulationExecutionService: Đã chuyển sang COMPLETED
    UI->>SessionController: get(user, id)
    SessionController->>SessionService: get(user, id)
    SessionService->>SimulationSessionRepository: findById(id)
    SimulationSessionRepository-->>SessionService: Phiên đã hoàn tất
    SessionService-->>SessionController: Thông tin phiên COMPLETED
    SessionController-->>UI: Thông tin phiên COMPLETED
    Note over UI,SimulationExecutionService: Tác vụ chạy nền, minh họa lượt theo dõi nhận COMPLETED, không phải tác vụ hoàn tất trước khi trả mã phiên.
    UI-->>U: Mở kết quả mô phỏng
```

**Hình 25a: Biểu đồ tuần tự tạo và chạy kịch bản mô phỏng trên web**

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
participant "«boundary»\nGiao diện mô phỏng trên web" as UI
participant "«control»\nScenarioController" as ScenarioController
participant "«control»\nScenarioService" as ScenarioService
participant "«repository»\nSimulationScenarioRepository" as SimulationScenarioRepository
participant "«control»\nSimulationRunService" as SimulationRunService
participant "«control»\nEngineStatusService" as EngineStatusService
participant "«repository»\nAiModelVersionRepository" as AiModelVersionRepository
participant "«repository»\nSimulationSessionRepository" as SimulationSessionRepository
participant "«control»\nSimulationExecutionService" as SimulationExecutionService
participant "«control»\nBaselineService" as BaselineService
participant "«repository»\nHourlyForecastRepository" as HourlyForecastRepository
participant "«service»\nai-engine" as AI
participant "«client»\nAiEngineClient" as AiEngineClient
participant "«repository»\nSimulationResultRepository" as SimulationResultRepository
participant "«control»\nSessionController" as SessionController
participant "«control»\nSessionService" as SessionService
U -> UI : Chọn vùng, thời gian và điều chỉnh tham số
UI -> ScenarioController : create(user, request)
ScenarioController -> ScenarioService : create(user, request)
note over ScenarioService : Kiểm tra quyền, vùng và tham số trước khi lưu.
ScenarioService -> SimulationScenarioRepository : insert(scenario)
SimulationScenarioRepository --> ScenarioService : Kịch bản đã lưu
ScenarioService --> ScenarioController : Kịch bản và mã định danh
ScenarioController --> UI : Kịch bản và mã định danh
U -> UI : Chọn Chạy mô phỏng
UI -> ScenarioController : run(user, id, request)
ScenarioController -> SimulationRunService : run(user, scenarioId, request)
SimulationRunService -> SimulationScenarioRepository : findById(scenarioId)
SimulationScenarioRepository --> SimulationRunService : Kịch bản thuộc người dùng
SimulationRunService -> EngineStatusService : current()
EngineStatusService --> SimulationRunService : Trạng thái engine
SimulationRunService -> AiModelVersionRepository : findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)
AiModelVersionRepository --> SimulationRunService : Mô hình SIMULATION đang DEPLOYED
SimulationRunService -> SimulationSessionRepository : insert(session)
SimulationSessionRepository --> SimulationRunService : Phiên QUEUED vừa tạo
SimulationRunService ->> SimulationExecutionService : execute(sessionId)
SimulationRunService --> ScenarioController : Mã phiên và trạng thái QUEUED
ScenarioController --> UI : Mã phiên và trạng thái QUEUED
SimulationExecutionService -> SimulationSessionRepository : findById(sessionId)
SimulationSessionRepository --> SimulationExecutionService : Thông tin phiên
SimulationExecutionService -> SimulationSessionRepository : markRunning(...)
SimulationSessionRepository --> SimulationExecutionService : Đã chuyển sang RUNNING
SimulationExecutionService -> BaselineService : loadBaseline(codes, start, hours)
BaselineService -> HourlyForecastRepository : findRange(...)
HourlyForecastRepository --> BaselineService : Các điểm đường nền từ dự báo
note over BaselineService : Luồng đang xét có đủ dữ liệu dự báo, nhánh bù bằng archive/quan trắc được lược bỏ.
BaselineService --> SimulationExecutionService : Dữ liệu đường nền
SimulationExecutionService -> SimulationExecutionService : buildRequest(session, baseline)
SimulationExecutionService --> SimulationExecutionService : Yêu cầu suy luận
SimulationExecutionService -> AiEngineClient : simulate(request)
AiEngineClient -> AI : POST /v1/simulate
AI --> AiEngineClient : Chuỗi kết quả mô phỏng
AiEngineClient --> SimulationExecutionService : Chuỗi kết quả mô phỏng
SimulationExecutionService -> SimulationResultRepository : insert(results)
SimulationResultRepository --> SimulationExecutionService : Các kết quả đã lưu
SimulationExecutionService -> SimulationSessionRepository : markCompleted(...)
SimulationSessionRepository --> SimulationExecutionService : Đã chuyển sang COMPLETED
UI -> SessionController : get(user, id)
SessionController -> SessionService : get(user, id)
SessionService -> SimulationSessionRepository : findById(id)
SimulationSessionRepository --> SessionService : Phiên đã hoàn tất
SessionService --> SessionController : Thông tin phiên COMPLETED
SessionController --> UI : Thông tin phiên COMPLETED
note over UI,SimulationExecutionService : Tác vụ chạy nền, minh họa lượt theo dõi nhận COMPLETED, không phải tác vụ hoàn tất trước khi trả mã phiên.
UI --> U : Mở kết quả mô phỏng
@enduml
```

**Kết quả:** Kịch bản được lưu, phiên mô phỏng hoàn tất ở trạng thái COMPLETED và giao diện mở phần kết quả.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `MapSimulationMixin` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng MapSimulationMixin; tiếp nhận `startSimulationEdit()`, `startSimulation()`. |
| `WeatherMapService` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng WeatherMapService; tiếp nhận `getSimulationParams()`, `getSimulationAvailability()`, `createSimulationScenario(...)`, `runSimulationScenario(scenarioId)`, `getSimulationSession(id)`. |
| `SimulationController` | **Control** | API backend — simulation-service | Đối tượng SimulationController; tiếp nhận `params()`, `availability(modelVersionId)`. |
| `SimulationCatalogService` | **Control** | Xử lý backend — simulation-service | Đối tượng SimulationCatalogService; tiếp nhận `params()`. |
| `SimulationRunService` | **Control** | Xử lý backend — simulation-service | Đối tượng SimulationRunService; tiếp nhận `availability(modelVersionId)`, `run(user, scenarioId, request)`. |
| `EngineStatusService` | **Control** | Xử lý backend — simulation-service | Đối tượng EngineStatusService; tiếp nhận `current()`. |
| `AiModelVersionRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng AiModelVersionRepository; tiếp nhận `findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)`. |
| `ScenarioController` | **Control** | API backend — simulation-service | Đối tượng ScenarioController; tiếp nhận `create(user, request)`, `run(user, id, request)`. |
| `ScenarioService` | **Control** | Xử lý backend — simulation-service | Đối tượng ScenarioService; tiếp nhận `create(user, request)`. |
| `SimulationScenarioRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng SimulationScenarioRepository; tiếp nhận `insert(scenario)`, `findById(scenarioId)`. |
| `SimulationSessionRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng SimulationSessionRepository; tiếp nhận `insert(session)`, `findById(sessionId)`, `markRunning(...)`, `markCompleted(...)`, `findById(id)`. |
| `SimulationExecutionService` | **Control** | Xử lý backend — simulation-service | Đối tượng SimulationExecutionService; tiếp nhận `execute(sessionId)`, `buildRequest(session, baseline)`. |
| `BaselineService` | **Control** | Xử lý backend — simulation-service | Đối tượng BaselineService; tiếp nhận `loadBaseline(codes, start, hours)`. |
| `HourlyForecastRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng HourlyForecastRepository; tiếp nhận `findRange(...)`. |
| `AI` | **Lifeline «service»** | Dịch vụ Python FastAPI | Đối tượng ai-engine; tiếp nhận `POST /v1/simulate`. |
| `AiEngineClient` | **Lifeline «client»** | Xử lý backend | Đối tượng AiEngineClient; tiếp nhận `simulate(request)`. |
| `SimulationResultRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng SimulationResultRepository; tiếp nhận `insert(results)`. |
| `SessionController` | **Control** | API backend — simulation-service | Đối tượng SessionController; tiếp nhận `get(user, id)`. |
| `SessionService` | **Control** | Xử lý backend — simulation-service | Đối tượng SessionService; tiếp nhận `get(user, id)`. |

**Mục tiêu và điều kiện trên app:** Người dùng chỉnh tham số cho một tỉnh trên bản đồ, bắt đầu mô phỏng và chuyển sang bước tải kết quả khi phiên hoàn tất. Tài khoản có quyền mô phỏng; app xác định được tỉnh và dữ liệu gốc, bộ điều chỉnh hợp lệ, mô hình sẵn sàng và hàng đợi tiếp nhận tác vụ. Kịch bản được tạo mới cho bộ tham số đang chỉnh.

**Kịch bản trên app:**

1. Người dùng thao tác trên Bản đồ / bảng mô phỏng: Chọn khu vực và Mô phỏng.
2. Bản đồ / bảng mô phỏng gọi phương thức `startSimulationEdit()` của MapSimulationMixin.
3. MapSimulationMixin gọi phương thức `getSimulationParams()` của WeatherMapService.
4. WeatherMapService gọi phương thức `params()` của SimulationController.
5. SimulationController gọi phương thức `params()` của SimulationCatalogService.
6. SimulationCatalogService trả về cho SimulationController: Danh mục tham số.
7. SimulationController trả về cho WeatherMapService: Danh mục tham số.
8. WeatherMapService trả về cho MapSimulationMixin: Danh mục tham số.
9. MapSimulationMixin gọi phương thức `getSimulationAvailability()` của WeatherMapService.
10. WeatherMapService gọi phương thức `availability(modelVersionId)` của SimulationController.
11. SimulationController gọi phương thức `availability(modelVersionId)` của SimulationRunService.
12. SimulationRunService gọi phương thức `current()` của EngineStatusService.
13. EngineStatusService trả về cho SimulationRunService: Trạng thái engine.
14. SimulationRunService gọi phương thức `findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)` của AiModelVersionRepository.
15. AiModelVersionRepository trả về cho SimulationRunService: Mô hình SIMULATION đang DEPLOYED.
16. SimulationRunService trả về cho SimulationController: Khả năng chạy mô phỏng.
17. SimulationController trả về cho WeatherMapService: Khả năng chạy mô phỏng.
18. WeatherMapService trả về cho MapSimulationMixin: Khả năng chạy mô phỏng.
19. MapSimulationMixin trả về cho Bản đồ / bảng mô phỏng: Giới hạn và khả năng chạy.
20. Người dùng thao tác trên Bản đồ / bảng mô phỏng: Điều chỉnh tham số rồi chọn Bắt đầu.
21. Bản đồ / bảng mô phỏng gọi phương thức `startSimulation()` của MapSimulationMixin.
22. MapSimulationMixin gọi phương thức `getSimulationAvailability()` của WeatherMapService.
23. WeatherMapService gọi phương thức `availability(modelVersionId)` của SimulationController.
24. SimulationController gọi phương thức `availability(modelVersionId)` của SimulationRunService.
25. SimulationRunService gọi phương thức `current()` của EngineStatusService.
26. EngineStatusService trả về cho SimulationRunService: Trạng thái engine.
27. SimulationRunService gọi phương thức `findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)` của AiModelVersionRepository.
28. AiModelVersionRepository trả về cho SimulationRunService: Mô hình SIMULATION đang DEPLOYED.
29. SimulationRunService trả về cho SimulationController: Khả năng chạy mô phỏng.
30. SimulationController trả về cho WeatherMapService: Khả năng chạy mô phỏng.
31. WeatherMapService trả về cho MapSimulationMixin: Khả năng chạy mô phỏng.
32. MapSimulationMixin gọi phương thức `createSimulationScenario(...)` của WeatherMapService.
33. WeatherMapService gọi phương thức `create(user, request)` của ScenarioController.
34. ScenarioController gọi phương thức `create(user, request)` của ScenarioService.
35. ScenarioService gọi phương thức `insert(scenario)` của SimulationScenarioRepository.
36. SimulationScenarioRepository trả về cho ScenarioService: Kịch bản đã lưu.
37. ScenarioService trả về cho ScenarioController: Kịch bản và mã định danh.
38. ScenarioController trả về cho WeatherMapService: Kịch bản và mã định danh.
39. WeatherMapService trả về cho MapSimulationMixin: Kịch bản và mã định danh.
40. MapSimulationMixin gọi phương thức `runSimulationScenario(scenarioId)` của WeatherMapService.
41. WeatherMapService gọi phương thức `run(user, id, request)` của ScenarioController.
42. ScenarioController gọi phương thức `run(user, scenarioId, request)` của SimulationRunService.
43. SimulationRunService gọi phương thức `findById(scenarioId)` của SimulationScenarioRepository.
44. SimulationScenarioRepository trả về cho SimulationRunService: Kịch bản thuộc người dùng.
45. SimulationRunService gọi phương thức `current()` của EngineStatusService.
46. EngineStatusService trả về cho SimulationRunService: Trạng thái engine.
47. SimulationRunService gọi phương thức `findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)` của AiModelVersionRepository.
48. AiModelVersionRepository trả về cho SimulationRunService: Mô hình SIMULATION đang DEPLOYED.
49. SimulationRunService gọi phương thức `insert(session)` của SimulationSessionRepository.
50. SimulationSessionRepository trả về cho SimulationRunService: Phiên QUEUED vừa tạo.
51. SimulationRunService giao tác vụ bất đồng bộ bằng phương thức `execute(sessionId)` của SimulationExecutionService.
52. SimulationRunService trả về cho ScenarioController: Mã phiên và trạng thái QUEUED.
53. ScenarioController trả về cho WeatherMapService: Mã phiên và trạng thái QUEUED.
54. WeatherMapService trả về cho MapSimulationMixin: Mã phiên và trạng thái QUEUED.
55. MapSimulationMixin trả về cho Bản đồ / bảng mô phỏng: Phiên đã tiếp nhận, hiển thị tiến độ.
56. SimulationExecutionService gọi phương thức `findById(sessionId)` của SimulationSessionRepository.
57. SimulationSessionRepository trả về cho SimulationExecutionService: Thông tin phiên.
58. SimulationExecutionService gọi phương thức `markRunning(...)` của SimulationSessionRepository.
59. SimulationSessionRepository trả về cho SimulationExecutionService: Đã chuyển sang RUNNING.
60. SimulationExecutionService gọi phương thức `loadBaseline(codes, start, hours)` của BaselineService.
61. BaselineService gọi phương thức `findRange(...)` của HourlyForecastRepository.
62. HourlyForecastRepository trả về cho BaselineService: Các điểm đường nền từ dự báo.
63. BaselineService trả về cho SimulationExecutionService: Dữ liệu đường nền.
64. SimulationExecutionService gọi phương thức nội bộ `buildRequest(session, baseline)`.
65. SimulationExecutionService trả về cho SimulationExecutionService: Yêu cầu suy luận.
66. SimulationExecutionService gọi phương thức `simulate(request)` của AiEngineClient.
67. AiEngineClient gửi yêu cầu HTTP `POST /v1/simulate` tới ai-engine.
68. ai-engine trả về cho AiEngineClient: Chuỗi kết quả mô phỏng.
69. AiEngineClient trả về cho SimulationExecutionService: Chuỗi kết quả mô phỏng.
70. SimulationExecutionService gọi phương thức `insert(results)` của SimulationResultRepository.
71. SimulationResultRepository trả về cho SimulationExecutionService: Các kết quả đã lưu.
72. SimulationExecutionService gọi phương thức `markCompleted(...)` của SimulationSessionRepository.
73. SimulationSessionRepository trả về cho SimulationExecutionService: Đã chuyển sang COMPLETED.
74. MapSimulationMixin gọi phương thức `getSimulationSession(id)` của WeatherMapService.
75. WeatherMapService gọi phương thức `get(user, id)` của SessionController.
76. SessionController gọi phương thức `get(user, id)` của SessionService.
77. SessionService gọi phương thức `findById(id)` của SimulationSessionRepository.
78. SimulationSessionRepository trả về cho SessionService: Phiên đã hoàn tất.
79. SessionService trả về cho SessionController: Thông tin phiên COMPLETED.
80. SessionController trả về cho WeatherMapService: Thông tin phiên COMPLETED.
81. WeatherMapService trả về cho MapSimulationMixin: Thông tin phiên COMPLETED.
82. Bản đồ / bảng mô phỏng hiển thị cho người dùng: Trạng thái mô phỏng hoàn tất.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền mô phỏng trên app
    participant UI as «boundary» Bản đồ / bảng mô phỏng
    participant MapSimulationMixin as «control» MapSimulationMixin
    participant WeatherMapService as «control» WeatherMapService
    participant SimulationController as «control» SimulationController
    participant SimulationCatalogService as «control» SimulationCatalogService
    participant SimulationRunService as «control» SimulationRunService
    participant EngineStatusService as «control» EngineStatusService
    participant AiModelVersionRepository as «repository» AiModelVersionRepository
    participant ScenarioController as «control» ScenarioController
    participant ScenarioService as «control» ScenarioService
    participant SimulationScenarioRepository as «repository» SimulationScenarioRepository
    participant SimulationSessionRepository as «repository» SimulationSessionRepository
    participant SimulationExecutionService as «control» SimulationExecutionService
    participant BaselineService as «control» BaselineService
    participant HourlyForecastRepository as «repository» HourlyForecastRepository
    participant AI as «service» ai-engine
    participant AiEngineClient as «client» AiEngineClient
    participant SimulationResultRepository as «repository» SimulationResultRepository
    participant SessionController as «control» SessionController
    participant SessionService as «control» SessionService
    U->>UI: Chọn khu vực và Mô phỏng
    UI->>MapSimulationMixin: startSimulationEdit()
    MapSimulationMixin->>WeatherMapService: getSimulationParams()
    WeatherMapService->>SimulationController: params()
    SimulationController->>SimulationCatalogService: params()
    SimulationCatalogService-->>SimulationController: Danh mục tham số
    SimulationController-->>WeatherMapService: Danh mục tham số
    WeatherMapService-->>MapSimulationMixin: Danh mục tham số
    MapSimulationMixin->>WeatherMapService: getSimulationAvailability()
    WeatherMapService->>SimulationController: availability(modelVersionId)
    SimulationController->>SimulationRunService: availability(modelVersionId)
    SimulationRunService->>EngineStatusService: current()
    EngineStatusService-->>SimulationRunService: Trạng thái engine
    SimulationRunService->>AiModelVersionRepository: findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)
    AiModelVersionRepository-->>SimulationRunService: Mô hình SIMULATION đang DEPLOYED
    SimulationRunService-->>SimulationController: Khả năng chạy mô phỏng
    SimulationController-->>WeatherMapService: Khả năng chạy mô phỏng
    WeatherMapService-->>MapSimulationMixin: Khả năng chạy mô phỏng
    MapSimulationMixin-->>UI: Giới hạn và khả năng chạy
    U->>UI: Điều chỉnh tham số rồi chọn Bắt đầu
    UI->>MapSimulationMixin: startSimulation()
    MapSimulationMixin->>WeatherMapService: getSimulationAvailability()
    WeatherMapService->>SimulationController: availability(modelVersionId)
    SimulationController->>SimulationRunService: availability(modelVersionId)
    SimulationRunService->>EngineStatusService: current()
    EngineStatusService-->>SimulationRunService: Trạng thái engine
    SimulationRunService->>AiModelVersionRepository: findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)
    AiModelVersionRepository-->>SimulationRunService: Mô hình SIMULATION đang DEPLOYED
    SimulationRunService-->>SimulationController: Khả năng chạy mô phỏng
    SimulationController-->>WeatherMapService: Khả năng chạy mô phỏng
    WeatherMapService-->>MapSimulationMixin: Khả năng chạy mô phỏng
    MapSimulationMixin->>WeatherMapService: createSimulationScenario(...)
    WeatherMapService->>ScenarioController: create(user, request)
    ScenarioController->>ScenarioService: create(user, request)
    Note over ScenarioService: Kiểm tra quyền, vùng và tham số trước khi lưu.
    ScenarioService->>SimulationScenarioRepository: insert(scenario)
    SimulationScenarioRepository-->>ScenarioService: Kịch bản đã lưu
    ScenarioService-->>ScenarioController: Kịch bản và mã định danh
    ScenarioController-->>WeatherMapService: Kịch bản và mã định danh
    WeatherMapService-->>MapSimulationMixin: Kịch bản và mã định danh
    MapSimulationMixin->>WeatherMapService: runSimulationScenario(scenarioId)
    WeatherMapService->>ScenarioController: run(user, id, request)
    ScenarioController->>SimulationRunService: run(user, scenarioId, request)
    SimulationRunService->>SimulationScenarioRepository: findById(scenarioId)
    SimulationScenarioRepository-->>SimulationRunService: Kịch bản thuộc người dùng
    SimulationRunService->>EngineStatusService: current()
    EngineStatusService-->>SimulationRunService: Trạng thái engine
    SimulationRunService->>AiModelVersionRepository: findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)
    AiModelVersionRepository-->>SimulationRunService: Mô hình SIMULATION đang DEPLOYED
    SimulationRunService->>SimulationSessionRepository: insert(session)
    SimulationSessionRepository-->>SimulationRunService: Phiên QUEUED vừa tạo
    SimulationRunService-)SimulationExecutionService: execute(sessionId)
    SimulationRunService-->>ScenarioController: Mã phiên và trạng thái QUEUED
    ScenarioController-->>WeatherMapService: Mã phiên và trạng thái QUEUED
    WeatherMapService-->>MapSimulationMixin: Mã phiên và trạng thái QUEUED
    MapSimulationMixin-->>UI: Phiên đã tiếp nhận, hiển thị tiến độ
    SimulationExecutionService->>SimulationSessionRepository: findById(sessionId)
    SimulationSessionRepository-->>SimulationExecutionService: Thông tin phiên
    SimulationExecutionService->>SimulationSessionRepository: markRunning(...)
    SimulationSessionRepository-->>SimulationExecutionService: Đã chuyển sang RUNNING
    SimulationExecutionService->>BaselineService: loadBaseline(codes, start, hours)
    BaselineService->>HourlyForecastRepository: findRange(...)
    HourlyForecastRepository-->>BaselineService: Các điểm đường nền từ dự báo
    Note over BaselineService: Luồng đang xét có đủ dữ liệu dự báo, nhánh bù bằng archive/quan trắc được lược bỏ.
    BaselineService-->>SimulationExecutionService: Dữ liệu đường nền
    SimulationExecutionService->>SimulationExecutionService: buildRequest(session, baseline)
    SimulationExecutionService-->>SimulationExecutionService: Yêu cầu suy luận
    SimulationExecutionService->>AiEngineClient: simulate(request)
    AiEngineClient->>AI: POST /v1/simulate
    AI-->>AiEngineClient: Chuỗi kết quả mô phỏng
    AiEngineClient-->>SimulationExecutionService: Chuỗi kết quả mô phỏng
    SimulationExecutionService->>SimulationResultRepository: insert(results)
    SimulationResultRepository-->>SimulationExecutionService: Các kết quả đã lưu
    SimulationExecutionService->>SimulationSessionRepository: markCompleted(...)
    SimulationSessionRepository-->>SimulationExecutionService: Đã chuyển sang COMPLETED
    MapSimulationMixin->>WeatherMapService: getSimulationSession(id)
    WeatherMapService->>SessionController: get(user, id)
    SessionController->>SessionService: get(user, id)
    SessionService->>SimulationSessionRepository: findById(id)
    SimulationSessionRepository-->>SessionService: Phiên đã hoàn tất
    SessionService-->>SessionController: Thông tin phiên COMPLETED
    SessionController-->>WeatherMapService: Thông tin phiên COMPLETED
    WeatherMapService-->>MapSimulationMixin: Thông tin phiên COMPLETED
    Note over MapSimulationMixin,SimulationExecutionService: Tác vụ chạy nền, minh họa lượt theo dõi nhận COMPLETED, không phải tác vụ hoàn tất trước khi trả mã phiên.
    Note over MapSimulationMixin: Tiếp tục tải kết quả bằng _loadResult(token, session), trình bày ở mục 4.7.
    UI-->>U: Trạng thái mô phỏng hoàn tất
```

**Hình 25b: Biểu đồ tuần tự tạo và chạy kịch bản mô phỏng trên ứng dụng di động**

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
actor "Người dùng có quyền mô phỏng trên app" as U
participant "«boundary»\nBản đồ / bảng mô phỏng" as UI
participant "«control»\nMapSimulationMixin" as MapSimulationMixin
participant "«control»\nWeatherMapService" as WeatherMapService
participant "«control»\nSimulationController" as SimulationController
participant "«control»\nSimulationCatalogService" as SimulationCatalogService
participant "«control»\nSimulationRunService" as SimulationRunService
participant "«control»\nEngineStatusService" as EngineStatusService
participant "«repository»\nAiModelVersionRepository" as AiModelVersionRepository
participant "«control»\nScenarioController" as ScenarioController
participant "«control»\nScenarioService" as ScenarioService
participant "«repository»\nSimulationScenarioRepository" as SimulationScenarioRepository
participant "«repository»\nSimulationSessionRepository" as SimulationSessionRepository
participant "«control»\nSimulationExecutionService" as SimulationExecutionService
participant "«control»\nBaselineService" as BaselineService
participant "«repository»\nHourlyForecastRepository" as HourlyForecastRepository
participant "«service»\nai-engine" as AI
participant "«client»\nAiEngineClient" as AiEngineClient
participant "«repository»\nSimulationResultRepository" as SimulationResultRepository
participant "«control»\nSessionController" as SessionController
participant "«control»\nSessionService" as SessionService
U -> UI : Chọn khu vực và Mô phỏng
UI -> MapSimulationMixin : startSimulationEdit()
MapSimulationMixin -> WeatherMapService : getSimulationParams()
WeatherMapService -> SimulationController : params()
SimulationController -> SimulationCatalogService : params()
SimulationCatalogService --> SimulationController : Danh mục tham số
SimulationController --> WeatherMapService : Danh mục tham số
WeatherMapService --> MapSimulationMixin : Danh mục tham số
MapSimulationMixin -> WeatherMapService : getSimulationAvailability()
WeatherMapService -> SimulationController : availability(modelVersionId)
SimulationController -> SimulationRunService : availability(modelVersionId)
SimulationRunService -> EngineStatusService : current()
EngineStatusService --> SimulationRunService : Trạng thái engine
SimulationRunService -> AiModelVersionRepository : findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)
AiModelVersionRepository --> SimulationRunService : Mô hình SIMULATION đang DEPLOYED
SimulationRunService --> SimulationController : Khả năng chạy mô phỏng
SimulationController --> WeatherMapService : Khả năng chạy mô phỏng
WeatherMapService --> MapSimulationMixin : Khả năng chạy mô phỏng
MapSimulationMixin --> UI : Giới hạn và khả năng chạy
U -> UI : Điều chỉnh tham số rồi chọn Bắt đầu
UI -> MapSimulationMixin : startSimulation()
MapSimulationMixin -> WeatherMapService : getSimulationAvailability()
WeatherMapService -> SimulationController : availability(modelVersionId)
SimulationController -> SimulationRunService : availability(modelVersionId)
SimulationRunService -> EngineStatusService : current()
EngineStatusService --> SimulationRunService : Trạng thái engine
SimulationRunService -> AiModelVersionRepository : findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)
AiModelVersionRepository --> SimulationRunService : Mô hình SIMULATION đang DEPLOYED
SimulationRunService --> SimulationController : Khả năng chạy mô phỏng
SimulationController --> WeatherMapService : Khả năng chạy mô phỏng
WeatherMapService --> MapSimulationMixin : Khả năng chạy mô phỏng
MapSimulationMixin -> WeatherMapService : createSimulationScenario(...)
WeatherMapService -> ScenarioController : create(user, request)
ScenarioController -> ScenarioService : create(user, request)
note over ScenarioService : Kiểm tra quyền, vùng và tham số trước khi lưu.
ScenarioService -> SimulationScenarioRepository : insert(scenario)
SimulationScenarioRepository --> ScenarioService : Kịch bản đã lưu
ScenarioService --> ScenarioController : Kịch bản và mã định danh
ScenarioController --> WeatherMapService : Kịch bản và mã định danh
WeatherMapService --> MapSimulationMixin : Kịch bản và mã định danh
MapSimulationMixin -> WeatherMapService : runSimulationScenario(scenarioId)
WeatherMapService -> ScenarioController : run(user, id, request)
ScenarioController -> SimulationRunService : run(user, scenarioId, request)
SimulationRunService -> SimulationScenarioRepository : findById(scenarioId)
SimulationScenarioRepository --> SimulationRunService : Kịch bản thuộc người dùng
SimulationRunService -> EngineStatusService : current()
EngineStatusService --> SimulationRunService : Trạng thái engine
SimulationRunService -> AiModelVersionRepository : findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)
AiModelVersionRepository --> SimulationRunService : Mô hình SIMULATION đang DEPLOYED
SimulationRunService -> SimulationSessionRepository : insert(session)
SimulationSessionRepository --> SimulationRunService : Phiên QUEUED vừa tạo
SimulationRunService ->> SimulationExecutionService : execute(sessionId)
SimulationRunService --> ScenarioController : Mã phiên và trạng thái QUEUED
ScenarioController --> WeatherMapService : Mã phiên và trạng thái QUEUED
WeatherMapService --> MapSimulationMixin : Mã phiên và trạng thái QUEUED
MapSimulationMixin --> UI : Phiên đã tiếp nhận, hiển thị tiến độ
SimulationExecutionService -> SimulationSessionRepository : findById(sessionId)
SimulationSessionRepository --> SimulationExecutionService : Thông tin phiên
SimulationExecutionService -> SimulationSessionRepository : markRunning(...)
SimulationSessionRepository --> SimulationExecutionService : Đã chuyển sang RUNNING
SimulationExecutionService -> BaselineService : loadBaseline(codes, start, hours)
BaselineService -> HourlyForecastRepository : findRange(...)
HourlyForecastRepository --> BaselineService : Các điểm đường nền từ dự báo
note over BaselineService : Luồng đang xét có đủ dữ liệu dự báo, nhánh bù bằng archive/quan trắc được lược bỏ.
BaselineService --> SimulationExecutionService : Dữ liệu đường nền
SimulationExecutionService -> SimulationExecutionService : buildRequest(session, baseline)
SimulationExecutionService --> SimulationExecutionService : Yêu cầu suy luận
SimulationExecutionService -> AiEngineClient : simulate(request)
AiEngineClient -> AI : POST /v1/simulate
AI --> AiEngineClient : Chuỗi kết quả mô phỏng
AiEngineClient --> SimulationExecutionService : Chuỗi kết quả mô phỏng
SimulationExecutionService -> SimulationResultRepository : insert(results)
SimulationResultRepository --> SimulationExecutionService : Các kết quả đã lưu
SimulationExecutionService -> SimulationSessionRepository : markCompleted(...)
SimulationSessionRepository --> SimulationExecutionService : Đã chuyển sang COMPLETED
MapSimulationMixin -> WeatherMapService : getSimulationSession(id)
WeatherMapService -> SessionController : get(user, id)
SessionController -> SessionService : get(user, id)
SessionService -> SimulationSessionRepository : findById(id)
SimulationSessionRepository --> SessionService : Phiên đã hoàn tất
SessionService --> SessionController : Thông tin phiên COMPLETED
SessionController --> WeatherMapService : Thông tin phiên COMPLETED
WeatherMapService --> MapSimulationMixin : Thông tin phiên COMPLETED
note over MapSimulationMixin,SimulationExecutionService : Tác vụ chạy nền, minh họa lượt theo dõi nhận COMPLETED, không phải tác vụ hoàn tất trước khi trả mã phiên.
note over MapSimulationMixin : Tiếp tục tải kết quả bằng _loadResult(token, session), trình bày ở mục 4.7.
UI --> U : Trạng thái mô phỏng hoàn tất
@enduml
```

**Kết quả trên app:** App tạo kịch bản theo tỉnh trong 24 giờ, nhận phiên COMPLETED và bắt đầu tải chuỗi kết quả mô phỏng của phiên.

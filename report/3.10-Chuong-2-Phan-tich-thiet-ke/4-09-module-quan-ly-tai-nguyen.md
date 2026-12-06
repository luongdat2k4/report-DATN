### 4.9. Module quản lý nguồn dữ liệu và phiên bản mô hình AI

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.9 và biểu đồ hoạt động tại mục 3.9.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.9.

**Phạm vi biểu đồ:** Quản trị viên triển khai một phiên bản mô hình SIMULATION và kiểm tra ai-engine đã nạp đúng phiên bản.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `ModelVersionController` | **Control** | API backend — simulation-service | Đối tượng ModelVersionController; tiếp nhận `list(purpose, status)`, `updateStatus(id, request)`, `engine()`. |
| `ModelVersionService` | **Control** | Xử lý backend — simulation-service | Đối tượng ModelVersionService; tiếp nhận `list(purpose, status)`, `updateStatus(id, status)`, `engineStatus()`. |
| `AiModelVersionRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng AiModelVersionRepository; tiếp nhận `search(purpose, status)`, `findById(id)`, `save(model)`, `retireDeployed(...)`. |
| `AI` | **Lifeline «service»** | Dịch vụ Python FastAPI | Đối tượng ai-engine; tiếp nhận `POST /v1/models/reload`, `GET /health`. |
| `AiEngineClient` | **Lifeline «client»** | Xử lý backend | Đối tượng AiEngineClient; tiếp nhận `reloadModels()`, `health()`. |
| `EngineStatusService` | **Control** | Xử lý backend — simulation-service | Đối tượng EngineStatusService; tiếp nhận `invalidate()`, `current()`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Mục tiêu và điều kiện:** Quản trị viên triển khai một phiên bản mô hình SIMULATION và kiểm tra ai-engine đã nạp đúng phiên bản. Quản trị viên có phiên hợp lệ; phiên bản mô hình tồn tại, có artifact hợp lệ, được phép chuyển sang DEPLOYED và ai-engine nạp lại thành công.

**Kịch bản trên web:**

1. Người dùng thao tác trên Quản lý mô hình AI trên web: Mở danh sách mô hình AI.
2. Quản lý mô hình AI trên web gọi phương thức `list(purpose, status)` của ModelVersionController.
3. ModelVersionController gọi phương thức `list(purpose, status)` của ModelVersionService.
4. ModelVersionService gọi phương thức `search(purpose, status)` của AiModelVersionRepository.
5. AiModelVersionRepository trả về cho ModelVersionService: Các mô hình phù hợp.
6. ModelVersionService trả về cho ModelVersionController: Danh sách phiên bản mô hình.
7. ModelVersionController trả về cho Quản lý mô hình AI trên web: Danh sách phiên bản mô hình.
8. Quản lý mô hình AI trên web hiển thị cho người dùng: Danh sách phiên bản mô hình.
9. Người dùng thao tác trên Quản lý mô hình AI trên web: Chọn phiên bản và xác nhận triển khai.
10. Quản lý mô hình AI trên web gọi phương thức `updateStatus(id, request)` của ModelVersionController.
11. ModelVersionController gọi phương thức `updateStatus(id, status)` của ModelVersionService.
12. ModelVersionService gọi phương thức `findById(id)` của AiModelVersionRepository.
13. AiModelVersionRepository trả về cho ModelVersionService: Phiên bản được chọn.
14. ModelVersionService gọi phương thức `save(model)` của AiModelVersionRepository.
15. AiModelVersionRepository trả về cho ModelVersionService: Phiên bản sau cập nhật.
16. ModelVersionService gọi phương thức `retireDeployed(...)` của AiModelVersionRepository.
17. AiModelVersionRepository trả về cho ModelVersionService: Các bản DEPLOYED trước chuyển RETIRED.
18. ModelVersionService gọi phương thức `reloadModels()` của AiEngineClient.
19. AiEngineClient gửi yêu cầu HTTP `POST /v1/models/reload` tới ai-engine.
20. ai-engine trả về cho AiEngineClient: Phản hồi yêu cầu nạp mô hình.
21. AiEngineClient trả về cho ModelVersionService: Phản hồi yêu cầu nạp mô hình.
22. ModelVersionService gọi phương thức `invalidate()` của EngineStatusService.
23. EngineStatusService trả về cho ModelVersionService: Đã xóa cache trạng thái.
24. ModelVersionService gọi phương thức `findById(id)` của AiModelVersionRepository.
25. AiModelVersionRepository trả về cho ModelVersionService: Phiên bản mới nhất.
26. ModelVersionService trả về cho ModelVersionController: Thông tin phiên bản đã lưu.
27. ModelVersionController trả về cho Quản lý mô hình AI trên web: Thông tin phiên bản đã lưu.
28. Quản lý mô hình AI trên web gọi phương thức `engine()` của ModelVersionController.
29. ModelVersionController gọi phương thức `engineStatus()` của ModelVersionService.
30. ModelVersionService gọi phương thức `current()` của EngineStatusService.
31. EngineStatusService gọi phương thức `health()` của AiEngineClient.
32. AiEngineClient gửi yêu cầu HTTP `GET /health` tới ai-engine.
33. ai-engine trả về cho AiEngineClient: Phiên bản mô hình engine đã nạp.
34. AiEngineClient trả về cho EngineStatusService: Phiên bản mô hình engine đã nạp.
35. EngineStatusService trả về cho ModelVersionService: Trạng thái engine.
36. ModelVersionService trả về cho ModelVersionController: Trạng thái engine thực tế.
37. ModelVersionController trả về cho Quản lý mô hình AI trên web: Trạng thái engine thực tế.
38. Quản lý mô hình AI trên web hiển thị cho người dùng: Trạng thái quản lý và phiên bản engine đã nạp.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Quản lý mô hình AI trên web
    participant ModelVersionController as «control» ModelVersionController
    participant ModelVersionService as «control» ModelVersionService
    participant AiModelVersionRepository as «repository» AiModelVersionRepository
    participant AI as «service» ai-engine
    participant AiEngineClient as «client» AiEngineClient
    participant EngineStatusService as «control» EngineStatusService
    U->>UI: Mở danh sách mô hình AI
    UI->>ModelVersionController: list(purpose, status)
    ModelVersionController->>ModelVersionService: list(purpose, status)
    ModelVersionService->>AiModelVersionRepository: search(purpose, status)
    AiModelVersionRepository-->>ModelVersionService: Các mô hình phù hợp
    ModelVersionService-->>ModelVersionController: Danh sách phiên bản mô hình
    ModelVersionController-->>UI: Danh sách phiên bản mô hình
    UI-->>U: Danh sách phiên bản mô hình
    U->>UI: Chọn phiên bản và xác nhận triển khai
    UI->>ModelVersionController: updateStatus(id, request)
    ModelVersionController->>ModelVersionService: updateStatus(id, status)
    ModelVersionService->>AiModelVersionRepository: findById(id)
    AiModelVersionRepository-->>ModelVersionService: Phiên bản được chọn
    Note over ModelVersionService: Kiểm tra artifact và đặt trạng thái DEPLOYED.
    ModelVersionService->>AiModelVersionRepository: save(model)
    AiModelVersionRepository-->>ModelVersionService: Phiên bản sau cập nhật
    ModelVersionService->>AiModelVersionRepository: retireDeployed(...)
    AiModelVersionRepository-->>ModelVersionService: Các bản DEPLOYED trước chuyển RETIRED
    ModelVersionService->>AiEngineClient: reloadModels()
    AiEngineClient->>AI: POST /v1/models/reload
    AI-->>AiEngineClient: Phản hồi yêu cầu nạp mô hình
    AiEngineClient-->>ModelVersionService: Phản hồi yêu cầu nạp mô hình
    ModelVersionService->>EngineStatusService: invalidate()
    EngineStatusService-->>ModelVersionService: Đã xóa cache trạng thái
    ModelVersionService->>AiModelVersionRepository: findById(id)
    AiModelVersionRepository-->>ModelVersionService: Phiên bản mới nhất
    ModelVersionService-->>ModelVersionController: Thông tin phiên bản đã lưu
    ModelVersionController-->>UI: Thông tin phiên bản đã lưu
    UI->>ModelVersionController: engine()
    ModelVersionController->>ModelVersionService: engineStatus()
    ModelVersionService->>EngineStatusService: current()
    opt Cache trạng thái chưa có hoặc đã hết hạn
    EngineStatusService->>AiEngineClient: health()
    AiEngineClient->>AI: GET /health
    AI-->>AiEngineClient: Phiên bản mô hình engine đã nạp
    AiEngineClient-->>EngineStatusService: Phiên bản mô hình engine đã nạp
    end
    EngineStatusService-->>ModelVersionService: Trạng thái engine
    ModelVersionService-->>ModelVersionController: Trạng thái engine thực tế
    ModelVersionController-->>UI: Trạng thái engine thực tế
    UI-->>U: Trạng thái quản lý và phiên bản engine đã nạp
```

**Hình 28a: Biểu đồ tuần tự triển khai phiên bản mô hình AI trên web**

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
participant "«boundary»\nQuản lý mô hình AI trên web" as UI
participant "«control»\nModelVersionController" as ModelVersionController
participant "«control»\nModelVersionService" as ModelVersionService
participant "«repository»\nAiModelVersionRepository" as AiModelVersionRepository
participant "«service»\nai-engine" as AI
participant "«client»\nAiEngineClient" as AiEngineClient
participant "«control»\nEngineStatusService" as EngineStatusService
U -> UI : Mở danh sách mô hình AI
UI -> ModelVersionController : list(purpose, status)
ModelVersionController -> ModelVersionService : list(purpose, status)
ModelVersionService -> AiModelVersionRepository : search(purpose, status)
AiModelVersionRepository --> ModelVersionService : Các mô hình phù hợp
ModelVersionService --> ModelVersionController : Danh sách phiên bản mô hình
ModelVersionController --> UI : Danh sách phiên bản mô hình
UI --> U : Danh sách phiên bản mô hình
U -> UI : Chọn phiên bản và xác nhận triển khai
UI -> ModelVersionController : updateStatus(id, request)
ModelVersionController -> ModelVersionService : updateStatus(id, status)
ModelVersionService -> AiModelVersionRepository : findById(id)
AiModelVersionRepository --> ModelVersionService : Phiên bản được chọn
note over ModelVersionService : Kiểm tra artifact và đặt trạng thái DEPLOYED.
ModelVersionService -> AiModelVersionRepository : save(model)
AiModelVersionRepository --> ModelVersionService : Phiên bản sau cập nhật
ModelVersionService -> AiModelVersionRepository : retireDeployed(...)
AiModelVersionRepository --> ModelVersionService : Các bản DEPLOYED trước chuyển RETIRED
ModelVersionService -> AiEngineClient : reloadModels()
AiEngineClient -> AI : POST /v1/models/reload
AI --> AiEngineClient : Phản hồi yêu cầu nạp mô hình
AiEngineClient --> ModelVersionService : Phản hồi yêu cầu nạp mô hình
ModelVersionService -> EngineStatusService : invalidate()
EngineStatusService --> ModelVersionService : Đã xóa cache trạng thái
ModelVersionService -> AiModelVersionRepository : findById(id)
AiModelVersionRepository --> ModelVersionService : Phiên bản mới nhất
ModelVersionService --> ModelVersionController : Thông tin phiên bản đã lưu
ModelVersionController --> UI : Thông tin phiên bản đã lưu
UI -> ModelVersionController : engine()
ModelVersionController -> ModelVersionService : engineStatus()
ModelVersionService -> EngineStatusService : current()
opt Cache trạng thái chưa có hoặc đã hết hạn
EngineStatusService -> AiEngineClient : health()
AiEngineClient -> AI : GET /health
AI --> AiEngineClient : Phiên bản mô hình engine đã nạp
AiEngineClient --> EngineStatusService : Phiên bản mô hình engine đã nạp
end
EngineStatusService --> ModelVersionService : Trạng thái engine
ModelVersionService --> ModelVersionController : Trạng thái engine thực tế
ModelVersionController --> UI : Trạng thái engine thực tế
UI --> U : Trạng thái quản lý và phiên bản engine đã nạp
@enduml
```

**Kết quả:** Phiên bản được lưu ở trạng thái DEPLOYED, các bản triển khai khác cùng mục đích được chuyển sang RETIRED và giao diện xác nhận mô hình đã sẵn sàng.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `ModelsState` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng _ModelsTabState; tiếp nhận `_load()`, `_changeStatus(...)`. |
| `DataAiService` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng DataAiService; tiếp nhận `models(status: status)`, `engine()`, `updateModelStatus(id, status)`. |
| `ModelVersionController` | **Control** | API backend — simulation-service | Đối tượng ModelVersionController; tiếp nhận `list(purpose, status)`, `engine()`, `updateStatus(id, request)`. |
| `ModelVersionService` | **Control** | Xử lý backend — simulation-service | Đối tượng ModelVersionService; tiếp nhận `list(purpose, status)`, `engineStatus()`, `updateStatus(id, status)`. |
| `AiModelVersionRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng AiModelVersionRepository; tiếp nhận `search(purpose, status)`, `findById(id)`, `save(model)`, `retireDeployed(...)`. |
| `EngineStatusService` | **Control** | Xử lý backend — simulation-service | Đối tượng EngineStatusService; tiếp nhận `current()`, `invalidate()`. |
| `AI` | **Lifeline «service»** | Dịch vụ Python FastAPI | Đối tượng ai-engine; tiếp nhận `GET /health`, `POST /v1/models/reload`. |
| `AiEngineClient` | **Lifeline «client»** | Xử lý backend | Đối tượng AiEngineClient; tiếp nhận `health()`, `reloadModels()`. |

**Mục tiêu và điều kiện trên app:** Quản trị viên mở Model AI trên app, triển khai một phiên bản và tải lại danh sách cùng trạng thái engine. Tài khoản có vai trò ADMIN; phiên bản cần triển khai có artifact hợp lệ, việc chuyển trạng thái được phép và ai-engine hoạt động bình thường.

**Kịch bản trên app:**

1. Người dùng thao tác trên Model AI trên app: Mở danh sách mô hình AI.
2. Model AI trên app gọi phương thức `_load()` của _ModelsTabState.
3. _ModelsTabState gọi phương thức `models(status: status)` của DataAiService.
4. DataAiService gọi phương thức `list(purpose, status)` của ModelVersionController.
5. ModelVersionController gọi phương thức `list(purpose, status)` của ModelVersionService.
6. ModelVersionService gọi phương thức `search(purpose, status)` của AiModelVersionRepository.
7. AiModelVersionRepository trả về cho ModelVersionService: Các mô hình phù hợp.
8. ModelVersionService trả về cho ModelVersionController: Danh sách phiên bản mô hình.
9. ModelVersionController trả về cho DataAiService: Danh sách phiên bản mô hình.
10. DataAiService trả về cho _ModelsTabState: Danh sách phiên bản mô hình.
11. _ModelsTabState gọi phương thức `engine()` của DataAiService.
12. DataAiService gọi phương thức `engine()` của ModelVersionController.
13. ModelVersionController gọi phương thức `engineStatus()` của ModelVersionService.
14. ModelVersionService gọi phương thức `current()` của EngineStatusService.
15. EngineStatusService gọi phương thức `health()` của AiEngineClient.
16. AiEngineClient gửi yêu cầu HTTP `GET /health` tới ai-engine.
17. ai-engine trả về cho AiEngineClient: Phiên bản mô hình engine đã nạp.
18. AiEngineClient trả về cho EngineStatusService: Phiên bản mô hình engine đã nạp.
19. EngineStatusService trả về cho ModelVersionService: Trạng thái engine.
20. ModelVersionService trả về cho ModelVersionController: Trạng thái engine thực tế.
21. ModelVersionController trả về cho DataAiService: Trạng thái engine thực tế.
22. DataAiService trả về cho _ModelsTabState: Trạng thái engine thực tế.
23. _ModelsTabState trả về cho Model AI trên app: Danh sách và trạng thái engine.
24. Model AI trên app hiển thị cho người dùng: Danh sách phiên bản mô hình.
25. Người dùng thao tác trên Model AI trên app: Chọn phiên bản và xác nhận triển khai.
26. Model AI trên app gọi phương thức `_changeStatus(...)` của _ModelsTabState.
27. _ModelsTabState gọi phương thức `updateModelStatus(id, status)` của DataAiService.
28. DataAiService gọi phương thức `updateStatus(id, request)` của ModelVersionController.
29. ModelVersionController gọi phương thức `updateStatus(id, status)` của ModelVersionService.
30. ModelVersionService gọi phương thức `findById(id)` của AiModelVersionRepository.
31. AiModelVersionRepository trả về cho ModelVersionService: Phiên bản được chọn.
32. ModelVersionService gọi phương thức `save(model)` của AiModelVersionRepository.
33. AiModelVersionRepository trả về cho ModelVersionService: Phiên bản sau cập nhật.
34. ModelVersionService gọi phương thức `retireDeployed(...)` của AiModelVersionRepository.
35. AiModelVersionRepository trả về cho ModelVersionService: Các bản DEPLOYED trước chuyển RETIRED.
36. ModelVersionService gọi phương thức `reloadModels()` của AiEngineClient.
37. AiEngineClient gửi yêu cầu HTTP `POST /v1/models/reload` tới ai-engine.
38. ai-engine trả về cho AiEngineClient: Phản hồi yêu cầu nạp mô hình.
39. AiEngineClient trả về cho ModelVersionService: Phản hồi yêu cầu nạp mô hình.
40. ModelVersionService gọi phương thức `invalidate()` của EngineStatusService.
41. EngineStatusService trả về cho ModelVersionService: Đã xóa cache trạng thái.
42. ModelVersionService gọi phương thức `findById(id)` của AiModelVersionRepository.
43. AiModelVersionRepository trả về cho ModelVersionService: Phiên bản mới nhất.
44. ModelVersionService trả về cho ModelVersionController: Thông tin phiên bản đã lưu.
45. ModelVersionController trả về cho DataAiService: Thông tin phiên bản đã lưu.
46. DataAiService trả về cho _ModelsTabState: Thông tin phiên bản đã lưu.
47. _ModelsTabState gọi phương thức `models(status: status)` của DataAiService.
48. DataAiService gọi phương thức `list(purpose, status)` của ModelVersionController.
49. ModelVersionController gọi phương thức `list(purpose, status)` của ModelVersionService.
50. ModelVersionService gọi phương thức `search(purpose, status)` của AiModelVersionRepository.
51. AiModelVersionRepository trả về cho ModelVersionService: Các mô hình phù hợp.
52. ModelVersionService trả về cho ModelVersionController: Danh sách phiên bản mô hình.
53. ModelVersionController trả về cho DataAiService: Danh sách phiên bản mô hình.
54. DataAiService trả về cho _ModelsTabState: Danh sách phiên bản mô hình.
55. _ModelsTabState gọi phương thức `engine()` của DataAiService.
56. DataAiService gọi phương thức `engine()` của ModelVersionController.
57. ModelVersionController gọi phương thức `engineStatus()` của ModelVersionService.
58. ModelVersionService gọi phương thức `current()` của EngineStatusService.
59. EngineStatusService gọi phương thức `health()` của AiEngineClient.
60. AiEngineClient gửi yêu cầu HTTP `GET /health` tới ai-engine.
61. ai-engine trả về cho AiEngineClient: Phiên bản mô hình engine đã nạp.
62. AiEngineClient trả về cho EngineStatusService: Phiên bản mô hình engine đã nạp.
63. EngineStatusService trả về cho ModelVersionService: Trạng thái engine.
64. ModelVersionService trả về cho ModelVersionController: Trạng thái engine thực tế.
65. ModelVersionController trả về cho DataAiService: Trạng thái engine thực tế.
66. DataAiService trả về cho _ModelsTabState: Trạng thái engine thực tế.
67. _ModelsTabState trả về cho Model AI trên app: Hiển thị đã cập nhật.
68. Model AI trên app hiển thị cho người dùng: Trạng thái quản lý và phiên bản engine đã nạp.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Model AI trên app
    participant ModelsState as «control» _ModelsTabState
    participant DataAiService as «control» DataAiService
    participant ModelVersionController as «control» ModelVersionController
    participant ModelVersionService as «control» ModelVersionService
    participant AiModelVersionRepository as «repository» AiModelVersionRepository
    participant EngineStatusService as «control» EngineStatusService
    participant AI as «service» ai-engine
    participant AiEngineClient as «client» AiEngineClient
    U->>UI: Mở danh sách mô hình AI
    UI->>ModelsState: _load()
    ModelsState->>DataAiService: models(status: status)
    DataAiService->>ModelVersionController: list(purpose, status)
    ModelVersionController->>ModelVersionService: list(purpose, status)
    ModelVersionService->>AiModelVersionRepository: search(purpose, status)
    AiModelVersionRepository-->>ModelVersionService: Các mô hình phù hợp
    ModelVersionService-->>ModelVersionController: Danh sách phiên bản mô hình
    ModelVersionController-->>DataAiService: Danh sách phiên bản mô hình
    DataAiService-->>ModelsState: Danh sách phiên bản mô hình
    ModelsState->>DataAiService: engine()
    DataAiService->>ModelVersionController: engine()
    ModelVersionController->>ModelVersionService: engineStatus()
    ModelVersionService->>EngineStatusService: current()
    opt Cache trạng thái chưa có hoặc đã hết hạn
    EngineStatusService->>AiEngineClient: health()
    AiEngineClient->>AI: GET /health
    AI-->>AiEngineClient: Phiên bản mô hình engine đã nạp
    AiEngineClient-->>EngineStatusService: Phiên bản mô hình engine đã nạp
    end
    EngineStatusService-->>ModelVersionService: Trạng thái engine
    ModelVersionService-->>ModelVersionController: Trạng thái engine thực tế
    ModelVersionController-->>DataAiService: Trạng thái engine thực tế
    DataAiService-->>ModelsState: Trạng thái engine thực tế
    ModelsState-->>UI: Danh sách và trạng thái engine
    UI-->>U: Danh sách phiên bản mô hình
    U->>UI: Chọn phiên bản và xác nhận triển khai
    UI->>ModelsState: _changeStatus(...)
    ModelsState->>DataAiService: updateModelStatus(id, status)
    DataAiService->>ModelVersionController: updateStatus(id, request)
    ModelVersionController->>ModelVersionService: updateStatus(id, status)
    ModelVersionService->>AiModelVersionRepository: findById(id)
    AiModelVersionRepository-->>ModelVersionService: Phiên bản được chọn
    Note over ModelVersionService: Kiểm tra artifact và đặt trạng thái DEPLOYED.
    ModelVersionService->>AiModelVersionRepository: save(model)
    AiModelVersionRepository-->>ModelVersionService: Phiên bản sau cập nhật
    ModelVersionService->>AiModelVersionRepository: retireDeployed(...)
    AiModelVersionRepository-->>ModelVersionService: Các bản DEPLOYED trước chuyển RETIRED
    ModelVersionService->>AiEngineClient: reloadModels()
    AiEngineClient->>AI: POST /v1/models/reload
    AI-->>AiEngineClient: Phản hồi yêu cầu nạp mô hình
    AiEngineClient-->>ModelVersionService: Phản hồi yêu cầu nạp mô hình
    ModelVersionService->>EngineStatusService: invalidate()
    EngineStatusService-->>ModelVersionService: Đã xóa cache trạng thái
    ModelVersionService->>AiModelVersionRepository: findById(id)
    AiModelVersionRepository-->>ModelVersionService: Phiên bản mới nhất
    ModelVersionService-->>ModelVersionController: Thông tin phiên bản đã lưu
    ModelVersionController-->>DataAiService: Thông tin phiên bản đã lưu
    DataAiService-->>ModelsState: Thông tin phiên bản đã lưu
    ModelsState->>DataAiService: models(status: status)
    DataAiService->>ModelVersionController: list(purpose, status)
    ModelVersionController->>ModelVersionService: list(purpose, status)
    ModelVersionService->>AiModelVersionRepository: search(purpose, status)
    AiModelVersionRepository-->>ModelVersionService: Các mô hình phù hợp
    ModelVersionService-->>ModelVersionController: Danh sách phiên bản mô hình
    ModelVersionController-->>DataAiService: Danh sách phiên bản mô hình
    DataAiService-->>ModelsState: Danh sách phiên bản mô hình
    ModelsState->>DataAiService: engine()
    DataAiService->>ModelVersionController: engine()
    ModelVersionController->>ModelVersionService: engineStatus()
    ModelVersionService->>EngineStatusService: current()
    opt Cache trạng thái chưa có hoặc đã hết hạn
    EngineStatusService->>AiEngineClient: health()
    AiEngineClient->>AI: GET /health
    AI-->>AiEngineClient: Phiên bản mô hình engine đã nạp
    AiEngineClient-->>EngineStatusService: Phiên bản mô hình engine đã nạp
    end
    EngineStatusService-->>ModelVersionService: Trạng thái engine
    ModelVersionService-->>ModelVersionController: Trạng thái engine thực tế
    ModelVersionController-->>DataAiService: Trạng thái engine thực tế
    DataAiService-->>ModelsState: Trạng thái engine thực tế
    ModelsState-->>UI: Hiển thị đã cập nhật
    UI-->>U: Trạng thái quản lý và phiên bản engine đã nạp
```

**Hình 28b: Biểu đồ tuần tự triển khai phiên bản mô hình AI trên ứng dụng di động**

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
participant "«boundary»\nModel AI trên app" as UI
participant "«control»\n_ModelsTabState" as ModelsState
participant "«control»\nDataAiService" as DataAiService
participant "«control»\nModelVersionController" as ModelVersionController
participant "«control»\nModelVersionService" as ModelVersionService
participant "«repository»\nAiModelVersionRepository" as AiModelVersionRepository
participant "«control»\nEngineStatusService" as EngineStatusService
participant "«service»\nai-engine" as AI
participant "«client»\nAiEngineClient" as AiEngineClient
U -> UI : Mở danh sách mô hình AI
UI -> ModelsState : _load()
ModelsState -> DataAiService : models(status: status)
DataAiService -> ModelVersionController : list(purpose, status)
ModelVersionController -> ModelVersionService : list(purpose, status)
ModelVersionService -> AiModelVersionRepository : search(purpose, status)
AiModelVersionRepository --> ModelVersionService : Các mô hình phù hợp
ModelVersionService --> ModelVersionController : Danh sách phiên bản mô hình
ModelVersionController --> DataAiService : Danh sách phiên bản mô hình
DataAiService --> ModelsState : Danh sách phiên bản mô hình
ModelsState -> DataAiService : engine()
DataAiService -> ModelVersionController : engine()
ModelVersionController -> ModelVersionService : engineStatus()
ModelVersionService -> EngineStatusService : current()
opt Cache trạng thái chưa có hoặc đã hết hạn
EngineStatusService -> AiEngineClient : health()
AiEngineClient -> AI : GET /health
AI --> AiEngineClient : Phiên bản mô hình engine đã nạp
AiEngineClient --> EngineStatusService : Phiên bản mô hình engine đã nạp
end
EngineStatusService --> ModelVersionService : Trạng thái engine
ModelVersionService --> ModelVersionController : Trạng thái engine thực tế
ModelVersionController --> DataAiService : Trạng thái engine thực tế
DataAiService --> ModelsState : Trạng thái engine thực tế
ModelsState --> UI : Danh sách và trạng thái engine
UI --> U : Danh sách phiên bản mô hình
U -> UI : Chọn phiên bản và xác nhận triển khai
UI -> ModelsState : _changeStatus(...)
ModelsState -> DataAiService : updateModelStatus(id, status)
DataAiService -> ModelVersionController : updateStatus(id, request)
ModelVersionController -> ModelVersionService : updateStatus(id, status)
ModelVersionService -> AiModelVersionRepository : findById(id)
AiModelVersionRepository --> ModelVersionService : Phiên bản được chọn
note over ModelVersionService : Kiểm tra artifact và đặt trạng thái DEPLOYED.
ModelVersionService -> AiModelVersionRepository : save(model)
AiModelVersionRepository --> ModelVersionService : Phiên bản sau cập nhật
ModelVersionService -> AiModelVersionRepository : retireDeployed(...)
AiModelVersionRepository --> ModelVersionService : Các bản DEPLOYED trước chuyển RETIRED
ModelVersionService -> AiEngineClient : reloadModels()
AiEngineClient -> AI : POST /v1/models/reload
AI --> AiEngineClient : Phản hồi yêu cầu nạp mô hình
AiEngineClient --> ModelVersionService : Phản hồi yêu cầu nạp mô hình
ModelVersionService -> EngineStatusService : invalidate()
EngineStatusService --> ModelVersionService : Đã xóa cache trạng thái
ModelVersionService -> AiModelVersionRepository : findById(id)
AiModelVersionRepository --> ModelVersionService : Phiên bản mới nhất
ModelVersionService --> ModelVersionController : Thông tin phiên bản đã lưu
ModelVersionController --> DataAiService : Thông tin phiên bản đã lưu
DataAiService --> ModelsState : Thông tin phiên bản đã lưu
ModelsState -> DataAiService : models(status: status)
DataAiService -> ModelVersionController : list(purpose, status)
ModelVersionController -> ModelVersionService : list(purpose, status)
ModelVersionService -> AiModelVersionRepository : search(purpose, status)
AiModelVersionRepository --> ModelVersionService : Các mô hình phù hợp
ModelVersionService --> ModelVersionController : Danh sách phiên bản mô hình
ModelVersionController --> DataAiService : Danh sách phiên bản mô hình
DataAiService --> ModelsState : Danh sách phiên bản mô hình
ModelsState -> DataAiService : engine()
DataAiService -> ModelVersionController : engine()
ModelVersionController -> ModelVersionService : engineStatus()
ModelVersionService -> EngineStatusService : current()
opt Cache trạng thái chưa có hoặc đã hết hạn
EngineStatusService -> AiEngineClient : health()
AiEngineClient -> AI : GET /health
AI --> AiEngineClient : Phiên bản mô hình engine đã nạp
AiEngineClient --> EngineStatusService : Phiên bản mô hình engine đã nạp
end
EngineStatusService --> ModelVersionService : Trạng thái engine
ModelVersionService --> ModelVersionController : Trạng thái engine thực tế
ModelVersionController --> DataAiService : Trạng thái engine thực tế
DataAiService --> ModelsState : Trạng thái engine thực tế
ModelsState --> UI : Hiển thị đã cập nhật
UI --> U : Trạng thái quản lý và phiên bản engine đã nạp
@enduml
```

**Kết quả trên app:** App hiển thị phiên bản DEPLOYED và trạng thái engine đã nạp đúng mô hình.

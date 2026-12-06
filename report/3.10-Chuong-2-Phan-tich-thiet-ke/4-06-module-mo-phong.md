### 4.6. Module tạo và chạy kịch bản mô phỏng thời tiết

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.6 và biểu đồ hoạt động tại mục 3.6.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.6.

**Phạm vi biểu đồ:** Người dùng lưu một kịch bản hợp lệ, chạy mô phỏng và nhận trạng thái COMPLETED để mở phần kết quả.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện mô phỏng trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API của `simulation-service` | `ScenarioController / SessionController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ScenarioService / SimulationRunService / SessionService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `SimulationScenarioRepository`, `AiModelVersionRepository`, `SimulationSessionRepository`, `HourlyForecastRepository`, `SimulationResultRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |
| W | **Control** | Tác vụ nghiệp vụ bất đồng bộ trong `simulation-service` | `SimulationExecutionServiceImpl`, thực thi qua executor mô phỏng; cập nhật phiên và lưu kết quả. Đây là tác vụ bên trong dịch vụ Java, không phải một máy chủ độc lập. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` trong kiến trúc hệ thống | Máy chủ Python FastAPI thực hiện suy luận mô phỏng, được gọi qua client HTTP của `simulation-service`; không phải repository hay cơ sở dữ liệu. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng lưu một kịch bản hợp lệ, chạy mô phỏng và nhận trạng thái COMPLETED để mở phần kết quả. Người dùng có quyền RESEARCHER hoặc ADMIN; kịch bản hợp lệ, mô hình SIMULATION đã được nạp, dữ liệu đường nền đầy đủ và hàng đợi tiếp nhận tác vụ.

**Kịch bản trên web:**

1. Người dùng chọn vùng, thời gian và điều chỉnh tham số trên giao diện.
2. Giao diện gọi hàm "`ScenarioController.create(user, request)`" để lưu kịch bản kèm JWT.
3. Bộ điều khiển gọi hàm "`ScenarioService.create(user, request)`" để kiểm tra quyền và nội dung kịch bản.
4. Dịch vụ xử lý gọi hàm "`SimulationScenarioRepository.insert(scenario)`" để xác định vùng ảnh hưởng và lưu kịch bản hợp lệ.
5. Kho dữ liệu trả kịch bản đã lưu cho dịch vụ xử lý.
6. Dịch vụ xử lý trả thông tin kịch bản cho bộ điều khiển.
7. Bộ điều khiển trả mã kịch bản cho giao diện.
8. Người dùng chọn Chạy mô phỏng trên giao diện.
9. Giao diện gọi hàm "`ScenarioController.run(user, id, request)`" để yêu cầu chạy kịch bản.
10. Bộ điều khiển gọi hàm "`SimulationRunService.run(user, scenarioId, request)`" để kiểm tra chủ sở hữu và mô hình sẵn sàng.
11. Dịch vụ xử lý gọi các hàm "`SimulationScenarioRepository.findById(id)`", "`AiModelVersionRepository.findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)`" để đọc kịch bản và phiên bản mô hình.
12. Kho dữ liệu trả dữ liệu kiểm tra cho dịch vụ xử lý.
13. Dịch vụ xử lý gọi hàm "`SimulationSessionRepository.insert(session)`" để tạo phiên QUEUED.
14. Kho dữ liệu trả mã phiên cho dịch vụ xử lý.
15. Dịch vụ xử lý gọi hàm "`SimulationExecutionService.execute(sessionId)`" để giao thực thi phiên trong nền.
16. Dịch vụ xử lý trả mã phiên và trạng thái ban đầu cho bộ điều khiển.
17. Bộ điều khiển trả kết quả khởi chạy cho giao diện.
18. Tác vụ nền gọi các hàm "`SimulationSessionRepository.findById(sessionId)`", "`SimulationSessionRepository.markRunning(...)`" để đọc phiên và cập nhật RUNNING.
19. Tác vụ nền gọi hàm "`HourlyForecastRepository.findRange(...)`" để đọc dữ liệu dự báo đầy đủ để dựng đường nền.
20. Kho dữ liệu trả dữ liệu đường nền cho tác vụ nền.
21. Tác vụ nền thực hiện lời gọi "`SimulationExecutionServiceImpl.buildRequest(session, baseline)`" để dựng đầu vào mô phỏng.
22. Tác vụ nền gọi hàm "`AiEngineClient.simulate(request)`" để yêu cầu mô phỏng.
23. Dịch vụ ai-engine trả chuỗi kết quả cho tác vụ nền.
24. Tác vụ nền gọi các hàm "`SimulationResultRepository.insert(results)`", "`SimulationSessionRepository.markCompleted(...)`" để lưu kết quả, cập nhật COMPLETED.
25. Giao diện gọi hàm "`SessionController.get(user, id)`" để lấy trạng thái phiên.
26. Bộ điều khiển gọi hàm "`SessionService.get(user, id)`" để lấy phiên được phép truy cập.
27. Dịch vụ xử lý gọi hàm "`SimulationSessionRepository.findById(id)`" để đọc trạng thái phiên.
28. Kho dữ liệu trả phiên COMPLETED và tiến độ hoàn tất cho dịch vụ xử lý.
29. Dịch vụ xử lý trả thông tin phiên COMPLETED cho bộ điều khiển.
30. Bộ điều khiển trả phiên mô phỏng đã hoàn tất cho giao diện.
31. Giao diện mở kết quả mô phỏng cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện mô phỏng trên web
    participant C as «control» ScenarioController / SessionController
    participant S as «control» ScenarioService / SimulationRunService / SessionService
    participant D as Repository / weather_db (Lifeline gộp)
    participant W as «control» Tác vụ SimulationExecutionService
    participant AI as «service» ai-engine
    U->>UI: Chọn vùng, thời gian và điều chỉnh tham số
    UI->>C: ScenarioController.create(user, request)
    C->>S: ScenarioService.create(user, request)
    S->>D: SimulationScenarioRepository.insert(scenario)
    D-->>S: Kịch bản đã lưu
    S-->>C: Thông tin kịch bản
    C-->>UI: Mã kịch bản
    U->>UI: Chọn Chạy mô phỏng
    UI->>C: ScenarioController.run(user, id, request)
    C->>S: SimulationRunService.run(user, scenarioId, request)
    S->>D: SimulationScenarioRepository.findById(id)#59; AiModelVersionRepository.findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)
    D-->>S: Dữ liệu kiểm tra
    S->>D: SimulationSessionRepository.insert(session)
    D-->>S: Mã phiên
    S-)W: SimulationExecutionService.execute(sessionId)
    S-->>C: Mã phiên và trạng thái ban đầu
    C-->>UI: Kết quả khởi chạy
    W->>D: SimulationSessionRepository.findById(sessionId)#59; SimulationSessionRepository.markRunning(...)
    W->>D: HourlyForecastRepository.findRange(...)
    D-->>W: Dữ liệu đường nền
    W->>W: SimulationExecutionServiceImpl.buildRequest(session, baseline)
    W->>AI: AiEngineClient.simulate(request)
    AI-->>W: Chuỗi kết quả
    W->>D: SimulationResultRepository.insert(results)#59; SimulationSessionRepository.markCompleted(...)
    UI->>C: SessionController.get(user, id)
    C->>S: SessionService.get(user, id)
    S->>D: SimulationSessionRepository.findById(id)
    D-->>S: Phiên COMPLETED và tiến độ hoàn tất
    S-->>C: Thông tin phiên COMPLETED
    C-->>UI: Phiên mô phỏng đã hoàn tất
    UI-->>U: Mở kết quả mô phỏng
    Note over UI,C: Tác vụ thực thi chạy trong nền; sơ đồ thể hiện lượt theo dõi nhận được trạng thái COMPLETED.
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng" as U
participant "«boundary»\nGiao diện mô phỏng trên web" as UI
participant "«control»\nScenarioController /\nSessionController" as C
participant "«control»\nScenarioService /\nSimulationRunService /\nSessionService" as S
participant "Repository / weather_db\n(Lifeline gộp)" as D
participant "«control»\nTác vụ\nSimulationExecutionService" as W
participant "«service»\nai-engine" as AI
U -> UI : Chọn vùng, thời gian và điều chỉnh tham số
UI -> C : ScenarioController.create(user, request)
C -> S : ScenarioService.create(user, request)
S -> D : SimulationScenarioRepository.insert(scenario)
activate D
D --> S : Kịch bản đã lưu
deactivate D
S --> C : Thông tin kịch bản
C --> UI : Mã kịch bản
U -> UI : Chọn Chạy mô phỏng
UI -> C : ScenarioController.run(user, id, request)
C -> S : SimulationRunService.run(user, scenarioId, request)
S -> D : SimulationScenarioRepository.findById(id);\nAiModelVersionRepository.findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)
activate D
D --> S : Dữ liệu kiểm tra
deactivate D
S -> D : SimulationSessionRepository.insert(session)
activate D
D --> S : Mã phiên
deactivate D
S ->> W : SimulationExecutionService.execute(sessionId)
S --> C : Mã phiên và trạng thái ban đầu
C --> UI : Kết quả khởi chạy
W -> D : SimulationSessionRepository.findById(sessionId);\nSimulationSessionRepository.markRunning(...)
W -> D : HourlyForecastRepository.findRange(...)
activate D
D --> W : Dữ liệu đường nền
deactivate D
activate W
W -> W : SimulationExecutionServiceImpl.buildRequest(session, baseline)
deactivate W
W -> AI : AiEngineClient.simulate(request)
activate AI
AI --> W : Chuỗi kết quả
deactivate AI
W -> D : SimulationResultRepository.insert(results);\nSimulationSessionRepository.markCompleted(...)
UI -> C : SessionController.get(user, id)
C -> S : SessionService.get(user, id)
S -> D : SimulationSessionRepository.findById(id)
activate D
D --> S : Phiên COMPLETED và tiến độ hoàn tất
deactivate D
S --> C : Thông tin phiên COMPLETED
C --> UI : Phiên mô phỏng đã hoàn tất
UI --> U : Mở kết quả mô phỏng
note over UI,C : Tác vụ thực thi chạy trong nền; sơ đồ thể hiện lượt theo dõi nhận\nđược trạng thái COMPLETED.
@enduml
```

**Kết quả:** Kịch bản được lưu, phiên mô phỏng hoàn tất ở trạng thái COMPLETED và giao diện mở phần kết quả.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Bản đồ / bảng mô phỏng: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `MapSimulationMixin / WeatherMapService`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | Tầng API của `simulation-service` | `SimulationController / ScenarioController / SessionController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `SimulationCatalogService / ScenarioService / SimulationRunService / SessionService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `SimulationScenarioRepository`, `SimulationSessionRepository`, `HourlyForecastRepository`, `SimulationResultRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |
| W | **Control** | Tác vụ nghiệp vụ bất đồng bộ trong `simulation-service` | `SimulationExecutionServiceImpl`, thực thi qua executor mô phỏng; cập nhật phiên và lưu kết quả. Đây là tác vụ bên trong dịch vụ Java, không phải một máy chủ độc lập. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` trong kiến trúc hệ thống | Máy chủ Python FastAPI thực hiện suy luận mô phỏng, được gọi qua client HTTP của `simulation-service`; không phải repository hay cơ sở dữ liệu. |

**Mục tiêu và điều kiện trên app:** Người dùng chỉnh tham số cho một tỉnh trên bản đồ, bắt đầu mô phỏng và chuyển sang bước tải kết quả khi phiên hoàn tất. Tài khoản có quyền mô phỏng; app xác định được tỉnh và dữ liệu gốc, bộ điều chỉnh hợp lệ, mô hình sẵn sàng và hàng đợi tiếp nhận tác vụ. Kịch bản được tạo mới cho bộ tham số đang chỉnh.

**Kịch bản trên app:**

1. Người dùng chọn khu vực và Mô phỏng trên giao diện.
2. Giao diện gọi hàm "`MapSimulationMixin.startSimulationEdit()`" để mở bản nháp khi có quyền và dữ liệu.
3. Bộ xử lý trên app thực hiện các lời gọi "`MapSimulationMixin.pause()`", "`SimulationParam.baseOf(metrics)`" để dừng phát dự báo, xác định tỉnh, lấy gốc chỉnh sửa.
4. Bộ xử lý trên app gọi các hàm "`SimulationController.params()`", "`SimulationController.availability(modelVersionId)`" để lấy giới hạn tham số và khả năng chạy.
5. Bộ điều khiển gọi các hàm "`SimulationCatalogService.params()`", "`SimulationRunService.availability(modelVersionId)`" để kiểm tra danh mục và mức sẵn sàng.
6. Dịch vụ xử lý trả giới hạn và khả năng chạy cho bộ điều khiển.
7. Bộ điều khiển trả kết quả cho bộ xử lý trên app.
8. Bộ xử lý trên app trả tham số chỉnh sửa và khả năng chạy cho giao diện.
9. Người dùng điều chỉnh rồi chọn Bắt đầu trên giao diện.
10. Giao diện gọi hàm "`MapSimulationMixin.startSimulation()`" để khởi chạy với bộ điều chỉnh.
11. Bộ xử lý trên app gọi hàm "`SimulationController.availability(modelVersionId)`" để kiểm tra lại khả năng chạy.
12. Bộ điều khiển trả mô hình sẵn sàng cho bộ xử lý trên app.
13. Bộ xử lý trên app gọi hàm "`ScenarioController.create(user, request)`" để tạo kịch bản PROVINCE, giờ hiện tại, 24 giờ.
14. Bộ điều khiển gọi hàm "`ScenarioService.create(user, request)`" để kiểm tra và lưu kịch bản.
15. Dịch vụ xử lý gọi hàm "`SimulationScenarioRepository.insert(scenario)`" để ghi kịch bản hợp lệ.
16. Dịch vụ xử lý trả mã kịch bản đã tạo cho bộ điều khiển.
17. Bộ điều khiển trả kết quả lưu cho bộ xử lý trên app.
18. Bộ xử lý trên app gọi hàm "`ScenarioController.run(user, id, request)`" để yêu cầu chạy kịch bản.
19. Bộ điều khiển gọi hàm "`SimulationRunService.run(user, scenarioId, request)`" để kiểm tra quyền, mô hình và tiếp nhận phiên.
20. Dịch vụ xử lý gọi hàm "`SimulationSessionRepository.insert(session)`" để tạo phiên mô phỏng ở trạng thái QUEUED.
21. Dịch vụ xử lý gọi hàm "`SimulationExecutionService.execute(sessionId)`" để giao thực thi nền.
22. Dịch vụ xử lý trả mã phiên và trạng thái ban đầu cho bộ điều khiển.
23. Bộ điều khiển trả phiên đã tiếp nhận cho bộ xử lý trên app.
24. Bộ xử lý trên app trả trạng thái chờ và tiến độ cho giao diện.
25. Tác vụ nền gọi các hàm "`SimulationSessionRepository.findById(sessionId)`", "`SimulationSessionRepository.markRunning(...)`" để đọc phiên và cập nhật RUNNING.
26. Tác vụ nền gọi hàm "`HourlyForecastRepository.findRange(...)`" để đọc dữ liệu dự báo đầy đủ để dựng đường nền.
27. Kho dữ liệu trả dữ liệu đường nền cho tác vụ nền.
28. Tác vụ nền thực hiện lời gọi "`SimulationExecutionServiceImpl.buildRequest(session, baseline)`" để dựng đầu vào mô phỏng.
29. Tác vụ nền gọi hàm "`AiEngineClient.simulate(request)`" để suy luận mô phỏng.
30. Dịch vụ ai-engine trả chuỗi kết quả mô phỏng cho tác vụ nền.
31. Tác vụ nền gọi các hàm "`SimulationResultRepository.insert(results)`", "`SimulationSessionRepository.markCompleted(...)`" để lưu kết quả và cập nhật phiên COMPLETED.
32. Bộ xử lý trên app gọi hàm "`SessionController.get(user, id)`" để lấy trạng thái phiên.
33. Bộ điều khiển gọi hàm "`SessionService.get(user, id)`" để kiểm tra truy cập và đọc phiên.
34. Dịch vụ xử lý gọi hàm "`SimulationSessionRepository.findById(id)`" để đọc phiên.
35. Dịch vụ xử lý trả phiên COMPLETED và tiến độ hoàn tất cho bộ điều khiển.
36. Bộ điều khiển trả phiên mô phỏng đã hoàn tất cho bộ xử lý trên app.
37. Bộ xử lý trên app trả trạng thái mô phỏng hoàn tất cho giao diện.
38. Bộ xử lý trên app thực hiện lời gọi "`MapSimulationMixin._loadResult(token, session)`" để tải chuỗi kết quả mô phỏng của phiên đã hoàn tất.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền mô phỏng trên app
    participant UI as «boundary» Bản đồ / bảng mô phỏng
    participant M as «control» MapSimulationMixin / WeatherMapService
    participant C as «control» SimulationController / ScenarioController / SessionController
    participant S as «control» SimulationCatalogService / ScenarioService / SimulationRunService / SessionService
    participant D as Repository / weather_db
    participant W as «control» Tác vụ SimulationExecutionService
    participant AI as «service» ai-engine
    U->>UI: Chọn khu vực và Mô phỏng
    UI->>M: MapSimulationMixin.startSimulationEdit()
    M->>M: MapSimulationMixin.pause()#59; SimulationParam.baseOf(metrics)
    M->>C: SimulationController.params()#59; SimulationController.availability(modelVersionId)
    C->>S: SimulationCatalogService.params()#59; SimulationRunService.availability(modelVersionId)
    S-->>C: Giới hạn và khả năng chạy
    C-->>M: Kết quả
    M-->>UI: Tham số chỉnh sửa và khả năng chạy
    U->>UI: Điều chỉnh rồi chọn Bắt đầu
    UI->>M: MapSimulationMixin.startSimulation()
    M->>C: SimulationController.availability(modelVersionId)
    C-->>M: Mô hình sẵn sàng
    M->>C: ScenarioController.create(user, request)
    C->>S: ScenarioService.create(user, request)
    S->>D: SimulationScenarioRepository.insert(scenario)
    S-->>C: Mã kịch bản đã tạo
    C-->>M: Kết quả lưu
    M->>C: ScenarioController.run(user, id, request)
    C->>S: SimulationRunService.run(user, scenarioId, request)
    S->>D: SimulationSessionRepository.insert(session)
    S-)W: SimulationExecutionService.execute(sessionId)
    S-->>C: Mã phiên và trạng thái ban đầu
    C-->>M: Phiên đã tiếp nhận
    M-->>UI: Trạng thái chờ và tiến độ
    W->>D: SimulationSessionRepository.findById(sessionId)#59; SimulationSessionRepository.markRunning(...)
    W->>D: HourlyForecastRepository.findRange(...)
    D-->>W: Dữ liệu đường nền
    W->>W: SimulationExecutionServiceImpl.buildRequest(session, baseline)
    W->>AI: AiEngineClient.simulate(request)
    AI-->>W: Chuỗi kết quả mô phỏng
    W->>D: SimulationResultRepository.insert(results)#59; SimulationSessionRepository.markCompleted(...)
    M->>C: SessionController.get(user, id)
    C->>S: SessionService.get(user, id)
    S->>D: SimulationSessionRepository.findById(id)
    S-->>C: Phiên COMPLETED và tiến độ hoàn tất
    C-->>M: Phiên mô phỏng đã hoàn tất
    M-->>UI: Trạng thái mô phỏng hoàn tất
    M->>M: MapSimulationMixin._loadResult(token, session)
    Note over M,C: Tác vụ thực thi chạy trong nền; sơ đồ thể hiện lượt theo dõi nhận được trạng thái COMPLETED.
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng có quyền mô\nphỏng trên app" as U
participant "«boundary»\nBản đồ / bảng mô phỏng" as UI
participant "«control»\nMapSimulationMixin /\nWeatherMapService" as M
participant "«control»\nSimulationController /\nScenarioController /\nSessionController" as C
participant "«control»\nSimulationCatalogService /\nScenarioService /\nSimulationRunService /\nSessionService" as S
participant "Repository / weather_db" as D
participant "«control»\nTác vụ\nSimulationExecutionService" as W
participant "«service»\nai-engine" as AI
U -> UI : Chọn khu vực và Mô phỏng
UI -> M : MapSimulationMixin.startSimulationEdit()
activate M
M -> M : MapSimulationMixin.pause();\nSimulationParam.baseOf(metrics)
deactivate M
M -> C : SimulationController.params();\nSimulationController.availability(modelVersionId)
C -> S : SimulationCatalogService.params();\nSimulationRunService.availability(modelVersionId)
activate S
S --> C : Giới hạn và khả năng chạy
deactivate S
C --> M : Kết quả
M --> UI : Tham số chỉnh sửa và khả năng chạy
U -> UI : Điều chỉnh rồi chọn Bắt đầu
UI -> M : MapSimulationMixin.startSimulation()
M -> C : SimulationController.availability(modelVersionId)
activate C
C --> M : Mô hình sẵn sàng
deactivate C
M -> C : ScenarioController.create(user, request)
C -> S : ScenarioService.create(user, request)
S -> D : SimulationScenarioRepository.insert(scenario)
S --> C : Mã kịch bản đã tạo
C --> M : Kết quả lưu
M -> C : ScenarioController.run(user, id, request)
C -> S : SimulationRunService.run(user, scenarioId, request)
S -> D : SimulationSessionRepository.insert(session)
S ->> W : SimulationExecutionService.execute(sessionId)
S --> C : Mã phiên và trạng thái ban đầu
C --> M : Phiên đã tiếp nhận
M --> UI : Trạng thái chờ và tiến độ
W -> D : SimulationSessionRepository.findById(sessionId);\nSimulationSessionRepository.markRunning(...)
W -> D : HourlyForecastRepository.findRange(...)
activate D
D --> W : Dữ liệu đường nền
deactivate D
activate W
W -> W : SimulationExecutionServiceImpl.buildRequest(session, baseline)
deactivate W
W -> AI : AiEngineClient.simulate(request)
activate AI
AI --> W : Chuỗi kết quả mô phỏng
deactivate AI
W -> D : SimulationResultRepository.insert(results);\nSimulationSessionRepository.markCompleted(...)
M -> C : SessionController.get(user, id)
C -> S : SessionService.get(user, id)
S -> D : SimulationSessionRepository.findById(id)
S --> C : Phiên COMPLETED và tiến độ hoàn tất
C --> M : Phiên mô phỏng đã hoàn tất
M --> UI : Trạng thái mô phỏng hoàn tất
activate M
M -> M : MapSimulationMixin._loadResult(token, session)
deactivate M
note over M,C : Tác vụ thực thi chạy trong nền; sơ đồ thể hiện lượt theo dõi nhận\nđược trạng thái COMPLETED.
@enduml
```

**Kết quả trên app:** App tạo kịch bản theo tỉnh trong 24 giờ, nhận phiên COMPLETED và bắt đầu tải chuỗi kết quả mô phỏng của phiên.

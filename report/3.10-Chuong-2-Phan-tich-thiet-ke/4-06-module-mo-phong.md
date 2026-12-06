### 4.6. Module tạo và chạy kịch bản mô phỏng thời tiết

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.6 cùng biểu đồ hoạt động tại mục 3.6. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.6.

**Phạm vi đối chiếu với use case:** Hình mô tả luồng lưu kịch bản rồi yêu cầu chạy tại mục 2.6, gồm kiểm tra quyền, mô hình, hàng đợi và thực thi nền. Mô hình sẵn sàng là điều kiện của bước chạy, không phải điều kiện để lưu kịch bản. Nhánh đề xuất qua trợ lý của mục 2.6 được chi tiết hóa ở mục 4.13.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện mô phỏng: biểu mẫu chọn vùng, thời gian và điều chỉnh tham số; thao tác lưu, chạy kịch bản và phần theo dõi trạng thái phiên trước khi mở kết quả. |
| C | **Control** | Tầng API của `simulation-service` | `ScenarioController`, `SessionController`, `SimulationController`: nhận yêu cầu lưu kịch bản, chạy, theo dõi phiên và lấy danh mục. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ScenarioService`, `SimulationRunService`; phối hợp `SessionService`, `SimulationCatalogService`, `BaselineService`, `EngineStatusService` tùy thao tác. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `SimulationScenarioRepository` → `simulation_scenarios`; `SimulationSessionRepository` → `simulation_sessions`; `SimulationResultRepository` → `simulation_results`; `AiModelVersionRepository` → `ai_model_versions`. Dữ liệu tham chiếu/đường nền được đọc từ `administrative_boundaries`, `meteorological_zones`, `hourly_forecasts` qua repository tương ứng. |
| W | **Control** | Tác vụ nghiệp vụ bất đồng bộ trong `simulation-service` | `SimulationExecutionServiceImpl`, thực thi qua executor mô phỏng; cập nhật phiên và lưu kết quả. Đây là tác vụ bên trong dịch vụ Java, không phải một máy chủ độc lập. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` trong kiến trúc hệ thống | Máy chủ Python FastAPI thực hiện suy luận mô phỏng, được gọi qua client HTTP của `simulation-service`; không phải repository hay cơ sở dữ liệu. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Lưu kịch bản và khởi chạy phiên mô phỏng bằng mô hình SIMULATION đã sẵn sàng. Người dùng có quyền RESEARCHER hoặc ADMIN; thao tác chạy cần quyền truy cập kịch bản, phiên bản mô hình phù hợp và ai-engine đã nạp mô hình.

**Kịch bản trên web:**

1. Người dùng chọn vùng, thời gian và điều chỉnh tham số trên giao diện mô phỏng.
2. Giao diện mô phỏng gọi hàm "`ScenarioController.create(user, request)`" để lưu kịch bản kèm JWT.
3. Bộ điều khiển gọi hàm "`ScenarioService.create(user, request)`" để kiểm tra quyền và nội dung kịch bản.
4. Dịch vụ xử lý gọi hàm "`SimulationScenarioRepository.insert(scenario)`" để xác định vùng ảnh hưởng và lưu kịch bản hợp lệ.
5. Kho dữ liệu trả kịch bản đã lưu cho dịch vụ xử lý.
6. Dịch vụ xử lý trả thông tin kịch bản cho bộ điều khiển.
7. Bộ điều khiển trả mã kịch bản về giao diện mô phỏng.
8. Người dùng chọn Chạy mô phỏng trên giao diện mô phỏng.
9. Giao diện mô phỏng gọi hàm "`ScenarioController.run(user, id, request)`" để yêu cầu chạy kịch bản.
10. Bộ điều khiển gọi hàm "`SimulationRunService.run(user, scenarioId, request)`" để kiểm tra chủ sở hữu và mô hình sẵn sàng.
11. Dịch vụ xử lý gọi các hàm "`SimulationScenarioRepository.findById(id)`", "`AiModelVersionRepository.findFirstByPurposeAndStatusOrderByDeployedAtDesc(...)`" để đọc kịch bản và phiên bản mô hình.
12. Kho dữ liệu trả dữ liệu kiểm tra cho dịch vụ xử lý.
13. Nếu không đủ quyền hoặc mô hình chưa sẵn sàng, dịch vụ xử lý thông báo từ chối khởi chạy cho bộ điều khiển.
14. Bộ điều khiển trả lý do không thể chạy về giao diện mô phỏng.
15. Giao diện mô phỏng giữ kịch bản để người dùng xử lý sau.
16. Nếu đủ điều kiện, dịch vụ xử lý gọi hàm "`SimulationSessionRepository.insert(session)`" để tạo phiên QUEUED.
17. Kho dữ liệu trả mã phiên cho dịch vụ xử lý.
18. Dịch vụ xử lý gọi hàm "`SimulationExecutionService.execute(sessionId)`" để giao thực thi phiên trong nền.
19. Nếu hàng đợi từ chối tác vụ, dịch vụ xử lý gọi hàm "`SimulationSessionRepository.deleteById(sessionId)`" để xóa phiên vừa tạo.
20. Dịch vụ xử lý trả lỗi hàng đợi đầy cho bộ điều khiển.
21. Bộ điều khiển thông báo không tiếp nhận phiên về giao diện mô phỏng.
22. Nếu tác vụ được tiếp nhận, dịch vụ xử lý trả mã phiên và trạng thái ban đầu cho bộ điều khiển.
23. Bộ điều khiển trả kết quả khởi chạy về giao diện mô phỏng.
24. Trong quá trình thực thi nền, tác vụ thực thi mô phỏng gọi các hàm "`SimulationSessionRepository.findById(sessionId)`", "`SimulationSessionRepository.markRunning(...)`" để đọc phiên và cập nhật RUNNING.
25. Tác vụ thực thi mô phỏng gọi các hàm "`HourlyForecastRepository.findRange(...)`", "`ForecastArchiveRepository.findCandidates(...)`", "`ObservedWeatherHistoryRepository.findHourly(...)`" để đọc dữ liệu đường nền.
26. Kho dữ liệu trả dữ liệu đường nền cho tác vụ SimulationExecutionService.
27. Tác vụ thực thi mô phỏng thực hiện lời gọi "`SimulationExecutionServiceImpl.buildRequest(session, baseline)`" để dựng đầu vào mô phỏng.
28. Tác vụ thực thi mô phỏng gọi hàm "`AiEngineClient.simulate(request)`" để yêu cầu mô phỏng.
29. Nếu suy luận thành công, ai-engine trả chuỗi kết quả cho tác vụ SimulationExecutionService.
30. Tác vụ thực thi mô phỏng gọi các hàm "`SimulationResultRepository.insert(results)`", "`SimulationSessionRepository.markCompleted(...)`" để lưu kết quả, cập nhật COMPLETED.
31. Nếu suy luận thất bại, ai-engine trả lỗi hoặc phản hồi không hợp lệ cho tác vụ SimulationExecutionService.
32. Tác vụ thực thi mô phỏng gọi hàm "`SimulationSessionRepository.markFailed(...)`" để cập nhật FAILED và lý do.
33. Song song với việc thực thi nền, giao diện mô phỏng gọi hàm "`SessionController.get(user, id)`" để lấy trạng thái phiên.
34. Bộ điều khiển gọi hàm "`SessionService.get(user, id)`" để lấy phiên được phép truy cập.
35. Dịch vụ xử lý gọi hàm "`SimulationSessionRepository.findById(id)`" để đọc trạng thái phiên.
36. Kho dữ liệu trả trạng thái và tiến độ cho dịch vụ xử lý.
37. Dịch vụ xử lý trả thông tin phiên cho bộ điều khiển.
38. Bộ điều khiển trả thông tin cập nhật phiên về giao diện mô phỏng.
39. Nếu giao diện còn mở và nhận được trạng thái COMPLETED hoặc FAILED, giao diện mô phỏng mở kết quả hoặc thông báo lỗi mô phỏng cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện mô phỏng trên web
    participant C as «control» SimulationController / ScenarioController / SessionController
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
    alt Không đủ quyền hoặc mô hình chưa sẵn sàng
        S-->>C: Từ chối khởi chạy
        C-->>UI: Lý do không thể chạy
        UI-->>U: Giữ kịch bản để xử lý sau
    else Người dùng đủ quyền và mô hình sẵn sàng
        S->>D: SimulationSessionRepository.insert(session)
        D-->>S: Mã phiên
        S-)W: SimulationExecutionService.execute(sessionId)
        alt Hàng đợi từ chối tác vụ
            S->>D: SimulationSessionRepository.deleteById(sessionId)
            S-->>C: Lỗi hàng đợi đầy
            C-->>UI: Không tiếp nhận phiên
        else Tác vụ được tiếp nhận
            S-->>C: Mã phiên và trạng thái ban đầu
            C-->>UI: Kết quả khởi chạy
            par Thực thi nền
                W->>D: SimulationSessionRepository.findById(sessionId)#59; SimulationSessionRepository.markRunning(...)
                W->>D: HourlyForecastRepository.findRange(...)#59; ForecastArchiveRepository.findCandidates(...)#59; ObservedWeatherHistoryRepository.findHourly(...)
                D-->>W: Dữ liệu đường nền
                W->>W: SimulationExecutionServiceImpl.buildRequest(session, baseline)
                W->>AI: AiEngineClient.simulate(request)
                alt Suy luận thành công
                    AI-->>W: Chuỗi kết quả
                    W->>D: SimulationResultRepository.insert(results)#59; SimulationSessionRepository.markCompleted(...)
                else Suy luận thất bại
                    AI-->>W: Lỗi hoặc không có phản hồi hợp lệ
                    W->>D: SimulationSessionRepository.markFailed(...)
                end
            and Giao diện theo dõi trạng thái
                loop Giao diện còn theo dõi, phiên QUEUED hoặc RUNNING và chưa có lỗi tải
                    UI->>C: SessionController.get(user, id)
                    C->>S: SessionService.get(user, id)
                    S->>D: SimulationSessionRepository.findById(id)
                    D-->>S: Trạng thái và tiến độ
                    S-->>C: Thông tin phiên
                    C-->>UI: Cập nhật phiên
                end
            end
            Note over UI,C: Lỗi tải trạng thái thì dừng hỏi và cho tải lại; rời màn hình thì dừng theo dõi
            opt Giao diện còn mở và nhận được trạng thái COMPLETED hoặc FAILED
                UI-->>U: Mở kết quả hoặc thông báo lỗi mô phỏng
            end
        end
    end
```

**Hình 25a: Biểu đồ tuần tự module tạo và chạy kịch bản mô phỏng thời tiết trên web**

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
participant "«control»\nSimulationController /\nScenarioController /\nSessionController" as C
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
alt Không đủ quyền hoặc mô hình chưa sẵn sàng
    S --> C : Từ chối khởi chạy
    C --> UI : Lý do không thể chạy
    UI --> U : Giữ kịch bản để xử lý sau
else Người dùng đủ quyền và mô hình sẵn sàng
    S -> D : SimulationSessionRepository.insert(session)
    activate D
    D --> S : Mã phiên
    deactivate D
    S ->> W : SimulationExecutionService.execute(sessionId)
    alt Hàng đợi từ chối tác vụ
        S -> D : SimulationSessionRepository.deleteById(sessionId)
        S --> C : Lỗi hàng đợi đầy
        C --> UI : Không tiếp nhận phiên
    else Tác vụ được tiếp nhận
        S --> C : Mã phiên và trạng thái ban đầu
        C --> UI : Kết quả khởi chạy
        par Thực thi nền
            W -> D : SimulationSessionRepository.findById(sessionId);\nSimulationSessionRepository.markRunning(...)
            W -> D : HourlyForecastRepository.findRange(...);\nForecastArchiveRepository.findCandidates(...);\nObservedWeatherHistoryRepository.findHourly(...)
            activate D
            D --> W : Dữ liệu đường nền
            deactivate D
            activate W
            W -> W : SimulationExecutionServiceImpl.buildRequest(session, baseline)
            deactivate W
            W -> AI : AiEngineClient.simulate(request)
            alt Suy luận thành công
                AI --> W : Chuỗi kết quả
                W -> D : SimulationResultRepository.insert(results);\nSimulationSessionRepository.markCompleted(...)
            else Suy luận thất bại
                AI --> W : Lỗi hoặc không có phản hồi hợp lệ
                W -> D : SimulationSessionRepository.markFailed(...)
            end
        else Giao diện theo dõi trạng thái
            loop Giao diện còn theo dõi, phiên QUEUED hoặc RUNNING và chưa có lỗi\ntải
                UI -> C : SessionController.get(user, id)
                C -> S : SessionService.get(user, id)
                S -> D : SimulationSessionRepository.findById(id)
                activate D
                D --> S : Trạng thái và tiến độ
                deactivate D
                S --> C : Thông tin phiên
                C --> UI : Cập nhật phiên
            end
        end
        note over UI,C : Lỗi tải trạng thái thì dừng hỏi và cho tải lại; rời màn hình thì\ndừng theo dõi
        opt Giao diện còn mở và nhận được trạng thái COMPLETED hoặc FAILED
            UI --> U : Mở kết quả hoặc thông báo lỗi mô phỏng
        end
    end
end
@enduml
```

**Kết quả:** Tách biệt rõ kịch bản đã lưu, yêu cầu được tiếp nhận và phiên hoàn tất; không coi phản hồi khởi chạy là kết quả mô phỏng. Giao diện dừng hỏi khi phiên kết thúc, khi tải trạng thái thất bại hoặc khi rời màn hình; lỗi tải trạng thái được hiển thị để người dùng tải lại.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `MapDetailSheetWidget`, `MapSimulationActionsWidget`, `MapSimulationEditorSheet`: Mô phỏng từ bảng thông tin Bản đồ. |
| M | **Control** | Xử lý và giao tiếp API phía app | `WeatherMapRepositories` với `MapSimulationMixin`, `WeatherMapService`. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | Tầng API của `simulation-service` | `ScenarioController`, `SessionController`, `SimulationController`: nhận yêu cầu lưu kịch bản, chạy, theo dõi phiên và lấy danh mục. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ScenarioService`, `SimulationRunService`; phối hợp `SessionService`, `SimulationCatalogService`, `BaselineService`, `EngineStatusService` tùy thao tác. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `SimulationScenarioRepository` → `simulation_scenarios`; `SimulationSessionRepository` → `simulation_sessions`; `SimulationResultRepository` → `simulation_results`; `AiModelVersionRepository` → `ai_model_versions`. Dữ liệu tham chiếu/đường nền được đọc từ `administrative_boundaries`, `meteorological_zones`, `hourly_forecasts` qua repository tương ứng. |
| W | **Control** | Tác vụ nghiệp vụ bất đồng bộ trong `simulation-service` | `SimulationExecutionServiceImpl`, thực thi qua executor mô phỏng; cập nhật phiên và lưu kết quả. Đây là tác vụ bên trong dịch vụ Java, không phải một máy chủ độc lập. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` trong kiến trúc hệ thống | Máy chủ Python FastAPI thực hiện suy luận mô phỏng, được gọi qua client HTTP của `simulation-service`; không phải repository hay cơ sở dữ liệu. |

**Mục tiêu và điều kiện trên app:** Tài khoản RESEARCHER hoặc ADMIN chọn khu vực có số liệu và xác định được tỉnh. App tự tạo kịch bản theo tỉnh trong 24 giờ; mô hình và dịch vụ suy luận phải sẵn sàng khi chạy.

**Kịch bản trên app:**

1. Người dùng chọn khu vực và Mô phỏng trên giao diện mô phỏng trên bản đồ.
2. Giao diện mô phỏng trên app gọi hàm "`MapSimulationMixin.startSimulationEdit()`" để mở bản nháp khi có quyền và dữ liệu.
3. Bộ xử lý mô phỏng trên app thực hiện các lời gọi "`MapSimulationMixin.pause()`", "`SimulationParam.baseOf(metrics)`" để dừng phát dự báo, xác định tỉnh, lấy gốc chỉnh sửa.
4. Bộ xử lý mô phỏng trên app gọi các hàm "`SimulationController.params()`", "`SimulationController.availability(modelVersionId)`" để lấy giới hạn tham số và khả năng chạy.
5. Bộ điều khiển gọi các hàm "`SimulationCatalogService.params()`", "`SimulationRunService.availability(modelVersionId)`" để kiểm tra danh mục và mức sẵn sàng.
6. Dịch vụ quản lý kịch bản và phiên mô phỏng trả giới hạn và khả năng chạy cho bộ điều khiển mô phỏng.
7. Bộ điều khiển mô phỏng trả kết quả cho bộ xử lý mô phỏng trên app.
8. Bộ xử lý mô phỏng trên app trả tham số chỉnh sửa và lý do chưa sẵn sàng nếu có cho giao diện mô phỏng trên bản đồ.
9. Người dùng điều chỉnh rồi chọn Bắt đầu trên giao diện mô phỏng trên bản đồ.
10. Giao diện mô phỏng trên app gọi hàm "`MapSimulationMixin.startSimulation()`" để khởi chạy với bộ điều chỉnh.
11. Bộ xử lý mô phỏng trên app gọi hàm "`SimulationController.availability(modelVersionId)`" để kiểm tra lại khả năng chạy.
12. Bộ điều khiển mô phỏng trả khả dụng hoặc lý do từ chối cho bộ xử lý mô phỏng trên app.
13. Nếu chưa có điều chỉnh hoặc chưa sẵn sàng, bộ xử lý mô phỏng trên app trả phản hồi để giao diện mô phỏng trên bản đồ giữ bản nháp, không khởi chạy.
14. Nếu chưa có mã kịch bản cho bộ tham số này, bộ xử lý mô phỏng trên app gọi hàm "`ScenarioController.create(user, request)`" để tạo kịch bản PROVINCE, giờ hiện tại, 24 giờ.
15. Bộ điều khiển gọi hàm "`ScenarioService.create(user, request)`" để kiểm tra và lưu kịch bản.
16. Dịch vụ xử lý gọi hàm "`SimulationScenarioRepository.insert(scenario)`" để ghi kịch bản hợp lệ.
17. Dịch vụ quản lý kịch bản và phiên mô phỏng trả mã kịch bản hoặc lỗi cho bộ điều khiển mô phỏng.
18. Bộ điều khiển mô phỏng trả kết quả lưu cho bộ xử lý mô phỏng trên app.
19. Nếu không tạo được kịch bản, bộ xử lý mô phỏng trên app trả phản hồi để giao diện mô phỏng trên bản đồ hiển thị lỗi tạo kịch bản, giữ bản nháp.
20. Nếu có mã kịch bản, bộ xử lý mô phỏng trên app gọi hàm "`ScenarioController.run(user, id, request)`" để yêu cầu chạy kịch bản.
21. Bộ điều khiển gọi hàm "`SimulationRunService.run(user, scenarioId, request)`" để kiểm tra quyền, mô hình và tiếp nhận phiên.
22. Dịch vụ xử lý gọi hàm "`SimulationSessionRepository.insert(session)`" để tạo phiên QUEUED nếu đủ điều kiện.
23. Nếu đã tạo phiên QUEUED, dịch vụ xử lý gọi hàm "`SimulationExecutionService.execute(sessionId)`" để giao thực thi nền.
24. Nếu hàng đợi từ chối sau khi tạo phiên, dịch vụ xử lý gọi hàm "`SimulationSessionRepository.deleteById(sessionId)`" để xóa phiên vừa tạo.
25. Nếu không tiếp nhận hoặc hàng đợi từ chối, dịch vụ quản lý kịch bản và phiên mô phỏng trả lý do không tiếp nhận cho bộ điều khiển mô phỏng.
26. Bộ điều khiển mô phỏng trả lỗi khởi chạy cho bộ xử lý mô phỏng trên app.
27. Bộ xử lý mô phỏng trên app trả phản hồi để giao diện mô phỏng trên bản đồ báo lỗi, cho thử lại hoặc chỉnh tham số.
28. Nếu tiếp nhận thành công, dịch vụ quản lý kịch bản và phiên mô phỏng trả mã phiên và trạng thái ban đầu cho bộ điều khiển mô phỏng.
29. Bộ điều khiển mô phỏng trả phiên đã tiếp nhận cho bộ xử lý mô phỏng trên app.
30. Bộ xử lý mô phỏng trên app trả trạng thái chờ và tiến độ cho giao diện mô phỏng trên bản đồ.
31. Trong luồng backend thực thi chạy song song, tác vụ thực thi mô phỏng gọi các hàm "`SimulationSessionRepository.findById(sessionId)`", "`SimulationSessionRepository.markRunning(...)`" để đọc phiên và cập nhật RUNNING.
32. Tác vụ thực thi mô phỏng gọi các hàm "`HourlyForecastRepository.findRange(...)`", "`ForecastArchiveRepository.findCandidates(...)`", "`ObservedWeatherHistoryRepository.findHourly(...)`" để đọc dữ liệu đường nền.
33. Kho dữ liệu trả dữ liệu đường nền cho tác vụ thực thi mô phỏng.
34. Tác vụ thực thi mô phỏng thực hiện lời gọi "`SimulationExecutionServiceImpl.buildRequest(session, baseline)`" để dựng đầu vào mô phỏng.
35. Tác vụ thực thi mô phỏng gọi hàm "`AiEngineClient.simulate(request)`" để suy luận mô phỏng.
36. Máy chủ suy luận AI trả kết quả hoặc lỗi cho tác vụ thực thi mô phỏng.
37. Tác vụ thực thi mô phỏng gọi các hàm "`SimulationResultRepository.insert(results)`", "`SimulationSessionRepository.markCompleted(...)`", "`SimulationSessionRepository.markFailed(...)`" để lưu kết quả COMPLETED hoặc lý do FAILED.
38. Khi app còn theo dõi và phiên chưa kết thúc, bộ xử lý mô phỏng trên app gọi hàm "`SessionController.get(user, id)`" để lấy trạng thái phiên.
39. Bộ điều khiển gọi hàm "`SessionService.get(user, id)`" để kiểm tra truy cập và đọc phiên.
40. Dịch vụ xử lý gọi hàm "`SimulationSessionRepository.findById(id)`" để đọc phiên.
41. Dịch vụ quản lý kịch bản và phiên mô phỏng trả trạng thái và tiến độ cho bộ điều khiển mô phỏng.
42. Bộ điều khiển mô phỏng trả kết quả trạng thái cho bộ xử lý mô phỏng trên app.
43. Bộ xử lý mô phỏng trên app trả phản hồi để giao diện mô phỏng trên bản đồ cập nhật tiến độ hoặc lỗi phiên.
44. Nếu phiên hoàn tất và app còn theo dõi, bộ xử lý mô phỏng trên app thực hiện lời gọi "`MapSimulationMixin._loadResult(token, session)`" để tải chuỗi kết quả theo mục 4.7.
45. Nếu người dùng chọn Dừng mô phỏng khi còn ở chế độ mô phỏng, người dùng dừng mô phỏng trên giao diện mô phỏng trên bản đồ.
46. Giao diện mô phỏng trên app gọi hàm "`MapSimulationMixin.cancelSimulation()`" để bỏ bản nháp và dừng bộ theo dõi / phát.
47. Bộ xử lý mô phỏng trên app trả phản hồi để giao diện mô phỏng trên bản đồ trở về bản đồ thời tiết.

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
    M-->>UI: Tham số chỉnh sửa và lý do chưa sẵn sàng nếu có
    U->>UI: Điều chỉnh rồi chọn Bắt đầu
    UI->>M: MapSimulationMixin.startSimulation()
    M->>C: SimulationController.availability(modelVersionId)
    C-->>M: Khả dụng hoặc lý do từ chối
    alt Chưa có điều chỉnh hoặc chưa sẵn sàng
        M-->>UI: Giữ bản nháp, không khởi chạy
    else Đủ điều kiện phía app
        opt Chưa có mã kịch bản cho bộ tham số này
            M->>C: ScenarioController.create(user, request)
            C->>S: ScenarioService.create(user, request)
            S->>D: SimulationScenarioRepository.insert(scenario)
            S-->>C: Mã kịch bản hoặc lỗi
            C-->>M: Kết quả lưu
        end
        opt Không tạo được kịch bản
            M-->>UI: Hiển thị lỗi tạo kịch bản, giữ bản nháp
        end
        opt Có mã kịch bản
            M->>C: ScenarioController.run(user, id, request)
            C->>S: SimulationRunService.run(user, scenarioId, request)
            S->>D: SimulationSessionRepository.insert(session)
            opt Đã tạo phiên QUEUED
                S-)W: SimulationExecutionService.execute(sessionId)
            end
            alt Không tiếp nhận hoặc hàng đợi từ chối
                opt Hàng đợi từ chối sau khi tạo phiên
                    S->>D: SimulationSessionRepository.deleteById(sessionId)
                end
                S-->>C: Lý do không tiếp nhận
                C-->>M: Lỗi khởi chạy
                M-->>UI: Báo lỗi, cho thử lại hoặc chỉnh tham số
            else Tiếp nhận thành công
                S-->>C: Mã phiên và trạng thái ban đầu
                C-->>M: Phiên đã tiếp nhận
                M-->>UI: Trạng thái chờ và tiến độ
                par Backend thực thi
                    W->>D: SimulationSessionRepository.findById(sessionId)#59; SimulationSessionRepository.markRunning(...)
                    W->>D: HourlyForecastRepository.findRange(...)#59; ForecastArchiveRepository.findCandidates(...)#59; ObservedWeatherHistoryRepository.findHourly(...)
                    D-->>W: Dữ liệu đường nền
                    W->>W: SimulationExecutionServiceImpl.buildRequest(session, baseline)
                    W->>AI: AiEngineClient.simulate(request)
                    AI-->>W: Kết quả hoặc lỗi
                    W->>D: SimulationResultRepository.insert(results)#59; SimulationSessionRepository.markCompleted(...)#59; SimulationSessionRepository.markFailed(...)
                and App theo dõi phiên
                    loop App còn theo dõi và phiên chưa kết thúc
                        M->>C: SessionController.get(user, id)
                        C->>S: SessionService.get(user, id)
                        S->>D: SimulationSessionRepository.findById(id)
                        S-->>C: Trạng thái và tiến độ
                        C-->>M: Kết quả trạng thái
                        M-->>UI: Cập nhật tiến độ hoặc lỗi phiên
                    end
                    Note over M,C: Lỗi mạng tạm thời thì hỏi lại ở nhịp sau
                end
                opt Phiên hoàn tất và app còn theo dõi
                    M->>M: MapSimulationMixin._loadResult(token, session)
                end
            end
        end
    end
    opt Người dùng chọn Dừng mô phỏng khi còn ở chế độ mô phỏng
        U->>UI: Dừng mô phỏng
        UI->>M: MapSimulationMixin.cancelSimulation()
        M-->>UI: Trở về bản đồ thời tiết
        Note over M,C: Không gửi yêu cầu hủy tác vụ backend
    end
```

**Hình 25b: Biểu đồ tuần tự tạo và chạy kịch bản mô phỏng thời tiết trên ứng dụng di động**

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
M --> UI : Tham số chỉnh sửa và lý do chưa sẵn sàng\nnếu có
U -> UI : Điều chỉnh rồi chọn Bắt đầu
UI -> M : MapSimulationMixin.startSimulation()
M -> C : SimulationController.availability(modelVersionId)
activate C
C --> M : Khả dụng hoặc lý do từ chối
deactivate C
alt Chưa có điều chỉnh hoặc chưa sẵn sàng
    M --> UI : Giữ bản nháp, không khởi chạy
else Đủ điều kiện phía app
    opt Chưa có mã kịch bản cho bộ tham số này
        M -> C : ScenarioController.create(user, request)
        C -> S : ScenarioService.create(user, request)
        S -> D : SimulationScenarioRepository.insert(scenario)
        S --> C : Mã kịch bản hoặc lỗi
        C --> M : Kết quả lưu
    end
    opt Không tạo được kịch bản
        M --> UI : Hiển thị lỗi tạo kịch bản, giữ bản nháp
    end
    opt Có mã kịch bản
        M -> C : ScenarioController.run(user, id, request)
        C -> S : SimulationRunService.run(user, scenarioId, request)
        S -> D : SimulationSessionRepository.insert(session)
        opt Đã tạo phiên QUEUED
            S ->> W : SimulationExecutionService.execute(sessionId)
        end
        alt Không tiếp nhận hoặc hàng đợi từ chối
            opt Hàng đợi từ chối sau khi tạo phiên
                S -> D : SimulationSessionRepository.deleteById(sessionId)
            end
            S --> C : Lý do không tiếp nhận
            C --> M : Lỗi khởi chạy
            M --> UI : Báo lỗi, cho thử lại hoặc chỉnh tham số
        else Tiếp nhận thành công
            S --> C : Mã phiên và trạng thái ban đầu
            C --> M : Phiên đã tiếp nhận
            M --> UI : Trạng thái chờ và tiến độ
            par Backend thực thi
                W -> D : SimulationSessionRepository.findById(sessionId);\nSimulationSessionRepository.markRunning(...)
                W -> D : HourlyForecastRepository.findRange(...);\nForecastArchiveRepository.findCandidates(...);\nObservedWeatherHistoryRepository.findHourly(...)
                activate D
                D --> W : Dữ liệu đường nền
                deactivate D
                activate W
                W -> W : SimulationExecutionServiceImpl.buildRequest(session, baseline)
                deactivate W
                W -> AI : AiEngineClient.simulate(request)
                activate AI
                AI --> W : Kết quả hoặc lỗi
                deactivate AI
                W -> D : SimulationResultRepository.insert(results);\nSimulationSessionRepository.markCompleted(...);\nSimulationSessionRepository.markFailed(...)
            else App theo dõi phiên
                loop App còn theo dõi và phiên chưa kết thúc
                    M -> C : SessionController.get(user, id)
                    C -> S : SessionService.get(user, id)
                    S -> D : SimulationSessionRepository.findById(id)
                    S --> C : Trạng thái và tiến độ
                    C --> M : Kết quả trạng thái
                    M --> UI : Cập nhật tiến độ hoặc lỗi phiên
                end
                note over M,C : Lỗi mạng tạm thời thì hỏi lại ở nhịp sau
            end
            opt Phiên hoàn tất và app còn theo dõi
                activate M
                M -> M : MapSimulationMixin._loadResult(token, session)
                deactivate M
            end
        end
    end
end
opt Người dùng chọn Dừng mô phỏng khi còn ở chế độ mô phỏng
    U -> UI : Dừng mô phỏng
    UI -> M : MapSimulationMixin.cancelSimulation()
    activate M
    M --> UI : Trở về bản đồ thời tiết
    deactivate M
    note over M,C : Không gửi yêu cầu hủy tác vụ backend
end
@enduml
```

**Kết quả trên app:** Phản hồi tiếp nhận chỉ có mã phiên và trạng thái ban đầu. Kết quả suy luận đến sau; app không coi đóng chế độ theo dõi là hủy phiên tại backend.

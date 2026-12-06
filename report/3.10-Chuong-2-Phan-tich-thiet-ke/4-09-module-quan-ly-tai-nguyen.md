### 4.9. Module quản lý nguồn dữ liệu và phiên bản mô hình AI

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.9 cùng biểu đồ hoạt động tại mục 3.9. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.9.

**Phạm vi đối chiếu với use case:** Hình chọn các tương tác cập nhật nguồn và chuyển trạng thái mô hình trong mục 2.9 để thể hiện thứ tự xử lý. Thêm phiên bản, đồng bộ ngay và xóa nguồn thuộc các luồng của mục 2.9, không được vẽ thành lời gọi riêng. Trạng thái quản lý đã lưu và khả năng suy luận thực tế được kiểm tra riêng.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện quản lý nguồn dữ liệu và mô hình AI dành cho quản trị viên: danh sách nguồn, danh sách phiên bản mô hình, biểu mẫu chỉnh sửa, thao tác chuyển trạng thái và phần đối chiếu trạng thái engine thực tế. |
| C | **Control** | Tầng API của `simulation-service` | `DataSourceController`, `ModelVersionController`: quản lý nguồn và phiên bản mô hình. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `DataSourceService`, `ModelVersionService`, phối hợp `EngineStatusService`: kiểm tra, cập nhật danh mục và đối chiếu trạng thái engine. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `WeatherDataSourceRepository` → `weather_data_sources`; `AiModelVersionRepository` → `ai_model_versions`; `RawWeatherIngestionRepository` → `raw_weather_ingestions` và `SimulationSessionRepository` → `simulation_sessions` phục vụ kiểm tra các ràng buộc liên quan. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` của hệ thống | Nhận yêu cầu nạp lại mô hình và cung cấp trạng thái suy luận qua HTTP. Nhãn trạng thái trong MongoDB và mô hình đang nạp ở tiến trình này là hai thông tin cần đối chiếu. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Cập nhật nguồn dữ liệu hoặc chuyển trạng thái phiên bản mô hình và kiểm tra mô hình thực tế đã nạp. Tài khoản ADMIN hợp lệ. Thông tin nguồn và mô hình đáp ứng quy tắc kiểm tra; triển khai cần đường dẫn artifact.

**Kịch bản trên web:**

1. Quản trị viên mở phần nguồn dữ liệu hoặc mô hình trên giao diện quản lý nguồn dữ liệu và mô hình AI.
2. Giao diện quản lý tài nguyên gọi các hàm "`DataSourceController.list()`" hoặc "`ModelVersionController.list(purpose, status)`" để lấy danh sách kèm JWT quản trị.
3. Bộ điều khiển gọi các hàm "`DataSourceService.list()`" hoặc "`ModelVersionService.list(purpose, status)`" để kiểm tra quyền và đọc danh mục.
4. Dịch vụ xử lý gọi các hàm "`WeatherDataSourceRepository.findAll(sort)`" hoặc "`AiModelVersionRepository.search(purpose, status)`" để truy vấn nguồn hoặc mô hình.
5. Kho dữ liệu trả danh sách hiện tại cho dịch vụ xử lý.
6. Dịch vụ xử lý trả dữ liệu danh mục cho bộ điều khiển.
7. Bộ điều khiển trả danh sách về giao diện quản lý nguồn dữ liệu và mô hình AI để hiển thị.
8. Quản trị viên nhập thay đổi và xác nhận trên giao diện quản lý nguồn dữ liệu và mô hình AI.
9. Giao diện quản lý tài nguyên gọi các hàm "`DataSourceController.update(code, request)`" hoặc "`DataSourceController.updateStatus(code, request)`" hoặc "`ModelVersionController.updateStatus(id, request)`" để yêu cầu lưu hoặc chuyển trạng thái.
10. Bộ điều khiển gọi các hàm "`DataSourceService.update(code, request)`" hoặc "`DataSourceService.updateStatus(code, status)`" hoặc "`ModelVersionService.updateStatus(id, status)`" để kiểm tra và xử lý cập nhật.
11. Nếu thông tin hoặc thao tác không hợp lệ, dịch vụ xử lý trả lỗi nghiệp vụ cho bộ điều khiển.
12. Bộ điều khiển trả thông báo về giao diện quản lý nguồn dữ liệu và mô hình AI, cho biết thay đổi bị từ chối không được ghi.
13. Giao diện quản lý nguồn dữ liệu và mô hình AI yêu cầu quản trị viên chỉnh sửa.
14. Nếu cập nhật nguồn dữ liệu hợp lệ, dịch vụ xử lý gọi các hàm "`WeatherDataSourceRepository.updateAdminFields(...)`" hoặc "`WeatherDataSourceRepository.updateStatus(...)`" để lưu thông tin hoặc trạng thái nguồn.
15. Kho dữ liệu trả nguồn sau cập nhật cho dịch vụ xử lý.
16. Dịch vụ xử lý trả kết quả lưu cho bộ điều khiển.
17. Bộ điều khiển trả danh sách nguồn đã cập nhật về giao diện quản lý nguồn dữ liệu và mô hình AI.
18. Nếu chuyển trạng thái mô hình hợp lệ, dịch vụ xử lý gọi hàm "`AiModelVersionRepository.save(model)`" để lưu trạng thái và thời điểm triển khai nếu có.
19. Nếu phiên bản mới được triển khai, dịch vụ xử lý gọi hàm "`AiModelVersionRepository.retireDeployed(...)`" để chuyển bản DEPLOYED khác cùng mục đích sang RETIRED.
20. Dịch vụ xử lý gọi hàm "`AiEngineClient.reloadModels()`" để yêu cầu nạp lại mô hình.
21. ai-engine trả kết quả gọi hoặc lỗi kết nối cho dịch vụ xử lý.
22. Dịch vụ xử lý thực hiện lời gọi "`EngineStatusService.invalidate()`" để vô hiệu hóa trạng thái engine đã đệm.
23. Dịch vụ xử lý trả thông tin phiên bản đã lưu cho bộ điều khiển.
24. Bộ điều khiển trả trạng thái quản lý đã cập nhật về giao diện quản lý nguồn dữ liệu và mô hình AI.
25. Giao diện quản lý tài nguyên gọi hàm "`ModelVersionController.engine()`" để kiểm tra trạng thái mô hình thực tế.
26. Bộ điều khiển gọi hàm "`ModelVersionService.engineStatus()`" để lấy trạng thái engine.
27. Dịch vụ xử lý gọi hàm "`AiEngineClient.health()`" để truy vấn khi cần làm mới.
28. ai-engine trả thông tin mô hình đã nạp hoặc tình trạng không khả dụng cho dịch vụ xử lý.
29. Dịch vụ xử lý trả trạng thái thực tế cho bộ điều khiển.
30. Bộ điều khiển trả thông tin đối chiếu về giao diện quản lý nguồn dữ liệu và mô hình AI.
31. Giao diện quản lý nguồn dữ liệu và mô hình AI hiển thị mô hình sẵn sàng hoặc cảnh báo cho quản trị viên.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện quản lý nguồn dữ liệu và mô hình AI trên web
    participant C as «control» DataSourceController / ModelVersionController
    participant S as «control» DataSourceService / ModelVersionService / EngineStatusService
    participant D as Repository / weather_db (Lifeline gộp)
    participant AI as «service» ai-engine
    U->>UI: Mở nguồn dữ liệu hoặc mô hình
    UI->>C: DataSourceController.list() / ModelVersionController.list(purpose, status)
    C->>S: DataSourceService.list() / ModelVersionService.list(purpose, status)
    S->>D: WeatherDataSourceRepository.findAll(sort) / AiModelVersionRepository.search(purpose, status)
    D-->>S: Danh sách hiện tại
    S-->>C: Dữ liệu danh mục
    C-->>UI: Hiển thị danh sách
    U->>UI: Nhập thay đổi và xác nhận
    UI->>C: DataSourceController.update(code, request) / DataSourceController.updateStatus(code, request) / ModelVersionController.updateStatus(id, request)
    C->>S: DataSourceService.update(code, request) / DataSourceService.updateStatus(code, status) / ModelVersionService.updateStatus(id, status)
    alt Thông tin hoặc thao tác không hợp lệ
        S-->>C: Lỗi nghiệp vụ
        C-->>UI: Thông báo, không ghi thay đổi bị từ chối
        UI-->>U: Yêu cầu chỉnh sửa
    else Cập nhật nguồn dữ liệu
        S->>D: WeatherDataSourceRepository.updateAdminFields(...) / WeatherDataSourceRepository.updateStatus(...)
        D-->>S: Nguồn sau cập nhật
        S-->>C: Kết quả lưu
        C-->>UI: Cập nhật danh sách nguồn
    else Chuyển trạng thái mô hình
        S->>D: AiModelVersionRepository.save(model)
        opt Phiên bản mới được triển khai
            S->>D: AiModelVersionRepository.retireDeployed(...)
        end
        S->>AI: AiEngineClient.reloadModels()
        AI-->>S: Kết quả gọi hoặc lỗi kết nối
        S->>S: EngineStatusService.invalidate()
        S-->>C: Thông tin phiên bản đã lưu
        C-->>UI: Cập nhật trạng thái quản lý
        UI->>C: ModelVersionController.engine()
        C->>S: ModelVersionService.engineStatus()
        S->>AI: AiEngineClient.health()
        AI-->>S: Mô hình đã nạp hoặc tình trạng không khả dụng
        S-->>C: Trạng thái thực tế
        C-->>UI: Thông tin đối chiếu
        UI-->>U: Hiển thị mô hình sẵn sàng hoặc cảnh báo
    end
```

**Hình 28a: Biểu đồ tuần tự module quản lý nguồn dữ liệu và phiên bản mô hình AI trên web**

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
participant "«boundary»\nGiao diện quản lý nguồn dữ\nliệu và mô hình AI trên web" as UI
participant "«control»\nDataSourceController /\nModelVersionController" as C
participant "«control»\nDataSourceService /\nModelVersionService /\nEngineStatusService" as S
participant "Repository / weather_db\n(Lifeline gộp)" as D
participant "«service»\nai-engine" as AI
U -> UI : Mở nguồn dữ liệu hoặc mô hình
UI -> C : DataSourceController.list() /\nModelVersionController.list(purpose, status)
C -> S : DataSourceService.list() /\nModelVersionService.list(purpose, status)
S -> D : WeatherDataSourceRepository.findAll(sort) /\nAiModelVersionRepository.search(purpose, status)
activate D
D --> S : Danh sách hiện tại
deactivate D
S --> C : Dữ liệu danh mục
C --> UI : Hiển thị danh sách
U -> UI : Nhập thay đổi và xác nhận
UI -> C : DataSourceController.update(code, request) /\nDataSourceController.updateStatus(code, request) /\nModelVersionController.updateStatus(id, request)
C -> S : DataSourceService.update(code, request) /\nDataSourceService.updateStatus(code, status) /\nModelVersionService.updateStatus(id, status)
alt Thông tin hoặc thao tác không hợp lệ
    S --> C : Lỗi nghiệp vụ
    C --> UI : Thông báo, không ghi thay đổi bị từ chối
    UI --> U : Yêu cầu chỉnh sửa
else Cập nhật nguồn dữ liệu
    S -> D : WeatherDataSourceRepository.updateAdminFields(...) /\nWeatherDataSourceRepository.updateStatus(...)
    activate D
    D --> S : Nguồn sau cập nhật
    deactivate D
    S --> C : Kết quả lưu
    C --> UI : Cập nhật danh sách nguồn
else Chuyển trạng thái mô hình
    S -> D : AiModelVersionRepository.save(model)
    opt Phiên bản mới được triển khai
        S -> D : AiModelVersionRepository.retireDeployed(...)
    end
    S -> AI : AiEngineClient.reloadModels()
    activate AI
    AI --> S : Kết quả gọi hoặc lỗi kết nối
    deactivate AI
    activate S
    S -> S : EngineStatusService.invalidate()
    deactivate S
    S --> C : Thông tin phiên bản đã lưu
    C --> UI : Cập nhật trạng thái quản lý
    UI -> C : ModelVersionController.engine()
    C -> S : ModelVersionService.engineStatus()
    S -> AI : AiEngineClient.health()
    activate AI
    AI --> S : Mô hình đã nạp hoặc tình trạng không khả\ndụng
    deactivate AI
    S --> C : Trạng thái thực tế
    C --> UI : Thông tin đối chiếu
    UI --> U : Hiển thị mô hình sẵn sàng hoặc cảnh báo
end
@enduml
```

**Kết quả:** Lưu cấu hình và trạng thái quản lý; tính sẵn sàng suy luận được xác minh riêng, không suy ra chỉ từ nhãn DEPLOYED.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `SourcesTab`, `ModelsTab`, các biểu mẫu và bảng chi tiết mobile: Nguồn và Model AI trong Dữ liệu & AI trên app. |
| M | **Control** | Xử lý và giao tiếp API phía app | Trạng thái các thẻ và `DataAiService`. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | Tầng API của `simulation-service` | `DataSourceController`, `ModelVersionController`: quản lý nguồn và phiên bản mô hình. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `DataSourceService`, `ModelVersionService`, phối hợp `EngineStatusService`: kiểm tra, cập nhật danh mục và đối chiếu trạng thái engine. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `WeatherDataSourceRepository` → `weather_data_sources`; `AiModelVersionRepository` → `ai_model_versions`; `RawWeatherIngestionRepository` → `raw_weather_ingestions` và `SimulationSessionRepository` → `simulation_sessions` phục vụ kiểm tra các ràng buộc liên quan. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` của hệ thống | Nhận yêu cầu nạp lại mô hình và cung cấp trạng thái suy luận qua HTTP. Nhãn trạng thái trong MongoDB và mô hình đang nạp ở tiến trình này là hai thông tin cần đối chiếu. |

**Mục tiêu và điều kiện trên app:** Tài khoản nghiên cứu hoặc quản trị được mở Dữ liệu & AI. Chỉ quản trị viên có các thao tác thay đổi nguồn và mô hình.

**Kịch bản trên app:**

1. Người dùng mở Nguồn hoặc Model AI trên giao diện quản lý nguồn và mô hình trên app.
2. Giao diện quản lý tài nguyên trên app gọi các hàm "`_SourcesTabState._load()`" hoặc "`_ModelsTabState._load()`" để tải tài nguyên khi có quyền dữ liệu.
3. Bộ xử lý quản lý tài nguyên trên app gọi các hàm "`DataSourceController.list()`" hoặc "`ModelVersionController.list(purpose, status)`" để lấy danh sách tài nguyên.
4. Bộ điều khiển gọi các hàm "`DataSourceService.list()`" hoặc "`ModelVersionService.list(purpose, status)`" để kiểm tra quyền và tra cứu.
5. Dịch vụ xử lý gọi các hàm "`WeatherDataSourceRepository.findAll(sort)`" hoặc "`AiModelVersionRepository.search(purpose, status)`" để đọc nguồn hoặc mô hình.
6. Dịch vụ quản lý nguồn, mô hình và trạng thái engine trả danh sách hoặc lỗi cho bộ điều khiển quản lý nguồn và mô hình.
7. Bộ điều khiển quản lý nguồn và mô hình trả kết quả cho bộ xử lý tài nguyên trên app.
8. Bộ xử lý tài nguyên trên app trả danh sách / lỗi và các thao tác theo vai trò cho giao diện quản lý nguồn và mô hình trên app.
9. Nếu đang ở Model AI, bộ xử lý quản lý tài nguyên trên app gọi hàm "`ModelVersionController.engine()`" để lấy trạng thái engine.
10. Bộ điều khiển gọi hàm "`ModelVersionService.engineStatus()`" để đối chiếu trạng thái mô hình thực tế.
11. Dịch vụ xử lý gọi hàm "`AiEngineClient.health()`" để lấy trạng thái.
12. Máy chủ suy luận AI trả trạng thái hoặc lỗi cho dịch vụ quản lý nguồn, mô hình và trạng thái engine.
13. Dịch vụ quản lý nguồn, mô hình và trạng thái engine trả kết quả cho bộ điều khiển quản lý nguồn và mô hình.
14. Bộ điều khiển quản lý nguồn và mô hình trả kết quả engine riêng cho bộ xử lý tài nguyên trên app.
15. Bộ xử lý tài nguyên trên app trả trạng thái hoặc lỗi engine cho giao diện quản lý nguồn và mô hình trên app.
16. Nếu người dùng chỉ có quyền nghiên cứu, người dùng mở chi tiết để xem trên giao diện quản lý nguồn và mô hình trên app.
17. Giao diện quản lý nguồn và mô hình trên app hiển thị thông tin tài nguyên, không có nút thay đổi cho người dùng.
18. Nếu quản trị viên thực hiện thay đổi, người dùng chọn thao tác quản lý nguồn hoặc model trên giao diện quản lý nguồn và mô hình trên app.
19. Giao diện quản lý nguồn và mô hình trên app hiển thị biểu mẫu hoặc yêu cầu xác nhận khi cần cho người dùng.
20. Nếu người dùng lưu / xác nhận, giao diện quản lý tài nguyên trên app gọi các hàm "`_SourceFormState._submit()`" hoặc "`_ModelFormState._submit()`" hoặc "`_SourcesTabState._toggle(...)`" hoặc "`_ModelsTabState._changeStatus(...)`" để gửi thông tin thao tác.
21. Bộ xử lý quản lý tài nguyên trên app gọi các hàm "`DataSourceController.create(request)`" hoặc "`DataSourceController.update(code, request)`" hoặc "`DataSourceController.updateStatus(code, request)`" hoặc "`DataSourceController.delete(code)`" hoặc "`DataSourceController.sync(code, user)`" hoặc "`ModelVersionController.create(user, request)`" hoặc "`ModelVersionController.update(id, request)`" hoặc "`ModelVersionController.updateStatus(id, request)`" hoặc "`ModelVersionController.delete(id)`" để yêu cầu thêm / sửa / đổi trạng thái / xóa hoặc đồng bộ.
22. Bộ điều khiển gọi các hàm "`DataSourceService.create(request)`" hoặc "`DataSourceService.update(code, request)`" hoặc "`DataSourceService.updateStatus(code, status)`" hoặc "`DataSourceService.delete(code)`" hoặc "`DataSourceService.sync(code, userId)`" hoặc "`ModelVersionService.create(user, request)`" hoặc "`ModelVersionService.update(id, request)`" hoặc "`ModelVersionService.updateStatus(id, status)`" hoặc "`ModelVersionService.delete(id)`" để kiểm tra ADMIN và ràng buộc nghiệp vụ.
23. Dịch vụ xử lý gọi các hàm "`WeatherDataSourceRepository.insert(source)`" hoặc "`WeatherDataSourceRepository.updateAdminFields(...)`" hoặc "`WeatherDataSourceRepository.updateStatus(...)`" hoặc "`WeatherDataSourceRepository.deleteById(code)`" hoặc "`AiModelVersionRepository.insert(model)`" hoặc "`AiModelVersionRepository.save(model)`" hoặc "`AiModelVersionRepository.deleteById(id)`" để cập nhật tài nguyên nếu hợp lệ.
24. Nếu thao tác yêu cầu nạp lại mô hình, dịch vụ xử lý gọi hàm "`AiEngineClient.reloadModels()`" để yêu cầu nạp lại.
25. Máy chủ suy luận AI trả kết quả yêu cầu cho dịch vụ quản lý nguồn, mô hình và trạng thái engine.
26. Nếu người dùng lưu / xác nhận, dịch vụ quản lý nguồn, mô hình và trạng thái engine trả kết quả xử lý cho bộ điều khiển quản lý nguồn và mô hình.
27. Bộ điều khiển quản lý nguồn và mô hình thông báo thành công hoặc lỗi cho bộ xử lý tài nguyên trên app.
28. Nếu thành công, bộ xử lý quản lý tài nguyên trên app gọi các hàm "`DataSourceController.list()`" hoặc "`ModelVersionController.list(purpose, status)`" để tải lại danh sách.
29. Bộ điều khiển quản lý nguồn và mô hình trả danh sách mới cho bộ xử lý tài nguyên trên app.
30. Nếu đang ở Model AI, bộ xử lý quản lý tài nguyên trên app gọi hàm "`ModelVersionController.engine()`" để lấy lại trạng thái engine.
31. Bộ điều khiển quản lý nguồn và mô hình trả trạng thái hoặc lỗi riêng cho bộ xử lý tài nguyên trên app.
32. Nếu thành công, bộ xử lý tài nguyên trên app trả phản hồi để giao diện quản lý nguồn và mô hình trên app cập nhật hiển thị.
33. Nếu thất bại, bộ xử lý tài nguyên trên app trả phản hồi để giao diện quản lý nguồn và mô hình trên app thông báo lỗi, giữ dữ liệu đã có.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Nguồn / Model AI trên app
    participant M as «control» Trạng thái thẻ / DataAiService
    participant C as «control» DataSourceController / ModelVersionController
    participant S as «control» DataSourceService / ModelVersionService / EngineStatusService
    participant D as Repository / weather_db
    participant AI as «service» ai-engine
    U->>UI: Mở Nguồn hoặc Model AI
    UI->>M: _SourcesTabState._load() / _ModelsTabState._load()
    M->>C: DataSourceController.list() / ModelVersionController.list(purpose, status)
    C->>S: DataSourceService.list() / ModelVersionService.list(purpose, status)
    S->>D: WeatherDataSourceRepository.findAll(sort) / AiModelVersionRepository.search(purpose, status)
    S-->>C: Danh sách hoặc lỗi
    C-->>M: Kết quả
    M-->>UI: Danh sách / lỗi và các thao tác theo vai trò
    opt Đang ở Model AI
        M->>C: ModelVersionController.engine()
        C->>S: ModelVersionService.engineStatus()
        S->>AI: AiEngineClient.health()
        AI-->>S: Trạng thái hoặc lỗi
        S-->>C: Kết quả
        C-->>M: Kết quả engine riêng
        M-->>UI: Trạng thái hoặc lỗi engine
    end
    alt Người dùng chỉ có quyền nghiên cứu
        U->>UI: Mở chi tiết để xem
        UI-->>U: Thông tin tài nguyên, không có nút thay đổi
    else Quản trị viên thực hiện thay đổi
        U->>UI: Chọn thao tác quản lý nguồn hoặc model
        UI-->>U: Biểu mẫu hoặc yêu cầu xác nhận khi cần
        opt Người dùng lưu / xác nhận
            UI->>M: _SourceFormState._submit() / _ModelFormState._submit() / _SourcesTabState._toggle(...) / _ModelsTabState._changeStatus(...)
            M->>C: DataSourceController.create(request) / DataSourceController.update(code, request) / DataSourceController.updateStatus(code, request) / DataSourceController.delete(code) / DataSourceController.sync(code, user) / ModelVersionController.create(user, request) / ModelVersionController.update(id, request) / ModelVersionController.updateStatus(id, request) / ModelVersionController.delete(id)
            C->>S: DataSourceService.create(request) / DataSourceService.update(code, request) / DataSourceService.updateStatus(code, status) / DataSourceService.delete(code) / DataSourceService.sync(code, userId) / ModelVersionService.create(user, request) / ModelVersionService.update(id, request) / ModelVersionService.updateStatus(id, status) / ModelVersionService.delete(id)
            S->>D: WeatherDataSourceRepository.insert(source) / WeatherDataSourceRepository.updateAdminFields(...) / WeatherDataSourceRepository.updateStatus(...) / WeatherDataSourceRepository.deleteById(code) / AiModelVersionRepository.insert(model) / AiModelVersionRepository.save(model) / AiModelVersionRepository.deleteById(id)
            opt Thao tác yêu cầu nạp lại mô hình
                S->>AI: AiEngineClient.reloadModels()
                AI-->>S: Kết quả yêu cầu
            end
            S-->>C: Kết quả xử lý
            C-->>M: Thành công hoặc lỗi
            alt Thành công
                M->>C: DataSourceController.list() / ModelVersionController.list(purpose, status)
                C-->>M: Danh sách mới
                opt Đang ở Model AI
                    M->>C: ModelVersionController.engine()
                    C-->>M: Trạng thái hoặc lỗi riêng
                end
                M-->>UI: Cập nhật hiển thị
            else Thất bại
                M-->>UI: Thông báo lỗi, giữ dữ liệu đã có
            end
        end
    end
```

**Hình 28b: Biểu đồ tuần tự quản lý nguồn dữ liệu và phiên bản mô hình AI trên ứng dụng di động**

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
participant "«boundary»\nNguồn / Model AI trên app" as UI
participant "«control»\nTrạng thái thẻ /\nDataAiService" as M
participant "«control»\nDataSourceController /\nModelVersionController" as C
participant "«control»\nDataSourceService /\nModelVersionService /\nEngineStatusService" as S
participant "Repository / weather_db" as D
participant "«service»\nai-engine" as AI
U -> UI : Mở Nguồn hoặc Model AI
UI -> M : _SourcesTabState._load() /\n_ModelsTabState._load()
M -> C : DataSourceController.list() /\nModelVersionController.list(purpose, status)
C -> S : DataSourceService.list() /\nModelVersionService.list(purpose, status)
S -> D : WeatherDataSourceRepository.findAll(sort) /\nAiModelVersionRepository.search(purpose, status)
S --> C : Danh sách hoặc lỗi
C --> M : Kết quả
M --> UI : Danh sách / lỗi và các thao tác theo vai\ntrò
opt Đang ở Model AI
    M -> C : ModelVersionController.engine()
    C -> S : ModelVersionService.engineStatus()
    S -> AI : AiEngineClient.health()
    activate AI
    AI --> S : Trạng thái hoặc lỗi
    deactivate AI
    S --> C : Kết quả
    C --> M : Kết quả engine riêng
    M --> UI : Trạng thái hoặc lỗi engine
end
alt Người dùng chỉ có quyền nghiên cứu
    U -> UI : Mở chi tiết để xem
    activate UI
    UI --> U : Thông tin tài nguyên, không có nút thay đổi
    deactivate UI
else Quản trị viên thực hiện thay đổi
    U -> UI : Chọn thao tác quản lý nguồn hoặc model
    activate UI
    UI --> U : Biểu mẫu hoặc yêu cầu xác nhận khi cần
    deactivate UI
    opt Người dùng lưu / xác nhận
        UI -> M : _SourceFormState._submit() /\n_ModelFormState._submit() /\n_SourcesTabState._toggle(...) /\n_ModelsTabState._changeStatus(...)
        M -> C : DataSourceController.create(request) /\nDataSourceController.update(code, request) /\nDataSourceController.updateStatus(code, request) /\nDataSourceController.delete(code) /\nDataSourceController.sync(code, user) /\nModelVersionController.create(user, request) /\nModelVersionController.update(id, request) /\nModelVersionController.updateStatus(id, request) /\nModelVersionController.delete(id)
        C -> S : DataSourceService.create(request) /\nDataSourceService.update(code, request) /\nDataSourceService.updateStatus(code, status) /\nDataSourceService.delete(code) /\nDataSourceService.sync(code, userId) /\nModelVersionService.create(user, request) /\nModelVersionService.update(id, request) /\nModelVersionService.updateStatus(id, status) /\nModelVersionService.delete(id)
        S -> D : WeatherDataSourceRepository.insert(source) /\nWeatherDataSourceRepository.updateAdminFields(...) /\nWeatherDataSourceRepository.updateStatus(...) /\nWeatherDataSourceRepository.deleteById(code) /\nAiModelVersionRepository.insert(model) /\nAiModelVersionRepository.save(model) /\nAiModelVersionRepository.deleteById(id)
        opt Thao tác yêu cầu nạp lại mô hình
            S -> AI : AiEngineClient.reloadModels()
            activate AI
            AI --> S : Kết quả yêu cầu
            deactivate AI
        end
        S --> C : Kết quả xử lý
        C --> M : Thành công hoặc lỗi
        alt Thành công
            M -> C : DataSourceController.list() /\nModelVersionController.list(purpose, status)
            activate C
            C --> M : Danh sách mới
            deactivate C
            opt Đang ở Model AI
                M -> C : ModelVersionController.engine()
                activate C
                C --> M : Trạng thái hoặc lỗi riêng
                deactivate C
            end
            M --> UI : Cập nhật hiển thị
        else Thất bại
            M --> UI : Thông báo lỗi, giữ dữ liệu đã có
        end
    end
end
@enduml
```

**Kết quả trên app:** App đã có các thao tác quản lý nguồn/model dành cho ADMIN; dữ liệu danh mục và tình trạng engine vẫn là hai kết quả được kiểm tra riêng.

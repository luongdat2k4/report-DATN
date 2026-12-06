### 4.9. Module quản lý nguồn dữ liệu và phiên bản mô hình AI

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.9 và biểu đồ hoạt động tại mục 3.9.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.9.

**Phạm vi biểu đồ:** Quản trị viên triển khai một phiên bản mô hình SIMULATION và kiểm tra ai-engine đã nạp đúng phiên bản.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Quản lý mô hình AI trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API của `simulation-service` | `ModelVersionController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ModelVersionService / EngineStatusService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `AiModelVersionRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` của hệ thống | Nhận yêu cầu nạp lại mô hình và cung cấp trạng thái suy luận qua HTTP. Nhãn trạng thái trong MongoDB và mô hình đang nạp ở tiến trình này là hai thông tin cần đối chiếu. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Quản trị viên triển khai một phiên bản mô hình SIMULATION và kiểm tra ai-engine đã nạp đúng phiên bản. Quản trị viên có phiên hợp lệ; phiên bản mô hình tồn tại, có artifact hợp lệ, được phép chuyển sang DEPLOYED và ai-engine nạp lại thành công.

**Kịch bản trên web:**

1. Người dùng mở danh sách mô hình AI trên giao diện.
2. Giao diện gọi hàm "`ModelVersionController.list(purpose, status)`" để lấy danh sách phiên bản mô hình.
3. Bộ điều khiển gọi hàm "`ModelVersionService.list(purpose, status)`" để tra cứu các phiên bản mô hình.
4. Dịch vụ xử lý gọi hàm "`AiModelVersionRepository.search(purpose, status)`" để đọc danh sách phiên bản mô hình.
5. Kho dữ liệu trả danh sách hiện tại cho dịch vụ xử lý.
6. Dịch vụ xử lý trả dữ liệu danh mục cho bộ điều khiển.
7. Bộ điều khiển trả hiển thị danh sách cho giao diện.
8. Người dùng chọn phiên bản và xác nhận triển khai trên giao diện.
9. Giao diện gọi hàm "`ModelVersionController.updateStatus(id, request)`" để chuyển phiên bản sang DEPLOYED.
10. Bộ điều khiển gọi hàm "`ModelVersionService.updateStatus(id, status)`" để xử lý việc triển khai phiên bản mô hình.
11. Dịch vụ xử lý gọi hàm "`AiModelVersionRepository.save(model)`" để lưu trạng thái DEPLOYED và thời điểm triển khai mô hình.
12. Dịch vụ xử lý gọi hàm "`AiModelVersionRepository.retireDeployed(...)`" để chuyển bản DEPLOYED khác cùng mục đích sang RETIRED.
13. Dịch vụ xử lý gọi hàm "`AiEngineClient.reloadModels()`" để yêu cầu nạp lại mô hình.
14. Dịch vụ ai-engine trả kết quả nạp lại mô hình cho dịch vụ xử lý.
15. Dịch vụ xử lý thực hiện lời gọi "`EngineStatusService.invalidate()`" để vô hiệu hóa trạng thái engine đã đệm.
16. Dịch vụ xử lý trả thông tin phiên bản đã lưu cho bộ điều khiển.
17. Bộ điều khiển trả cập nhật trạng thái quản lý cho giao diện.
18. Giao diện gọi hàm "`ModelVersionController.engine()`" để kiểm tra trạng thái mô hình thực tế.
19. Bộ điều khiển gọi hàm "`ModelVersionService.engineStatus()`" để lấy trạng thái engine.
20. Dịch vụ xử lý gọi hàm "`AiEngineClient.health()`" để truy vấn khi cần làm mới.
21. Dịch vụ ai-engine trả phiên bản mô hình đã được nạp cho dịch vụ xử lý.
22. Dịch vụ xử lý trả trạng thái thực tế cho bộ điều khiển.
23. Bộ điều khiển trả thông tin đối chiếu cho giao diện.
24. Giao diện hiển thị phiên bản mô hình sẵn sàng cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Quản lý mô hình AI trên web
    participant C as «control» ModelVersionController
    participant S as «control» ModelVersionService / EngineStatusService
    participant D as Repository / weather_db (Lifeline gộp)
    participant AI as «service» ai-engine
    U->>UI: Mở danh sách mô hình AI
    UI->>C: ModelVersionController.list(purpose, status)
    C->>S: ModelVersionService.list(purpose, status)
    S->>D: AiModelVersionRepository.search(purpose, status)
    D-->>S: Danh sách hiện tại
    S-->>C: Dữ liệu danh mục
    C-->>UI: Hiển thị danh sách
    U->>UI: Chọn phiên bản và xác nhận triển khai
    UI->>C: ModelVersionController.updateStatus(id, request)
    C->>S: ModelVersionService.updateStatus(id, status)
    S->>D: AiModelVersionRepository.save(model)
    S->>D: AiModelVersionRepository.retireDeployed(...)
    S->>AI: AiEngineClient.reloadModels()
    AI-->>S: Kết quả nạp lại mô hình
    S->>S: EngineStatusService.invalidate()
    S-->>C: Thông tin phiên bản đã lưu
    C-->>UI: Cập nhật trạng thái quản lý
    UI->>C: ModelVersionController.engine()
    C->>S: ModelVersionService.engineStatus()
    S->>AI: AiEngineClient.health()
    AI-->>S: Phiên bản mô hình đã được nạp
    S-->>C: Trạng thái thực tế
    C-->>UI: Thông tin đối chiếu
    UI-->>U: Hiển thị phiên bản mô hình sẵn sàng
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng" as U
participant "«boundary»\nQuản lý mô hình AI trên web" as UI
participant "«control»\nModelVersionController" as C
participant "«control»\nModelVersionService /\nEngineStatusService" as S
participant "Repository / weather_db\n(Lifeline gộp)" as D
participant "«service»\nai-engine" as AI
U -> UI : Mở danh sách mô hình AI
UI -> C : ModelVersionController.list(purpose, status)
C -> S : ModelVersionService.list(purpose, status)
S -> D : AiModelVersionRepository.search(purpose, status)
activate D
D --> S : Danh sách hiện tại
deactivate D
S --> C : Dữ liệu danh mục
C --> UI : Hiển thị danh sách
U -> UI : Chọn phiên bản và xác nhận triển khai
UI -> C : ModelVersionController.updateStatus(id, request)
C -> S : ModelVersionService.updateStatus(id, status)
S -> D : AiModelVersionRepository.save(model)
S -> D : AiModelVersionRepository.retireDeployed(...)
S -> AI : AiEngineClient.reloadModels()
activate AI
AI --> S : Kết quả nạp lại mô hình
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
AI --> S : Phiên bản mô hình đã được nạp
deactivate AI
S --> C : Trạng thái thực tế
C --> UI : Thông tin đối chiếu
UI --> U : Hiển thị phiên bản mô hình sẵn sàng
@enduml
```

**Kết quả:** Phiên bản được lưu ở trạng thái DEPLOYED, các bản triển khai khác cùng mục đích được chuyển sang RETIRED và giao diện xác nhận mô hình đã sẵn sàng.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Model AI trên app: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `Trạng thái thẻ / DataAiService`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | Tầng API của `simulation-service` | `ModelVersionController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ModelVersionService / EngineStatusService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `AiModelVersionRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` của hệ thống | Nhận yêu cầu nạp lại mô hình và cung cấp trạng thái suy luận qua HTTP. Nhãn trạng thái trong MongoDB và mô hình đang nạp ở tiến trình này là hai thông tin cần đối chiếu. |

**Mục tiêu và điều kiện trên app:** Quản trị viên mở Model AI trên app, triển khai một phiên bản và tải lại danh sách cùng trạng thái engine. Tài khoản có vai trò ADMIN; phiên bản cần triển khai có artifact hợp lệ, việc chuyển trạng thái được phép và ai-engine hoạt động bình thường.

**Kịch bản trên app:**

1. Người dùng mở Model AI trên giao diện.
2. Giao diện gọi hàm "`_ModelsTabState._load()`" để tải danh sách mô hình và trạng thái engine.
3. Bộ xử lý trên app gọi hàm "`ModelVersionController.list(purpose, status)`" để lấy danh sách phiên bản mô hình.
4. Bộ điều khiển gọi hàm "`ModelVersionService.list(purpose, status)`" để tra cứu các phiên bản mô hình.
5. Dịch vụ xử lý gọi hàm "`AiModelVersionRepository.search(purpose, status)`" để đọc các phiên bản mô hình.
6. Dịch vụ xử lý trả danh sách phiên bản mô hình cho bộ điều khiển.
7. Bộ điều khiển trả kết quả cho bộ xử lý trên app.
8. Bộ xử lý trên app trả danh sách mô hình và thao tác triển khai cho giao diện.
9. Bộ xử lý trên app gọi hàm "`ModelVersionController.engine()`" để lấy trạng thái engine.
10. Bộ điều khiển gọi hàm "`ModelVersionService.engineStatus()`" để đối chiếu trạng thái mô hình thực tế.
11. Dịch vụ xử lý gọi hàm "`AiEngineClient.health()`" để lấy trạng thái.
12. Dịch vụ ai-engine trả trạng thái engine cho dịch vụ xử lý.
13. Dịch vụ xử lý trả kết quả cho bộ điều khiển.
14. Bộ điều khiển trả kết quả engine riêng cho bộ xử lý trên app.
15. Bộ xử lý trên app trả trạng thái engine đang hoạt động cho giao diện.
16. Người dùng chọn phiên bản và thao tác triển khai trên giao diện.
17. Giao diện hiển thị yêu cầu xác nhận triển khai cho người dùng.
18. Giao diện gọi hàm "`_ModelsTabState._changeStatus(...)`" để xác nhận chuyển phiên bản sang DEPLOYED.
19. Bộ xử lý trên app gọi hàm "`ModelVersionController.updateStatus(id, request)`" để cập nhật trạng thái phiên bản mô hình.
20. Bộ điều khiển gọi hàm "`ModelVersionService.updateStatus(id, status)`" để xử lý triển khai phiên bản mô hình.
21. Dịch vụ xử lý gọi các hàm "`AiModelVersionRepository.save(model)`", "`AiModelVersionRepository.retireDeployed(...)`" để lưu DEPLOYED và chuyển các bản triển khai khác cùng mục đích sang RETIRED.
22. Dịch vụ xử lý gọi hàm "`AiEngineClient.reloadModels()`" để yêu cầu nạp lại.
23. Dịch vụ ai-engine trả kết quả yêu cầu cho dịch vụ xử lý.
24. Dịch vụ xử lý thực hiện lời gọi "`EngineStatusService.invalidate()`" để vô hiệu hóa trạng thái engine đã đệm sau khi nạp lại mô hình.
25. Dịch vụ xử lý trả kết quả xử lý cho bộ điều khiển.
26. Bộ điều khiển trả triển khai thành công cho bộ xử lý trên app.
27. Bộ xử lý trên app gọi hàm "`ModelVersionController.list(purpose, status)`" để tải lại danh sách phiên bản mô hình.
28. Bộ điều khiển trả danh sách mới cho bộ xử lý trên app.
29. Bộ xử lý trên app gọi hàm "`ModelVersionController.engine()`" để lấy lại trạng thái engine.
30. Bộ điều khiển trả engine đã nạp phiên bản mô hình vừa triển khai cho bộ xử lý trên app.
31. Bộ xử lý trên app trả cập nhật hiển thị cho giao diện.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Model AI trên app
    participant M as «control» Trạng thái thẻ / DataAiService
    participant C as «control» ModelVersionController
    participant S as «control» ModelVersionService / EngineStatusService
    participant D as Repository / weather_db
    participant AI as «service» ai-engine
    U->>UI: Mở Model AI
    UI->>M: _ModelsTabState._load()
    M->>C: ModelVersionController.list(purpose, status)
    C->>S: ModelVersionService.list(purpose, status)
    S->>D: AiModelVersionRepository.search(purpose, status)
    S-->>C: Danh sách phiên bản mô hình
    C-->>M: Kết quả
    M-->>UI: Danh sách mô hình và thao tác triển khai
    M->>C: ModelVersionController.engine()
    C->>S: ModelVersionService.engineStatus()
    S->>AI: AiEngineClient.health()
    AI-->>S: Trạng thái engine
    S-->>C: Kết quả
    C-->>M: Kết quả engine riêng
    M-->>UI: Trạng thái engine đang hoạt động
    U->>UI: Chọn phiên bản và thao tác triển khai
    UI-->>U: Yêu cầu xác nhận triển khai
    UI->>M: _ModelsTabState._changeStatus(...)
    M->>C: ModelVersionController.updateStatus(id, request)
    C->>S: ModelVersionService.updateStatus(id, status)
    S->>D: AiModelVersionRepository.save(model)#59; AiModelVersionRepository.retireDeployed(...)
    S->>AI: AiEngineClient.reloadModels()
    AI-->>S: Kết quả yêu cầu
    S->>S: EngineStatusService.invalidate()
    S-->>C: Kết quả xử lý
    C-->>M: Triển khai thành công
    M->>C: ModelVersionController.list(purpose, status)
    C-->>M: Danh sách mới
    M->>C: ModelVersionController.engine()
    C-->>M: Engine đã nạp phiên bản mô hình vừa triển khai
    M-->>UI: Cập nhật hiển thị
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng trên app" as U
participant "«boundary»\nModel AI trên app" as UI
participant "«control»\nTrạng thái thẻ /\nDataAiService" as M
participant "«control»\nModelVersionController" as C
participant "«control»\nModelVersionService /\nEngineStatusService" as S
participant "Repository / weather_db" as D
participant "«service»\nai-engine" as AI
U -> UI : Mở Model AI
UI -> M : _ModelsTabState._load()
M -> C : ModelVersionController.list(purpose, status)
C -> S : ModelVersionService.list(purpose, status)
S -> D : AiModelVersionRepository.search(purpose, status)
S --> C : Danh sách phiên bản mô hình
C --> M : Kết quả
M --> UI : Danh sách mô hình và thao tác triển khai
M -> C : ModelVersionController.engine()
C -> S : ModelVersionService.engineStatus()
S -> AI : AiEngineClient.health()
activate AI
AI --> S : Trạng thái engine
deactivate AI
S --> C : Kết quả
C --> M : Kết quả engine riêng
M --> UI : Trạng thái engine đang hoạt động
U -> UI : Chọn phiên bản và thao tác triển khai
activate UI
UI --> U : Yêu cầu xác nhận triển khai
deactivate UI
UI -> M : _ModelsTabState._changeStatus(...)
M -> C : ModelVersionController.updateStatus(id, request)
C -> S : ModelVersionService.updateStatus(id, status)
S -> D : AiModelVersionRepository.save(model);\nAiModelVersionRepository.retireDeployed(...)
S -> AI : AiEngineClient.reloadModels()
activate AI
AI --> S : Kết quả yêu cầu
deactivate AI
activate S
S -> S : EngineStatusService.invalidate()
deactivate S
S --> C : Kết quả xử lý
C --> M : Triển khai thành công
M -> C : ModelVersionController.list(purpose, status)
activate C
C --> M : Danh sách mới
deactivate C
M -> C : ModelVersionController.engine()
activate C
C --> M : Engine đã nạp phiên bản mô hình vừa triển\nkhai
deactivate C
M --> UI : Cập nhật hiển thị
@enduml
```

**Kết quả trên app:** App hiển thị phiên bản DEPLOYED và trạng thái engine đã nạp đúng mô hình.

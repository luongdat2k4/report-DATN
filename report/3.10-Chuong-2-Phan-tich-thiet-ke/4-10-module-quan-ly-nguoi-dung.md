### 4.10. Module quản lý người dùng và nhật ký thao tác

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.10 và biểu đồ hoạt động tại mục 3.10.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.10.

**Phạm vi biểu đồ:** Quản trị viên mở thông tin một tài khoản USER và cấp thêm vai trò RESEARCHER cho tài khoản đó.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Quản lý người dùng trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API của `authen-service` | `AdminController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AdminUserService / AuditLogService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository`, `AuditLogRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Quản trị viên mở thông tin một tài khoản USER và cấp thêm vai trò RESEARCHER cho tài khoản đó. Quản trị viên đang hoạt động; tài khoản đích tồn tại, đang có vai trò USER và việc cấp RESEARCHER đáp ứng quy tắc quản trị.

**Kịch bản trên web:**

1. Người dùng chọn tài khoản cần cấp quyền nghiên cứu trên giao diện.
2. Giao diện gọi hàm "`AdminController.user(id)`" để lấy chi tiết tài khoản được chọn.
3. Bộ điều khiển gọi hàm "`AdminUserService.getUser(id)`" để đọc thông tin tài khoản đích.
4. Dịch vụ xử lý gọi hàm "`UserRepository.findById(id)`" để tra cứu tài khoản đích.
5. Kho dữ liệu trả thông tin người dùng cho dịch vụ xử lý.
6. Dịch vụ xử lý trả thông tin tài khoản cho bộ điều khiển.
7. Bộ điều khiển trả hiển thị tài khoản cho giao diện.
8. Người dùng thêm vai trò RESEARCHER và xác nhận trên giao diện.
9. Giao diện gọi hàm "`AdminController.updateRoles(principal, id, request)`" để gửi thay đổi vai trò của tài khoản.
10. Bộ điều khiển gọi hàm "`AdminUserService.updateRoles(adminId, id, request)`" để kiểm tra quy tắc và cấp vai trò RESEARCHER.
11. Dịch vụ xử lý gọi hàm "`UserRepository.findById(id)`" để đọc trạng thái và vai trò hiện tại của tài khoản.
12. Kho dữ liệu trả dữ liệu kiểm tra cho dịch vụ xử lý.
13. Dịch vụ xử lý gọi hàm "`UserRepository.updateRoles(...)`" để lưu vai trò mới của tài khoản.
14. Kho dữ liệu trả trạng thái sau cập nhật cho dịch vụ xử lý.
15. Dịch vụ xử lý gọi hàm "`AuditLogRepository.insert(log)`" để ghi nhật ký người thực hiện, trước và sau.
16. Dịch vụ xử lý trả kết quả cập nhật cho bộ điều khiển.
17. Bộ điều khiển trả thông tin mới cho giao diện.
18. Giao diện hiển thị thông báo thành công cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Quản lý người dùng trên web
    participant C as «control» AdminController
    participant S as «control» AdminUserService / AuditLogService
    participant D as Repository / weather_auth_db (Lifeline gộp)
    U->>UI: Chọn tài khoản cần cấp quyền nghiên cứu
    UI->>C: AdminController.user(id)
    C->>S: AdminUserService.getUser(id)
    S->>D: UserRepository.findById(id)
    D-->>S: Thông tin người dùng
    S-->>C: Thông tin tài khoản
    C-->>UI: Hiển thị tài khoản
    U->>UI: Thêm vai trò RESEARCHER và xác nhận
    UI->>C: AdminController.updateRoles(principal, id, request)
    C->>S: AdminUserService.updateRoles(adminId, id, request)
    S->>D: UserRepository.findById(id)
    D-->>S: Dữ liệu kiểm tra
    S->>D: UserRepository.updateRoles(...)
    D-->>S: Trạng thái sau cập nhật
    S->>D: AuditLogRepository.insert(log)
    S-->>C: Kết quả cập nhật
    C-->>UI: Thông tin mới
    UI-->>U: Thông báo thành công
```

**Hình 29a: Biểu đồ tuần tự cấp vai trò nghiên cứu cho tài khoản trên web**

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
participant "«boundary»\nQuản lý người dùng trên web" as UI
participant "«control»\nAdminController" as C
participant "«control»\nAdminUserService /\nAuditLogService" as S
participant "Repository /\nweather_auth_db (Lifeline\ngộp)" as D
U -> UI : Chọn tài khoản cần cấp quyền nghiên cứu
UI -> C : AdminController.user(id)
C -> S : AdminUserService.getUser(id)
S -> D : UserRepository.findById(id)
activate D
D --> S : Thông tin người dùng
deactivate D
S --> C : Thông tin tài khoản
C --> UI : Hiển thị tài khoản
U -> UI : Thêm vai trò RESEARCHER và xác nhận
UI -> C : AdminController.updateRoles(principal, id, request)
C -> S : AdminUserService.updateRoles(adminId, id, request)
S -> D : UserRepository.findById(id)
activate D
D --> S : Dữ liệu kiểm tra
deactivate D
S -> D : UserRepository.updateRoles(...)
activate D
D --> S : Trạng thái sau cập nhật
deactivate D
S -> D : AuditLogRepository.insert(log)
S --> C : Kết quả cập nhật
C --> UI : Thông tin mới
UI --> U : Thông báo thành công
@enduml
```

**Kết quả:** Vai trò của tài khoản được cập nhật và nhật ký lưu lại người thực hiện cùng thông tin trước, sau thay đổi.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Lịch sử hoạt động cá nhân: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `AccountActivityRepositories / AccountService`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | API authen-service | `AuthController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Nghiệp vụ authen-service | `AuditLogService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** | Repository và MongoDB weather_auth_db | `AuditLogRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Mục tiêu và điều kiện trên app:** Người dùng mở Lịch sử hoạt động và xem trang đầu của nhật ký cá nhân trên app. Người dùng đã đăng nhập và tài khoản có các bản ghi hoạt động để hiển thị.

**Kịch bản trên app:**

1. Người dùng mở Lịch sử hoạt động từ Tài khoản trên giao diện.
2. Giao diện gọi hàm "`AccountActivityRepositories.load()`" để tải trang đầu theo bộ lọc.
3. Bộ xử lý trên app gọi hàm "`AuthController.myAuditLogs(...)`" để lấy nhật ký của chính tài khoản.
4. Bộ điều khiển gọi hàm "`AuditLogService.searchOwn(...)`" để searchOwn với người dùng từ JWT.
5. Dịch vụ xử lý gọi hàm "`AuditLogRepository.search(filter, pageable)`" để đọc nhật ký của đúng tài khoản và bộ lọc.
6. Kho dữ liệu trả trang bản ghi cho dịch vụ xử lý.
7. Dịch vụ xử lý trả kết quả phân trang cho bộ điều khiển.
8. Bộ điều khiển trả trang nhật ký cá nhân cho bộ xử lý trên app.
9. Bộ xử lý trên app trả các hoạt động được nhóm theo ngày cho giao diện.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Lịch sử hoạt động cá nhân
    participant M as «control» AccountActivityRepositories / AccountService
    participant C as «control» AuthController
    participant S as «control» AuditLogService
    participant D as AuditLogRepository / weather_auth_db
    U->>UI: Mở Lịch sử hoạt động từ Tài khoản
    UI->>M: AccountActivityRepositories.load()
    M->>C: AuthController.myAuditLogs(...)
    C->>S: AuditLogService.searchOwn(...)
    S->>D: AuditLogRepository.search(filter, pageable)
    D-->>S: Trang bản ghi
    S-->>C: Kết quả phân trang
    C-->>M: Trang nhật ký cá nhân
    M-->>UI: Các hoạt động được nhóm theo ngày
```

**Hình 29b: Biểu đồ tuần tự xem nhật ký hoạt động cá nhân trên ứng dụng di động**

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
participant "«boundary»\nLịch sử hoạt động cá nhân" as UI
participant "«control»\nAccountActivityRepositories\n/ AccountService" as M
participant "«control»\nAuthController" as C
participant "«control»\nAuditLogService" as S
participant "AuditLogRepository /\nweather_auth_db" as D
U -> UI : Mở Lịch sử hoạt động từ Tài khoản
UI -> M : AccountActivityRepositories.load()
M -> C : AuthController.myAuditLogs(...)
C -> S : AuditLogService.searchOwn(...)
S -> D : AuditLogRepository.search(filter, pageable)
activate D
D --> S : Trang bản ghi
deactivate D
S --> C : Kết quả phân trang
C --> M : Trang nhật ký cá nhân
M --> UI : Các hoạt động được nhóm theo ngày
@enduml
```

**Kết quả trên app:** App hiển thị trang nhật ký của chính tài khoản, nhóm các hoạt động theo ngày.

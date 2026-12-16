### 4.10. Module quản lý người dùng và nhật ký thao tác

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.10. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn: Cấp vai trò nghiên cứu.**

**Điều kiện:** Quản trị viên đã chọn tài khoản hợp lệ; thay đổi vai trò đáp ứng các ràng buộc quản trị.

**Các đối tượng chính:** Cấp vai trò nghiên cứu (web); AdminController; AdminUserService; UserRepository; AuditLogService.

**Kịch bản:**

1. Quản trị viên thêm vai trò RESEARCHER và xác nhận.
2. Giao diện gọi `AdminController.updateRoles(...)`; controller gọi `AdminUserService.updateRoles(...)`.
3. AdminUserService cập nhật vai trò qua UserRepository và ghi nhật ký qua AuditLogService.
4. Thông tin tài khoản sau cập nhật trả về giao diện để xác nhận thành công.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Cấp vai trò nghiên cứu (web)
    participant AdminController as «control» AdminController
    participant AdminUserService as «control» AdminUserService
    participant UserRepository as «repository» UserRepository
    participant AuditLogService as «control» AuditLogService
    U->>UI: Thêm vai trò RESEARCHER và xác nhận
    activate UI
    UI->>AdminController: updateRoles(principal, id, request)
    activate AdminController
    AdminController->>AdminUserService: updateRoles(adminId, id, request)
    activate AdminUserService
    AdminUserService->>UserRepository: updateRoles(...)
    activate UserRepository
    UserRepository-->>AdminUserService: Tài khoản với vai trò mới
    deactivate UserRepository
    AdminUserService->>AuditLogService: record(rolesChangedEvent)
    activate AuditLogService
    AuditLogService-->>AdminUserService: Đã ghi nhật ký
    deactivate AuditLogService
    AdminUserService-->>AdminController: Tài khoản đã cập nhật
    deactivate AdminUserService
    AdminController-->>UI: Tài khoản đã cập nhật
    deactivate AdminController
    UI-->>U: Thông báo cập nhật vai trò thành công
    deactivate UI
```

**Hình 2.48: Biểu đồ tuần tự cấp vai trò nghiên cứu trên web**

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
boundary "Cấp vai trò nghiên cứu (web)" as UI
control "AdminController" as AdminController
control "AdminUserService" as AdminUserService
participant "«repository»\nUserRepository" as UserRepository
control "AuditLogService" as AuditLogService
U -> UI : Thêm vai trò RESEARCHER và xác nhận
activate UI
UI -> AdminController : updateRoles(principal, id, request)
activate AdminController
AdminController -> AdminUserService : updateRoles(adminId, id, request)
activate AdminUserService
AdminUserService -> UserRepository : updateRoles(...)
activate UserRepository
UserRepository --> AdminUserService : Tài khoản với vai trò mới
deactivate UserRepository
AdminUserService -> AuditLogService : record(rolesChangedEvent)
activate AuditLogService
AuditLogService --> AdminUserService : Đã ghi nhật ký
deactivate AuditLogService
AdminUserService --> AdminController : Tài khoản đã cập nhật
deactivate AdminUserService
AdminController --> UI : Tài khoản đã cập nhật
deactivate AdminController
UI --> U : Thông báo cập nhật vai trò thành công
deactivate UI
@enduml
```

**Kết quả:** Tài khoản có vai trò RESEARCHER; thay đổi được ghi nhật ký.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn: Xem lịch sử cá nhân.**

**Điều kiện:** Người dùng đã đăng nhập; lịch sử của tài khoản tải thành công.

**Các đối tượng chính:** Xem lịch sử cá nhân (app); AccountActivityRepositories; AccountService; AuthController; AuditLogService.

**Kịch bản:**

1. Người dùng mở Lịch sử hoạt động trong Tài khoản.
2. Giao diện gọi `AccountActivityRepositories.load()`; lớp này gọi `AccountService.getActivities(...)`.
3. AccountService gửi yêu cầu `AuthController.myAuditLogs(...)`; controller gọi `AuditLogService.searchOwn(...)`.
4. Danh sách hoạt động của chính tài khoản trả về app để hiển thị.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Xem lịch sử cá nhân (app)
    participant AccountActivityRepositories as «control» AccountActivityRepositories
    participant AccountService as «control» AccountService
    participant AuthController as «control» AuthController
    participant AuditLogService as «control» AuditLogService
    U->>UI: Mở Lịch sử hoạt động
    activate UI
    UI->>AccountActivityRepositories: load()
    activate AccountActivityRepositories
    AccountActivityRepositories->>AccountService: getActivities(...)
    activate AccountService
    AccountService->>AuthController: myAuditLogs(...)
    activate AuthController
    AuthController->>AuditLogService: searchOwn(...)
    activate AuditLogService
    AuditLogService-->>AuthController: Lịch sử cá nhân
    deactivate AuditLogService
    AuthController-->>AccountService: Lịch sử cá nhân
    deactivate AuthController
    AccountService-->>AccountActivityRepositories: Lịch sử cá nhân
    deactivate AccountService
    AccountActivityRepositories-->>UI: Hoàn tất
    deactivate AccountActivityRepositories
    UI-->>U: Hiển thị danh sách và chi tiết hoạt động
    deactivate UI
```

**Hình 2.49: Biểu đồ tuần tự xem lịch sử cá nhân trên ứng dụng di động**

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
boundary "Xem lịch sử cá nhân (app)" as UI
control "AccountActivityRepositories" as AccountActivityRepositories
control "AccountService" as AccountService
control "AuthController" as AuthController
control "AuditLogService" as AuditLogService
U -> UI : Mở Lịch sử hoạt động
activate UI
UI -> AccountActivityRepositories : load()
activate AccountActivityRepositories
AccountActivityRepositories -> AccountService : getActivities(...)
activate AccountService
AccountService -> AuthController : myAuditLogs(...)
activate AuthController
AuthController -> AuditLogService : searchOwn(...)
activate AuditLogService
AuditLogService --> AuthController : Lịch sử cá nhân
deactivate AuditLogService
AuthController --> AccountService : Lịch sử cá nhân
deactivate AuthController
AccountService --> AccountActivityRepositories : Lịch sử cá nhân
deactivate AccountService
AccountActivityRepositories --> UI : Hoàn tất
deactivate AccountActivityRepositories
UI --> U : Hiển thị danh sách và chi tiết hoạt động
deactivate UI
@enduml
```

**Kết quả:** App hiển thị lịch sử hoạt động của người dùng hiện tại.

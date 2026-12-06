### 4.10. Module quản lý người dùng và nhật ký thao tác

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.10 và biểu đồ hoạt động tại mục 3.10.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.10.

**Phạm vi biểu đồ:** Quản trị viên mở thông tin một tài khoản USER và cấp thêm vai trò RESEARCHER cho tài khoản đó.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `AdminController` | **Control** | API backend — authen-service | Đối tượng AdminController; tiếp nhận `user(id)`, `updateRoles(principal, id, request)`. |
| `AdminUserService` | **Control** | Xử lý backend — authen-service | Đối tượng AdminUserService; tiếp nhận `getUser(id)`, `updateRoles(adminId, id, request)`. |
| `UserRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng UserRepository; tiếp nhận `findById(id)`, `updateRoles(...)`. |
| `AuditLogService` | **Control** | Xử lý backend — authen-service | Đối tượng AuditLogService; tiếp nhận `record(rolesChangedEvent)`. |
| `AuditLogRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng AuditLogRepository; tiếp nhận `insert(log)`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Mục tiêu và điều kiện:** Quản trị viên mở thông tin một tài khoản USER và cấp thêm vai trò RESEARCHER cho tài khoản đó. Quản trị viên đang hoạt động; tài khoản đích tồn tại, đang có vai trò USER và việc cấp RESEARCHER đáp ứng quy tắc quản trị.

**Kịch bản trên web:**

1. Người dùng thao tác trên Quản lý người dùng trên web: Chọn tài khoản cần cấp quyền nghiên cứu.
2. Quản lý người dùng trên web gọi phương thức `user(id)` của AdminController.
3. AdminController gọi phương thức `getUser(id)` của AdminUserService.
4. AdminUserService gọi phương thức `findById(id)` của UserRepository.
5. UserRepository trả về cho AdminUserService: Tài khoản cần quản lý.
6. AdminUserService trả về cho AdminController: Thông tin tài khoản.
7. AdminController trả về cho Quản lý người dùng trên web: Thông tin tài khoản.
8. Quản lý người dùng trên web hiển thị cho người dùng: Thông tin tài khoản.
9. Người dùng thao tác trên Quản lý người dùng trên web: Thêm vai trò RESEARCHER và xác nhận.
10. Quản lý người dùng trên web gọi phương thức `updateRoles(principal, id, request)` của AdminController.
11. AdminController gọi phương thức `updateRoles(adminId, id, request)` của AdminUserService.
12. AdminUserService gọi phương thức `findById(id)` của UserRepository.
13. UserRepository trả về cho AdminUserService: Thông tin hiện tại.
14. AdminUserService gọi phương thức `updateRoles(...)` của UserRepository.
15. UserRepository trả về cho AdminUserService: Tài khoản với vai trò mới.
16. AdminUserService gọi phương thức `record(rolesChangedEvent)` của AuditLogService.
17. AuditLogService gọi phương thức `insert(log)` của AuditLogRepository.
18. AuditLogRepository trả về cho AuditLogService: Bản ghi nhật ký.
19. AuditLogService trả về cho AdminUserService: Hoàn tất ghi nhật ký.
20. AdminUserService trả về cho AdminController: Vai trò sau cập nhật.
21. AdminController trả về cho Quản lý người dùng trên web: Vai trò sau cập nhật.
22. Quản lý người dùng trên web hiển thị cho người dùng: Thông báo cập nhật quyền thành công.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Quản lý người dùng trên web
    participant AdminController as «control» AdminController
    participant AdminUserService as «control» AdminUserService
    participant UserRepository as «repository» UserRepository
    participant AuditLogService as «control» AuditLogService
    participant AuditLogRepository as «repository» AuditLogRepository
    U->>UI: Chọn tài khoản cần cấp quyền nghiên cứu
    UI->>AdminController: user(id)
    AdminController->>AdminUserService: getUser(id)
    AdminUserService->>UserRepository: findById(id)
    UserRepository-->>AdminUserService: Tài khoản cần quản lý
    AdminUserService-->>AdminController: Thông tin tài khoản
    AdminController-->>UI: Thông tin tài khoản
    UI-->>U: Thông tin tài khoản
    U->>UI: Thêm vai trò RESEARCHER và xác nhận
    UI->>AdminController: updateRoles(principal, id, request)
    AdminController->>AdminUserService: updateRoles(adminId, id, request)
    AdminUserService->>UserRepository: findById(id)
    UserRepository-->>AdminUserService: Thông tin hiện tại
    Note over AdminUserService: Kiểm tra quy tắc thay đổi vai trò.
    AdminUserService->>UserRepository: updateRoles(...)
    UserRepository-->>AdminUserService: Tài khoản với vai trò mới
    AdminUserService->>AuditLogService: record(rolesChangedEvent)
    AuditLogService->>AuditLogRepository: insert(log)
    AuditLogRepository-->>AuditLogService: Bản ghi nhật ký
    AuditLogService-->>AdminUserService: Hoàn tất ghi nhật ký
    AdminUserService-->>AdminController: Vai trò sau cập nhật
    AdminController-->>UI: Vai trò sau cập nhật
    UI-->>U: Thông báo cập nhật quyền thành công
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
actor "Người dùng" as U
participant "«boundary»\nQuản lý người dùng trên web" as UI
participant "«control»\nAdminController" as AdminController
participant "«control»\nAdminUserService" as AdminUserService
participant "«repository»\nUserRepository" as UserRepository
participant "«control»\nAuditLogService" as AuditLogService
participant "«repository»\nAuditLogRepository" as AuditLogRepository
U -> UI : Chọn tài khoản cần cấp quyền nghiên cứu
UI -> AdminController : user(id)
AdminController -> AdminUserService : getUser(id)
AdminUserService -> UserRepository : findById(id)
UserRepository --> AdminUserService : Tài khoản cần quản lý
AdminUserService --> AdminController : Thông tin tài khoản
AdminController --> UI : Thông tin tài khoản
UI --> U : Thông tin tài khoản
U -> UI : Thêm vai trò RESEARCHER và xác nhận
UI -> AdminController : updateRoles(principal, id, request)
AdminController -> AdminUserService : updateRoles(adminId, id, request)
AdminUserService -> UserRepository : findById(id)
UserRepository --> AdminUserService : Thông tin hiện tại
note over AdminUserService : Kiểm tra quy tắc thay đổi vai trò.
AdminUserService -> UserRepository : updateRoles(...)
UserRepository --> AdminUserService : Tài khoản với vai trò mới
AdminUserService -> AuditLogService : record(rolesChangedEvent)
AuditLogService -> AuditLogRepository : insert(log)
AuditLogRepository --> AuditLogService : Bản ghi nhật ký
AuditLogService --> AdminUserService : Hoàn tất ghi nhật ký
AdminUserService --> AdminController : Vai trò sau cập nhật
AdminController --> UI : Vai trò sau cập nhật
UI --> U : Thông báo cập nhật quyền thành công
@enduml
```

**Kết quả:** Vai trò của tài khoản được cập nhật và nhật ký lưu lại người thực hiện cùng thông tin trước, sau thay đổi.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `AccountActivityRepositories` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng AccountActivityRepositories; tiếp nhận `load()`. |
| `AccountService` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng AccountService; tiếp nhận `getActivities(...)`. |
| `AuthController` | **Control** | API backend — authen-service | Đối tượng AuthController; tiếp nhận `myAuditLogs(...)`. |
| `AuditLogService` | **Control** | Xử lý backend — authen-service | Đối tượng AuditLogService; tiếp nhận `searchOwn(...)`. |
| `AuditLogRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng AuditLogRepository; tiếp nhận `search(filter, pageable)`. |

**Mục tiêu và điều kiện trên app:** Người dùng mở Lịch sử hoạt động và xem trang đầu của nhật ký cá nhân trên app. Người dùng đã đăng nhập và tài khoản có các bản ghi hoạt động để hiển thị.

**Kịch bản trên app:**

1. Người dùng thao tác trên Lịch sử hoạt động cá nhân: Mở Lịch sử hoạt động từ Tài khoản.
2. Lịch sử hoạt động cá nhân gọi phương thức `load()` của AccountActivityRepositories.
3. AccountActivityRepositories gọi phương thức `getActivities(...)` của AccountService.
4. AccountService gọi phương thức `myAuditLogs(...)` của AuthController.
5. AuthController gọi phương thức `searchOwn(...)` của AuditLogService.
6. AuditLogService gọi phương thức `search(filter, pageable)` của AuditLogRepository.
7. AuditLogRepository trả về cho AuditLogService: Các bản ghi thuộc tài khoản.
8. AuditLogService trả về cho AuthController: Trang nhật ký cá nhân.
9. AuthController trả về cho AccountService: Trang nhật ký cá nhân.
10. AccountService trả về cho AccountActivityRepositories: Trang nhật ký cá nhân.
11. AccountActivityRepositories trả về cho Lịch sử hoạt động cá nhân: Hoạt động cá nhân được nhóm theo ngày.
12. Lịch sử hoạt động cá nhân hiển thị cho người dùng: Lịch sử hoạt động cá nhân.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Lịch sử hoạt động cá nhân
    participant AccountActivityRepositories as «control» AccountActivityRepositories
    participant AccountService as «control» AccountService
    participant AuthController as «control» AuthController
    participant AuditLogService as «control» AuditLogService
    participant AuditLogRepository as «repository» AuditLogRepository
    U->>UI: Mở Lịch sử hoạt động từ Tài khoản
    UI->>AccountActivityRepositories: load()
    AccountActivityRepositories->>AccountService: getActivities(...)
    AccountService->>AuthController: myAuditLogs(...)
    AuthController->>AuditLogService: searchOwn(...)
    AuditLogService->>AuditLogRepository: search(filter, pageable)
    AuditLogRepository-->>AuditLogService: Các bản ghi thuộc tài khoản
    AuditLogService-->>AuthController: Trang nhật ký cá nhân
    AuthController-->>AccountService: Trang nhật ký cá nhân
    AccountService-->>AccountActivityRepositories: Trang nhật ký cá nhân
    AccountActivityRepositories-->>UI: Hoạt động cá nhân được nhóm theo ngày
    UI-->>U: Lịch sử hoạt động cá nhân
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
actor "Người dùng trên app" as U
participant "«boundary»\nLịch sử hoạt động cá nhân" as UI
participant "«control»\nAccountActivityRepositories" as AccountActivityRepositories
participant "«control»\nAccountService" as AccountService
participant "«control»\nAuthController" as AuthController
participant "«control»\nAuditLogService" as AuditLogService
participant "«repository»\nAuditLogRepository" as AuditLogRepository
U -> UI : Mở Lịch sử hoạt động từ Tài khoản
UI -> AccountActivityRepositories : load()
AccountActivityRepositories -> AccountService : getActivities(...)
AccountService -> AuthController : myAuditLogs(...)
AuthController -> AuditLogService : searchOwn(...)
AuditLogService -> AuditLogRepository : search(filter, pageable)
AuditLogRepository --> AuditLogService : Các bản ghi thuộc tài khoản
AuditLogService --> AuthController : Trang nhật ký cá nhân
AuthController --> AccountService : Trang nhật ký cá nhân
AccountService --> AccountActivityRepositories : Trang nhật ký cá nhân
AccountActivityRepositories --> UI : Hoạt động cá nhân được nhóm theo ngày
UI --> U : Lịch sử hoạt động cá nhân
@enduml
```

**Kết quả trên app:** App hiển thị trang nhật ký của chính tài khoản, nhóm các hoạt động theo ngày.

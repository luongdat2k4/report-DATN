### 4.11. Module quản lý hồ sơ và tùy chọn cá nhân

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.11. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn: Cập nhật hồ sơ.**

**Điều kiện:** Người dùng đã đăng nhập và mở hồ sơ; các trường chỉnh sửa hợp lệ.

**Các đối tượng chính:** Cập nhật hồ sơ (web); AuthController; AuthService; UserRepository.

**Kịch bản:**

1. Người dùng sửa họ tên, số điện thoại hoặc đơn vị công tác và chọn Lưu.
2. Giao diện gọi `AuthController.updateProfile(principal, request)`.
3. AuthController gọi `AuthService.updateProfile(userId, request)` để lưu hồ sơ và ghi nhật ký.
4. Thông tin hồ sơ mới trả về giao diện; giao diện cập nhật hiển thị.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Cập nhật hồ sơ (web)
    participant AuthController as «control» AuthController
    participant AuthService as «control» AuthService
    participant UserRepository as «repository» UserRepository
    U->>UI: Chỉnh hồ sơ và chọn Lưu
    activate UI
    UI->>AuthController: updateProfile(principal, request)
    activate AuthController
    AuthController->>AuthService: updateProfile(userId, request)
    activate AuthService
    AuthService->>UserRepository: updateProfile(...)
    activate UserRepository
    UserRepository-->>AuthService: Tài khoản đã cập nhật
    deactivate UserRepository
    Note over AuthService: Ghi nhật ký và dựng phản hồi hồ sơ.
    AuthService-->>AuthController: Hồ sơ mới
    deactivate AuthService
    AuthController-->>UI: Hồ sơ mới
    deactivate AuthController
    UI-->>U: Hiển thị hồ sơ mới
    deactivate UI
```

**Hình 2.50: Biểu đồ tuần tự cập nhật hồ sơ trên web**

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
boundary "Cập nhật hồ sơ (web)" as UI
control "AuthController" as AuthController
control "AuthService" as AuthService
participant "«repository»\nUserRepository" as UserRepository
U -> UI : Chỉnh hồ sơ và chọn Lưu
activate UI
UI -> AuthController : updateProfile(principal, request)
activate AuthController
AuthController -> AuthService : updateProfile(userId, request)
activate AuthService
AuthService -> UserRepository : updateProfile(...)
activate UserRepository
UserRepository --> AuthService : Tài khoản đã cập nhật
deactivate UserRepository
note over AuthService : Ghi nhật ký và dựng phản hồi hồ sơ.
AuthService --> AuthController : Hồ sơ mới
deactivate AuthService
AuthController --> UI : Hồ sơ mới
deactivate AuthController
UI --> U : Hiển thị hồ sơ mới
deactivate UI
@enduml
```

**Kết quả:** Hồ sơ cá nhân được lưu và hiển thị thông tin mới.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn: Cập nhật hồ sơ.**

**Điều kiện:** Người dùng đã đăng nhập và mở hồ sơ; các trường chỉnh sửa hợp lệ.

**Các đối tượng chính:** Cập nhật hồ sơ (app); AccountProfileRepositories; AccountService; AuthController; AuthService.

**Kịch bản:**

1. Người dùng sửa họ tên, số điện thoại hoặc đơn vị công tác và chọn Lưu.
2. Giao diện gọi `AccountProfileRepositories.save(...)`, chuyển yêu cầu qua `AccountService.updateProfile(request)`.
3. AuthController gọi `AuthService.updateProfile(userId, request)` để lưu hồ sơ và ghi nhật ký.
4. Thông tin hồ sơ mới trả về giao diện; giao diện cập nhật hiển thị.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Cập nhật hồ sơ (app)
    participant AccountProfileRepositories as «control» AccountProfileRepositories
    participant AccountService as «control» AccountService
    participant AuthController as «control» AuthController
    participant AuthService as «control» AuthService
    U->>UI: Chỉnh hồ sơ và chọn Lưu
    activate UI
    UI->>AccountProfileRepositories: save(...)
    activate AccountProfileRepositories
    AccountProfileRepositories->>AccountService: updateProfile(request)
    activate AccountService
    AccountService->>AuthController: updateProfile(principal, request)
    activate AuthController
    AuthController->>AuthService: updateProfile(userId, request)
    activate AuthService
    Note over AuthService: Kiểm tra dữ liệu, lưu hồ sơ và ghi nhật ký.
    AuthService-->>AuthController: Hồ sơ mới
    deactivate AuthService
    AuthController-->>AccountService: Hồ sơ mới
    deactivate AuthController
    AccountService-->>AccountProfileRepositories: Hồ sơ mới
    deactivate AccountService
    AccountProfileRepositories-->>UI: true
    deactivate AccountProfileRepositories
    UI-->>U: Hiển thị hồ sơ mới
    deactivate UI
```

**Hình 2.51: Biểu đồ tuần tự cập nhật hồ sơ trên ứng dụng di động**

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
boundary "Cập nhật hồ sơ (app)" as UI
control "AccountProfileRepositories" as AccountProfileRepositories
control "AccountService" as AccountService
control "AuthController" as AuthController
control "AuthService" as AuthService
U -> UI : Chỉnh hồ sơ và chọn Lưu
activate UI
UI -> AccountProfileRepositories : save(...)
activate AccountProfileRepositories
AccountProfileRepositories -> AccountService : updateProfile(request)
activate AccountService
AccountService -> AuthController : updateProfile(principal, request)
activate AuthController
AuthController -> AuthService : updateProfile(userId, request)
activate AuthService
note over AuthService : Kiểm tra dữ liệu, lưu hồ sơ và ghi nhật ký.
AuthService --> AuthController : Hồ sơ mới
deactivate AuthService
AuthController --> AccountService : Hồ sơ mới
deactivate AuthController
AccountService --> AccountProfileRepositories : Hồ sơ mới
deactivate AccountService
AccountProfileRepositories --> UI : true
deactivate AccountProfileRepositories
UI --> U : Hiển thị hồ sơ mới
deactivate UI
@enduml
```

**Kết quả:** Hồ sơ cá nhân được lưu và hiển thị thông tin mới.

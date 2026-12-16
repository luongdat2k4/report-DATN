### 4.1. Module đăng ký tài khoản

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.1. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn: Đăng ký.**

**Điều kiện:** Người dùng đang ở biểu mẫu đăng ký; thông tin hợp lệ, định danh chưa được sử dụng và dịch vụ hoạt động.

**Các đối tượng chính:** Đăng ký (web); AuthController; AuthService; UserRepository; TokenService.

**Kịch bản:**

1. Người dùng nhập thông tin và xác nhận đăng ký; trên app đã đồng ý điều khoản.
2. Giao diện gửi register(request) tới AuthController; controller gọi `AuthService.register(request)`.
3. AuthService tạo tài khoản USER, lưu thông tin xác thực và cấp phiên đăng nhập.
4. Kết quả trả về giao diện; giao diện lưu phiên và mở trang chính.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Đăng ký (web)
    participant AuthController as «control» AuthController
    participant AuthService as «control» AuthService
    participant UserRepository as «repository» UserRepository
    participant TokenService as «control» TokenService
    U->>UI: Nhập thông tin và chọn Đăng ký
    activate UI
    UI->>AuthController: register(request)
    activate AuthController
    AuthController->>AuthService: register(request)
    activate AuthService
    AuthService->>UserRepository: insert(user)
    activate UserRepository
    UserRepository-->>AuthService: user
    deactivate UserRepository
    Note over AuthService: Lưu thông tin xác thực và ghi nhật ký.
    AuthService->>TokenService: issueTokens(user)
    activate TokenService
    TokenService-->>AuthService: AuthResponse
    deactivate TokenService
    AuthService-->>AuthController: AuthResponse
    deactivate AuthService
    AuthController-->>UI: AuthResponse
    deactivate AuthController
    Note over UI: Lưu phiên đăng nhập.
    UI-->>U: Thông báo thành công và mở trang chính
    deactivate UI
```

**Hình 2.30: Biểu đồ tuần tự đăng ký trên web**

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
boundary "Đăng ký (web)" as UI
control "AuthController" as AuthController
control "AuthService" as AuthService
participant "«repository»\nUserRepository" as UserRepository
control "TokenService" as TokenService
U -> UI : Nhập thông tin và chọn Đăng ký
activate UI
UI -> AuthController : register(request)
activate AuthController
AuthController -> AuthService : register(request)
activate AuthService
AuthService -> UserRepository : insert(user)
activate UserRepository
UserRepository --> AuthService : user
deactivate UserRepository
note over AuthService : Lưu thông tin xác thực và ghi nhật ký.
AuthService -> TokenService : issueTokens(user)
activate TokenService
TokenService --> AuthService : AuthResponse
deactivate TokenService
AuthService --> AuthController : AuthResponse
deactivate AuthService
AuthController --> UI : AuthResponse
deactivate AuthController
note over UI : Lưu phiên đăng nhập.
UI --> U : Thông báo thành công và mở trang chính
deactivate UI
@enduml
```

**Kết quả:** Tài khoản USER được tạo; người dùng được đăng nhập và mở trang chính.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn: Đăng ký.**

**Điều kiện:** Người dùng đang ở biểu mẫu đăng ký; thông tin hợp lệ, định danh chưa được sử dụng và dịch vụ hoạt động.

**Các đối tượng chính:** Đăng ký (app); AuthRepositories; AuthService (Flutter); AuthController; AuthService.

**Kịch bản:**

1. Người dùng nhập thông tin và xác nhận đăng ký; trên app đã đồng ý điều khoản.
2. Giao diện gọi `AuthRepositories.register(...)`; lớp này gửi yêu cầu qua AuthService (Flutter) tới AuthController.
3. AuthService tạo tài khoản USER, lưu thông tin xác thực và cấp phiên đăng nhập.
4. Kết quả trả về giao diện; giao diện lưu phiên và mở Dự báo.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Đăng ký (app)
    participant AuthRepositories as «control» AuthRepositories
    participant AuthServiceApp as «control» AuthService (Flutter)
    participant AuthController as «control» AuthController
    participant AuthService as «control» AuthService
    U->>UI: Nhập thông tin và chọn Đăng ký
    activate UI
    UI->>AuthRepositories: register(...)
    activate AuthRepositories
    AuthRepositories->>AuthServiceApp: register(request)
    activate AuthServiceApp
    AuthServiceApp->>AuthController: register(request)
    activate AuthController
    AuthController->>AuthService: register(request)
    activate AuthService
    Note over AuthService: Tạo tài khoản USER, lưu thông tin xác thực và cấp phiên.
    AuthService-->>AuthController: AuthResponse
    deactivate AuthService
    AuthController-->>AuthServiceApp: AuthResponse
    deactivate AuthController
    AuthServiceApp-->>AuthRepositories: AuthSessionModel
    deactivate AuthServiceApp
    AuthRepositories-->>UI: true
    deactivate AuthRepositories
    Note over AuthRepositories: Lưu phiên đăng nhập.
    UI-->>U: Thông báo thành công và mở Dự báo
    deactivate UI
```

**Hình 2.31: Biểu đồ tuần tự đăng ký trên ứng dụng di động**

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
boundary "Đăng ký (app)" as UI
control "AuthRepositories" as AuthRepositories
control "AuthService (Flutter)" as AuthServiceApp
control "AuthController" as AuthController
control "AuthService" as AuthService
U -> UI : Nhập thông tin và chọn Đăng ký
activate UI
UI -> AuthRepositories : register(...)
activate AuthRepositories
AuthRepositories -> AuthServiceApp : register(request)
activate AuthServiceApp
AuthServiceApp -> AuthController : register(request)
activate AuthController
AuthController -> AuthService : register(request)
activate AuthService
note over AuthService : Tạo tài khoản USER, lưu thông tin xác thực và cấp phiên.
AuthService --> AuthController : AuthResponse
deactivate AuthService
AuthController --> AuthServiceApp : AuthResponse
deactivate AuthController
AuthServiceApp --> AuthRepositories : AuthSessionModel
deactivate AuthServiceApp
AuthRepositories --> UI : true
deactivate AuthRepositories
note over AuthRepositories : Lưu phiên đăng nhập.
UI --> U : Thông báo thành công và mở Dự báo
deactivate UI
@enduml
```

**Kết quả:** Tài khoản USER được tạo; người dùng được đăng nhập và mở Dự báo.

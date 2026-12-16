### 4.2. Module đăng nhập và cấp lại phiên đăng nhập

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.2. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn: Đăng nhập.**

**Điều kiện:** Người dùng đang ở Đăng nhập; tài khoản hoạt động, thông tin xác thực đúng. Hình chọn phương thức thư điện tử và mật khẩu.

**Các đối tượng chính:** Đăng nhập (web); AuthController; AuthService; UserRepository; TokenService.

**Kịch bản:**

1. Người dùng nhập thư điện tử, mật khẩu và chọn Đăng nhập.
2. Giao diện gọi `AuthController.login(request)`; controller chuyển tới AuthService.
3. AuthService xác thực tài khoản và cấp phiên đăng nhập.
4. Kết quả trả về; giao diện lưu phiên và mở trang chính.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Đăng nhập (web)
    participant AuthController as «control» AuthController
    participant AuthService as «control» AuthService
    participant UserRepository as «repository» UserRepository
    participant TokenService as «control» TokenService
    U->>UI: Nhập thư điện tử, mật khẩu và chọn Đăng nhập
    activate UI
    UI->>AuthController: login(request)
    activate AuthController
    AuthController->>AuthService: login(request)
    activate AuthService
    AuthService->>UserRepository: findByEmail(email)
    activate UserRepository
    UserRepository-->>AuthService: user
    deactivate UserRepository
    Note over AuthService: Xác thực mật khẩu và trạng thái tài khoản.
    AuthService->>TokenService: issueTokens(user)
    activate TokenService
    TokenService-->>AuthService: AuthResponse
    deactivate TokenService
    AuthService-->>AuthController: AuthResponse
    deactivate AuthService
    AuthController-->>UI: AuthResponse
    deactivate AuthController
    Note over UI: Lưu phiên đăng nhập.
    UI-->>U: Mở trang chính
    deactivate UI
```

**Hình 2.32: Biểu đồ tuần tự đăng nhập trên web**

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
boundary "Đăng nhập (web)" as UI
control "AuthController" as AuthController
control "AuthService" as AuthService
participant "«repository»\nUserRepository" as UserRepository
control "TokenService" as TokenService
U -> UI : Nhập thư điện tử, mật khẩu và chọn Đăng nhập
activate UI
UI -> AuthController : login(request)
activate AuthController
AuthController -> AuthService : login(request)
activate AuthService
AuthService -> UserRepository : findByEmail(email)
activate UserRepository
UserRepository --> AuthService : user
deactivate UserRepository
note over AuthService : Xác thực mật khẩu và trạng thái tài khoản.
AuthService -> TokenService : issueTokens(user)
activate TokenService
TokenService --> AuthService : AuthResponse
deactivate TokenService
AuthService --> AuthController : AuthResponse
deactivate AuthService
AuthController --> UI : AuthResponse
deactivate AuthController
note over UI : Lưu phiên đăng nhập.
UI --> U : Mở trang chính
deactivate UI
@enduml
```

**Kết quả:** Người dùng được cấp phiên hợp lệ và vào màn hình chính.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn: Đăng nhập.**

**Điều kiện:** Người dùng đang ở Đăng nhập; tài khoản hoạt động, thông tin xác thực đúng. Hình chọn phương thức thư điện tử và mật khẩu.

**Các đối tượng chính:** Đăng nhập (app); AuthRepositories; AuthService (Flutter); AuthController; AuthService.

**Kịch bản:**

1. Người dùng nhập thư điện tử, mật khẩu và chọn Đăng nhập.
2. Giao diện gọi `AuthRepositories.login(...)`, gửi yêu cầu qua AuthService (Flutter) tới AuthController.
3. AuthService xác thực tài khoản và cấp phiên đăng nhập.
4. Kết quả trả về; giao diện lưu phiên theo lựa chọn ghi nhớ và mở Dự báo.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Đăng nhập (app)
    participant AuthRepositories as «control» AuthRepositories
    participant AuthServiceApp as «control» AuthService (Flutter)
    participant AuthController as «control» AuthController
    participant AuthService as «control» AuthService
    U->>UI: Nhập thư điện tử, mật khẩu và chọn Đăng nhập
    activate UI
    UI->>AuthRepositories: login(...)
    activate AuthRepositories
    AuthRepositories->>AuthServiceApp: login(email, password)
    activate AuthServiceApp
    AuthServiceApp->>AuthController: login(request)
    activate AuthController
    AuthController->>AuthService: login(request)
    activate AuthService
    Note over AuthService: Xác thực tài khoản và cấp phiên đăng nhập.
    AuthService-->>AuthController: AuthResponse
    deactivate AuthService
    AuthController-->>AuthServiceApp: AuthResponse
    deactivate AuthController
    AuthServiceApp-->>AuthRepositories: AuthSessionModel
    deactivate AuthServiceApp
    AuthRepositories-->>UI: true
    deactivate AuthRepositories
    Note over UI: Lưu phiên theo lựa chọn ghi nhớ.
    UI-->>U: Mở Dự báo
    deactivate UI
```

**Hình 2.33: Biểu đồ tuần tự đăng nhập trên ứng dụng di động**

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
boundary "Đăng nhập (app)" as UI
control "AuthRepositories" as AuthRepositories
control "AuthService (Flutter)" as AuthServiceApp
control "AuthController" as AuthController
control "AuthService" as AuthService
U -> UI : Nhập thư điện tử, mật khẩu và chọn Đăng nhập
activate UI
UI -> AuthRepositories : login(...)
activate AuthRepositories
AuthRepositories -> AuthServiceApp : login(email, password)
activate AuthServiceApp
AuthServiceApp -> AuthController : login(request)
activate AuthController
AuthController -> AuthService : login(request)
activate AuthService
note over AuthService : Xác thực tài khoản và cấp phiên đăng nhập.
AuthService --> AuthController : AuthResponse
deactivate AuthService
AuthController --> AuthServiceApp : AuthResponse
deactivate AuthController
AuthServiceApp --> AuthRepositories : AuthSessionModel
deactivate AuthServiceApp
AuthRepositories --> UI : true
deactivate AuthRepositories
note over UI : Lưu phiên theo lựa chọn ghi nhớ.
UI --> U : Mở Dự báo
deactivate UI
@enduml
```

**Kết quả:** Người dùng được cấp phiên hợp lệ và vào màn hình chính.

### 4.2. Module đăng nhập và cấp lại phiên đăng nhập

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.2 và biểu đồ hoạt động tại mục 3.2.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.2.

**Phạm vi biểu đồ:** Người dùng đăng nhập thành công bằng thư điện tử và mật khẩu rồi mở màn hình chính.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện đăng nhập / ứng dụng web trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API của `authen-service` | `AuthController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AuthService / TokenService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository`, `UserCredentialRepository`, `RefreshTokenRepository`, `AuditLogRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng đăng nhập thành công bằng thư điện tử và mật khẩu rồi mở màn hình chính. Tài khoản đang hoạt động, có thông tin xác thực bằng mật khẩu; thư điện tử và mật khẩu được nhập chính xác.

**Kịch bản trên web:**

1. Người dùng nhập thư điện tử, mật khẩu và chọn Đăng nhập trên giao diện.
2. Giao diện gọi hàm "`AuthController.login(request)`" để yêu cầu đăng nhập.
3. Bộ điều khiển gọi hàm "`AuthService.login(request)`" để xác thực thông tin.
4. Dịch vụ xử lý gọi các hàm "`UserRepository.findByEmail(email)`", "`UserCredentialRepository.findById(userId)`" để đọc tài khoản và thông tin xác thực bằng mật khẩu.
5. Kho dữ liệu trả tài khoản, trạng thái và passwordHash cho dịch vụ xử lý.
6. Dịch vụ xử lý thực hiện lời gọi "`AuthServiceImpl.authenticate(user, password)`" để kiểm tra trạng thái và đối chiếu mật khẩu.
7. Dịch vụ xử lý gọi hàm "`UserRepository.updateLastLoginAt(...)`" để cập nhật lần đăng nhập gần nhất.
8. Dịch vụ xử lý thực hiện lời gọi "`TokenService.issueTokens(user)`" để sinh cặp token.
9. Dịch vụ xử lý gọi các hàm "`RefreshTokenRepository.insert(token)`", "`AuditLogRepository.insert(log)`" để lưu băm refresh token và nhật ký đăng nhập thành công.
10. Dịch vụ xử lý trả tài khoản và cặp token cho bộ điều khiển.
11. Bộ điều khiển trả kết quả đăng nhập cho giao diện.
12. Giao diện mở màn hình chính cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện đăng nhập / ứng dụng web trên web
    participant C as «control» AuthController
    participant S as «control» AuthService / TokenService
    participant D as Repository / weather_auth_db (Lifeline gộp)
    U->>UI: Nhập thư điện tử, mật khẩu và chọn Đăng nhập
    UI->>C: AuthController.login(request)
    C->>S: AuthService.login(request)
    S->>D: UserRepository.findByEmail(email)#59; UserCredentialRepository.findById(userId)
    D-->>S: Tài khoản, trạng thái và passwordHash
    S->>S: AuthServiceImpl.authenticate(user, password)
    S->>D: UserRepository.updateLastLoginAt(...)
    S->>S: TokenService.issueTokens(user)
    S->>D: RefreshTokenRepository.insert(token)#59; AuditLogRepository.insert(log)
    S-->>C: Tài khoản và cặp token
    C-->>UI: Kết quả đăng nhập
    UI-->>U: Mở màn hình chính
```

**Hình 21a: Biểu đồ tuần tự đăng nhập bằng thư điện tử và mật khẩu trên web**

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
participant "«boundary»\nGiao diện đăng nhập / ứng\ndụng web trên web" as UI
participant "«control»\nAuthController" as C
participant "«control»\nAuthService / TokenService" as S
participant "Repository /\nweather_auth_db (Lifeline\ngộp)" as D
U -> UI : Nhập thư điện tử, mật khẩu và chọn Đăng\nnhập
UI -> C : AuthController.login(request)
C -> S : AuthService.login(request)
S -> D : UserRepository.findByEmail(email);\nUserCredentialRepository.findById(userId)
activate D
D --> S : Tài khoản, trạng thái và passwordHash
deactivate D
activate S
S -> S : AuthServiceImpl.authenticate(user, password)
deactivate S
S -> D : UserRepository.updateLastLoginAt(...)
activate S
S -> S : TokenService.issueTokens(user)
deactivate S
S -> D : RefreshTokenRepository.insert(token);\nAuditLogRepository.insert(log)
S --> C : Tài khoản và cặp token
C --> UI : Kết quả đăng nhập
UI --> U : Mở màn hình chính
@enduml
```

**Kết quả:** Người dùng nhận được cặp token và truy cập màn hình chính bằng phiên vừa được cấp.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Đăng nhập trên app: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `AuthRepositories / AuthService`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | API authen-service | `AuthController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Nghiệp vụ authen-service | `AuthService / TokenService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** | Repository và MongoDB weather_auth_db | `UserRepository`, `UserCredentialRepository`, `RefreshTokenRepository`, `AuditLogRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |
| L | **Lifeline thường** | Lưu trữ trên thiết bị | `TokenStorage`; phiên kết thúc qua `SessionManager`. |

**Mục tiêu và điều kiện trên app:** Người dùng đăng nhập bằng thư điện tử và mật khẩu trên app, chọn ghi nhớ phiên và chuyển đến Dự báo. Người dùng đang ở màn hình Đăng nhập; tài khoản hoạt động, thông tin nhập chính xác và lựa chọn ghi nhớ đã được xác định.

**Kịch bản trên app:**

1. Người dùng nhập thư điện tử, mật khẩu, chọn ghi nhớ và Đăng nhập trên giao diện.
2. Giao diện gọi hàm "`AuthRepositories.login(...)`" để kiểm tra dữ liệu và thực hiện đăng nhập bằng mật khẩu.
3. Bộ xử lý trên app gọi hàm "`AuthController.login(request)`" để đăng nhập bằng định danh và mật khẩu.
4. Bộ điều khiển gọi hàm "`AuthService.login(request)`" để xác thực và cấp phiên.
5. Dịch vụ xử lý gọi các hàm "`UserRepository.findByEmail(email)`", "`UserCredentialRepository.findById(userId)`", "`RefreshTokenRepository.insert(token)`", "`AuditLogRepository.insert(log)`" để đọc thông tin xác thực, lưu phiên và ghi nhật ký đăng nhập thành công.
6. Dịch vụ xử lý trả tài khoản và cặp token cho bộ điều khiển.
7. Bộ điều khiển trả kết quả đăng nhập thành công cho bộ xử lý trên app.
8. Bộ xử lý trên app gọi hàm "`TokenStorage.save(...)`" để lưu cặp mã theo lựa chọn ghi nhớ.
9. Bộ xử lý trên app trả mở Dự báo và xóa các màn hình xác thực cho giao diện.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Đăng nhập trên app
    participant M as «control» AuthRepositories / AuthService
    participant L as TokenStorage trên thiết bị
    participant C as «control» AuthController
    participant S as «control» AuthService / TokenService
    participant D as Repository / weather_auth_db
    U->>UI: Nhập thư điện tử, mật khẩu, chọn ghi nhớ và Đăng nhập
    UI->>M: AuthRepositories.login(...)
    M->>C: AuthController.login(request)
    C->>S: AuthService.login(request)
    S->>D: UserRepository.findByEmail(email)#59; UserCredentialRepository.findById(userId)#59; RefreshTokenRepository.insert(token)#59; AuditLogRepository.insert(log)
    S-->>C: Tài khoản và cặp token
    C-->>M: Kết quả đăng nhập thành công
    M->>L: TokenStorage.save(...)
    M-->>UI: Mở Dự báo và xóa các màn hình xác thực
```

**Hình 21b: Biểu đồ tuần tự đăng nhập bằng thư điện tử và mật khẩu trên ứng dụng di động**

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
participant "«boundary»\nĐăng nhập trên app" as UI
participant "«control»\nAuthRepositories /\nAuthService" as M
participant "TokenStorage trên thiết bị" as L
participant "«control»\nAuthController" as C
participant "«control»\nAuthService / TokenService" as S
participant "Repository /\nweather_auth_db" as D
U -> UI : Nhập thư điện tử, mật khẩu, chọn ghi nhớ và\nĐăng nhập
UI -> M : AuthRepositories.login(...)
M -> C : AuthController.login(request)
C -> S : AuthService.login(request)
S -> D : UserRepository.findByEmail(email);\nUserCredentialRepository.findById(userId);\nRefreshTokenRepository.insert(token);\nAuditLogRepository.insert(log)
S --> C : Tài khoản và cặp token
C --> M : Kết quả đăng nhập thành công
M -> L : TokenStorage.save(...)
M --> UI : Mở Dự báo và xóa các màn hình xác thực
@enduml
```

**Kết quả trên app:** App lưu token theo lựa chọn ghi nhớ và mở Dự báo sau khi đăng nhập thành công.

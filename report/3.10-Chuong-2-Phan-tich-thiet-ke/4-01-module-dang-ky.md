### 4.1. Module đăng ký tài khoản

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.1 và biểu đồ hoạt động tại mục 3.1.

**Luồng trên web**

Kịch bản dưới đây mô tả trình tự tương tác được thể hiện trong biểu đồ tuần tự đăng ký tài khoản, tương ứng với chức năng tại mục 2.1.

**Phạm vi biểu đồ:** Khách đăng ký tài khoản bằng thư điện tử, số điện thoại và mật khẩu hợp lệ, sau đó nhận phiên đăng nhập và mở màn hình chính.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Khách chưa đăng nhập, thực hiện đăng ký tài khoản mới. |
| UI | **Boundary** | Tầng trình bày web | Giao diện đăng ký tài khoản trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API của `authen-service` | `AuthController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AuthService / TokenService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository`, `UserCredentialRepository`, `RefreshTokenRepository`, `AuditLogRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Khách đăng ký tài khoản bằng thư điện tử, số điện thoại và mật khẩu hợp lệ, sau đó nhận phiên đăng nhập và mở màn hình chính. Khách đang ở biểu mẫu đăng ký; thông tin nhập hợp lệ, thư điện tử và số điện thoại chưa được sử dụng.

**Kịch bản trên web:**

1. Người dùng nhập thông tin và chọn Đăng ký trên giao diện.
2. Giao diện gọi hàm "`AuthController.register(request)`" để gửi thông tin đăng ký.
3. Bộ điều khiển gọi hàm "`AuthService.register(request)`" để kiểm tra và xử lý đăng ký.
4. Dịch vụ xử lý gọi các hàm "`UserRepository.existsByEmail(email)`", "`UserRepository.existsByPhone(phone)`" để kiểm tra thư điện tử và số điện thoại chưa được sử dụng.
5. Kho dữ liệu trả kết quả kiểm tra định danh cho dịch vụ xử lý.
6. Dịch vụ xử lý thực hiện các lời gọi "`PasswordEncoder.encode(password)`", "`UserMapper.toNewUser(...)`" để băm mật khẩu, gán vai trò USER.
7. Dịch vụ xử lý gọi các hàm "`UserRepository.insert(user)`", "`UserCredentialRepository.insert(credential)`" để tạo User và UserCredential.
8. Kho dữ liệu trả tài khoản đã tạo cho dịch vụ xử lý.
9. Dịch vụ xử lý thực hiện lời gọi "`TokenService.issueTokens(user)`" để sinh cặp access token và refresh token.
10. Dịch vụ xử lý gọi các hàm "`RefreshTokenRepository.insert(token)`", "`AuditLogRepository.insert(log)`" để lưu băm refresh token và nhật ký đăng ký.
11. Kho dữ liệu trả kết quả lưu cho dịch vụ xử lý.
12. Dịch vụ xử lý trả thông tin tài khoản và cặp token cho bộ điều khiển.
13. Bộ điều khiển trả đăng ký thành công cho giao diện.
14. Giao diện mở màn hình chính cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện đăng ký tài khoản trên web
    participant C as «control» AuthController
    participant S as «control» AuthService / TokenService
    participant D as Repository / weather_auth_db (Lifeline gộp)
    U->>UI: Nhập thông tin và chọn Đăng ký
    UI->>C: AuthController.register(request)
    C->>S: AuthService.register(request)
    S->>D: UserRepository.existsByEmail(email)#59; UserRepository.existsByPhone(phone)
    D-->>S: Kết quả kiểm tra định danh
    S->>S: PasswordEncoder.encode(password)#59; UserMapper.toNewUser(...)
    S->>D: UserRepository.insert(user)#59; UserCredentialRepository.insert(credential)
    D-->>S: Tài khoản đã tạo
    S->>S: TokenService.issueTokens(user)
    S->>D: RefreshTokenRepository.insert(token)#59; AuditLogRepository.insert(log)
    D-->>S: Kết quả lưu
    S-->>C: Thông tin tài khoản và cặp token
    C-->>UI: Đăng ký thành công
    UI-->>U: Mở màn hình chính
```

**Hình 20a: Biểu đồ tuần tự đăng ký tài khoản thành công trên web**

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
participant "«boundary»\nGiao diện đăng ký tài khoản\ntrên web" as UI
participant "«control»\nAuthController" as C
participant "«control»\nAuthService / TokenService" as S
participant "Repository /\nweather_auth_db (Lifeline\ngộp)" as D
U -> UI : Nhập thông tin và chọn Đăng ký
UI -> C : AuthController.register(request)
C -> S : AuthService.register(request)
S -> D : UserRepository.existsByEmail(email);\nUserRepository.existsByPhone(phone)
activate D
D --> S : Kết quả kiểm tra định danh
deactivate D
activate S
S -> S : PasswordEncoder.encode(password);\nUserMapper.toNewUser(...)
deactivate S
S -> D : UserRepository.insert(user);\nUserCredentialRepository.insert(credential)
activate D
D --> S : Tài khoản đã tạo
deactivate D
activate S
S -> S : TokenService.issueTokens(user)
deactivate S
S -> D : RefreshTokenRepository.insert(token);\nAuditLogRepository.insert(log)
activate D
D --> S : Kết quả lưu
deactivate D
S --> C : Thông tin tài khoản và cặp token
C --> UI : Đăng ký thành công
UI --> U : Mở màn hình chính
@enduml
```

**Kết quả:** Tài khoản mới có vai trò USER; hệ thống lưu mật khẩu và refresh token dưới dạng băm, đồng thời cấp phiên đăng nhập cho người dùng.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Đăng ký trên app: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `AuthRepositories / AuthService`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | Tầng API của `authen-service` | `AuthController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AuthService / TokenService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository`, `UserCredentialRepository`, `RefreshTokenRepository`, `AuditLogRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |
| L | **Lifeline thường** | Lưu trữ trên thiết bị | `TokenStorage`: lưu cặp mã truy cập và làm mới. |

**Mục tiêu và điều kiện trên app:** Khách đăng ký từ màn hình Đăng nhập, đồng ý điều khoản và hoàn tất việc lưu phiên trước khi mở Dự báo. Khách nhập đầy đủ thông tin hợp lệ, xác nhận mật khẩu trùng khớp và đồng ý điều khoản; thư điện tử chưa được sử dụng.

**Kịch bản trên app:**

1. Người dùng mở Đăng ký từ Đăng nhập trên giao diện.
2. Giao diện hiển thị biểu mẫu và ô đồng ý điều khoản cho người dùng.
3. Người dùng nhập thông tin và chọn Đăng ký trên giao diện.
4. Giao diện gọi hàm "`AuthRepositories.register(...)`" để gửi dữ liệu và trạng thái đồng ý điều khoản.
5. Bộ xử lý trên app thực hiện lời gọi "`AuthRepositories._rejectInvalid(errors)`" để kiểm tra trường nhập và điều khoản.
6. Bộ xử lý trên app gọi hàm "`AuthController.register(request)`" để đăng ký tài khoản.
7. Bộ điều khiển gọi hàm "`AuthService.register(request)`" để kiểm tra và đăng ký tài khoản.
8. Dịch vụ xử lý gọi hàm "`UserRepository.existsByEmail(email)`" để tra cứu email và định danh liên quan.
9. Kho dữ liệu trả kết quả kiểm tra định danh cho dịch vụ xử lý.
10. Dịch vụ xử lý thực hiện các lời gọi "`PasswordEncoder.encode(password)`", "`UserMapper.toNewUser(...)`" để băm mật khẩu và gán vai trò USER.
11. Dịch vụ xử lý gọi các hàm "`UserRepository.insert(user)`", "`UserCredentialRepository.insert(credential)`" để tạo User và UserCredential.
12. Kho dữ liệu trả tài khoản đã tạo cho dịch vụ xử lý.
13. Dịch vụ xử lý thực hiện lời gọi "`TokenService.issueTokens(user)`" để sinh access token và refresh token.
14. Dịch vụ xử lý gọi các hàm "`RefreshTokenRepository.insert(token)`", "`AuditLogRepository.insert(log)`" để lưu băm refresh token và nhật ký đăng ký.
15. Dịch vụ xử lý trả tài khoản và cặp mã cho bộ điều khiển.
16. Bộ điều khiển trả kết quả đăng ký cho bộ xử lý trên app.
17. Bộ xử lý trên app gọi hàm "`TokenStorage.save(...)`" để lưu access token và refresh token.
18. Bộ lưu trữ trên thiết bị trả đã lưu cho bộ xử lý trên app.
19. Bộ xử lý trên app trả đăng ký thành công cho giao diện.
20. Giao diện thực hiện các lời gọi "`Navigator.of(context).pop(true)`", "`Navigator.of(context).pushAndRemoveUntil(...)`" để đóng Đăng ký, mở Dự báo và xóa màn hình xác thực.
21. Giao diện hiển thị màn hình Dự báo cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Khách trên app
    participant UI as «boundary» Đăng ký trên app
    participant M as «control» AuthRepositories / AuthService
    participant C as «control» AuthController
    participant S as «control» AuthService / TokenService
    participant D as Repository / weather_auth_db
    participant L as TokenStorage trên thiết bị
    U->>UI: Mở Đăng ký từ Đăng nhập
    UI-->>U: Biểu mẫu và ô đồng ý điều khoản
    U->>UI: Nhập thông tin và chọn Đăng ký
    UI->>M: AuthRepositories.register(...)
    M->>M: AuthRepositories._rejectInvalid(errors)
    M->>C: AuthController.register(request)
    C->>S: AuthService.register(request)
    S->>D: UserRepository.existsByEmail(email)
    D-->>S: Kết quả kiểm tra định danh
    S->>S: PasswordEncoder.encode(password)#59; UserMapper.toNewUser(...)
    S->>D: UserRepository.insert(user)#59; UserCredentialRepository.insert(credential)
    D-->>S: Tài khoản đã tạo
    S->>S: TokenService.issueTokens(user)
    S->>D: RefreshTokenRepository.insert(token)#59; AuditLogRepository.insert(log)
    S-->>C: Tài khoản và cặp mã
    C-->>M: Kết quả đăng ký
    M->>L: TokenStorage.save(...)
    L-->>M: Đã lưu
    M-->>UI: Đăng ký thành công
    UI->>UI: Navigator.of(context).pop(true)#59; Navigator.of(context).pushAndRemoveUntil(...)
    UI-->>U: Màn hình Dự báo
```

**Hình 20b: Biểu đồ tuần tự đăng ký tài khoản thành công trên ứng dụng di động**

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
actor "Khách trên app" as U
participant "«boundary»\nĐăng ký trên app" as UI
participant "«control»\nAuthRepositories /\nAuthService" as M
participant "«control»\nAuthController" as C
participant "«control»\nAuthService / TokenService" as S
participant "Repository /\nweather_auth_db" as D
participant "TokenStorage trên thiết bị" as L
U -> UI : Mở Đăng ký từ Đăng nhập
activate UI
UI --> U : Biểu mẫu và ô đồng ý điều khoản
deactivate UI
U -> UI : Nhập thông tin và chọn Đăng ký
UI -> M : AuthRepositories.register(...)
activate M
M -> M : AuthRepositories._rejectInvalid(errors)
deactivate M
M -> C : AuthController.register(request)
C -> S : AuthService.register(request)
S -> D : UserRepository.existsByEmail(email)
activate D
D --> S : Kết quả kiểm tra định danh
deactivate D
activate S
S -> S : PasswordEncoder.encode(password);\nUserMapper.toNewUser(...)
deactivate S
S -> D : UserRepository.insert(user);\nUserCredentialRepository.insert(credential)
activate D
D --> S : Tài khoản đã tạo
deactivate D
activate S
S -> S : TokenService.issueTokens(user)
deactivate S
S -> D : RefreshTokenRepository.insert(token);\nAuditLogRepository.insert(log)
S --> C : Tài khoản và cặp mã
C --> M : Kết quả đăng ký
M -> L : TokenStorage.save(...)
activate L
L --> M : Đã lưu
deactivate L
M --> UI : Đăng ký thành công
activate UI
UI -> UI : Navigator.of(context).pop(true);\nNavigator.of(context).pushAndRemoveUntil(...)
deactivate UI
UI --> U : Màn hình Dự báo
@enduml
```

**Kết quả trên app:** App lưu cặp token của tài khoản mới và chuyển người dùng đến màn hình Dự báo.

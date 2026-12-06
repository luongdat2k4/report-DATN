### 4.1. Module đăng ký tài khoản

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.1 cùng biểu đồ hoạt động tại mục 3.1. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản dưới đây mô tả trình tự tương tác được thể hiện trong biểu đồ tuần tự đăng ký tài khoản, tương ứng với chức năng tại mục 2.1.

**Phạm vi biểu đồ:** Đăng ký bằng thư điện tử và mật khẩu, bắt đầu khi khách gửi biểu mẫu. Biểu đồ thể hiện quá trình kiểm tra thông tin, phản hồi khi dữ liệu không hợp lệ hoặc trùng định danh, và tạo tài khoản kèm phiên đăng nhập khi thông tin hợp lệ.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Khách chưa đăng nhập, thực hiện đăng ký tài khoản mới. |
| UI | **Boundary** | Tầng trình bày web | Giao diện đăng ký tài khoản: biểu mẫu nhập họ tên, thư điện tử, số điện thoại tùy chọn, mật khẩu và xác nhận mật khẩu; gửi yêu cầu đăng ký, hiển thị lỗi và chuyển đến màn hình chính khi thành công. |
| C | **Control** | Tầng API của `authen-service` | `AuthController`: nhận yêu cầu đăng ký và trả phản hồi. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AuthService` (thực thi `AuthServiceImpl`), phối hợp `TokenService` và `AuditLogService`: tạo tài khoản, cấp token, ghi nhật ký. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository` → `users`; `UserCredentialRepository` → `user_credentials`; `RefreshTokenRepository` → `refresh_tokens`; `AuditLogRepository` → `audit_logs`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Khách gửi thông tin đăng ký bằng thư điện tử và mật khẩu để tạo tài khoản và nhận phiên đăng nhập. Khách đang ở biểu mẫu đăng ký; chức năng không yêu cầu đăng nhập trước đó.

**Kịch bản trên web:**

1. Người dùng nhập thông tin vào biểu mẫu trên giao diện đăng ký tài khoản và chọn "**Đăng ký**".
2. Giao diện đăng ký tài khoản gọi hàm "`AuthController.register(request)`" để gửi thông tin đăng ký.
3. Bộ điều khiển gọi hàm "`AuthService.register(request)`" để kiểm tra và xử lý đăng ký.
4. Dịch vụ xử lý gọi các hàm "`UserRepository.existsByEmail(email)`", "`UserRepository.existsByPhone(phone)`" để tra cứu email và số điện thoại nếu có.
5. Kho dữ liệu trả kết quả kiểm tra định danh cho dịch vụ "`AuthService`".
6. Nếu dữ liệu không hợp lệ hoặc trùng định danh, dịch vụ "`AuthService`" trả lỗi đăng ký cho bộ điều khiển "`AuthController`".
7. Bộ điều khiển "`AuthController`" trả mã lỗi và nội dung cần sửa về giao diện đăng ký tài khoản.
8. Giao diện đăng ký tài khoản hiển thị lỗi cho người dùng và giữ nguyên biểu mẫu, kết thúc xử lý yêu cầu trong trường hợp này.
9. Nếu thông tin hợp lệ, dịch vụ xử lý thực hiện các lời gọi "`PasswordEncoder.encode(password)`", "`UserMapper.toNewUser(...)`" để băm mật khẩu, gán vai trò USER.
10. Dịch vụ xử lý gọi các hàm "`UserRepository.insert(user)`", "`UserCredentialRepository.insert(credential)`" để tạo User và UserCredential.
11. Kho dữ liệu trả thông tin tài khoản đã tạo cho dịch vụ "`AuthService`".
12. Dịch vụ xử lý thực hiện lời gọi "`TokenService.issueTokens(user)`" để sinh cặp access token và refresh token.
13. Dịch vụ xử lý gọi các hàm "`RefreshTokenRepository.insert(token)`", "`AuditLogRepository.insert(log)`" để lưu băm refresh token và nhật ký đăng ký.
14. Kho dữ liệu trả kết quả lưu cho dịch vụ "`AuthService`".
15. Dịch vụ "`AuthService`" trả thông tin tài khoản và cặp token cho bộ điều khiển "`AuthController`".
16. Bộ điều khiển "`AuthController`" trả phản hồi đăng ký thành công về giao diện đăng ký tài khoản.
17. Giao diện đăng ký tài khoản chuyển người dùng đến màn hình chính để bắt đầu sử dụng hệ thống.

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
    alt Dữ liệu không hợp lệ hoặc trùng định danh
        S-->>C: Lỗi đăng ký
        C-->>UI: Mã lỗi và nội dung cần sửa
        UI-->>U: Hiển thị lỗi, giữ biểu mẫu
    else Thông tin đăng ký hợp lệ
        S->>S: PasswordEncoder.encode(password)#59; UserMapper.toNewUser(...)
        S->>D: UserRepository.insert(user)#59; UserCredentialRepository.insert(credential)
        D-->>S: Tài khoản đã tạo
        S->>S: TokenService.issueTokens(user)
        S->>D: RefreshTokenRepository.insert(token)#59; AuditLogRepository.insert(log)
        D-->>S: Kết quả lưu
        S-->>C: Thông tin tài khoản và cặp token
        C-->>UI: Đăng ký thành công
        UI-->>U: Mở màn hình chính
    end
```

**Hình 20a: Biểu đồ tuần tự module đăng ký tài khoản trên web**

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
alt Dữ liệu không hợp lệ hoặc trùng định danh
    S --> C : Lỗi đăng ký
    C --> UI : Mã lỗi và nội dung cần sửa
    UI --> U : Hiển thị lỗi, giữ biểu mẫu
else Thông tin đăng ký hợp lệ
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
end
@enduml
```

**Kết quả:** Tài khoản mới có vai trò USER; mật khẩu và refresh token không được lưu dưới dạng đọc được.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `RegisterScreen`, `BodyRegisterWidget`: Màn hình Đăng ký trên app. |
| M | **Control** | Xử lý và giao tiếp API phía app | `AuthRepositories`, `AuthService`. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | Tầng API của `authen-service` | `AuthController`: nhận yêu cầu đăng ký và trả phản hồi. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AuthService` (thực thi `AuthServiceImpl`), phối hợp `TokenService` và `AuditLogService`: tạo tài khoản, cấp token, ghi nhật ký. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository` → `users`; `UserCredentialRepository` → `user_credentials`; `RefreshTokenRepository` → `refresh_tokens`; `AuditLogRepository` → `audit_logs`. |
| L | **Lifeline thường** | Lưu trữ trên thiết bị | `TokenStorage`: lưu cặp mã truy cập và làm mới. |

**Mục tiêu và điều kiện trên app:** Khách tạo tài khoản từ màn hình Đăng nhập. App kết nối được dịch vụ tài khoản; biểu mẫu mobile không yêu cầu số điện thoại.

**Kịch bản trên app:**

1. Khách mở Đăng ký từ Đăng nhập trên giao diện đăng ký trên app.
2. Giao diện đăng ký trên app hiển thị biểu mẫu và ô đồng ý điều khoản cho khách.
3. Khách nhập thông tin và chọn Đăng ký trên giao diện đăng ký trên app.
4. Giao diện đăng ký tài khoản trên app gọi hàm "`AuthRepositories.register(...)`" để gửi dữ liệu và trạng thái đồng ý điều khoản.
5. Bộ xử lý đăng ký tài khoản trên app thực hiện lời gọi "`AuthRepositories._rejectInvalid(errors)`" để kiểm tra trường nhập và điều khoản.
6. Nếu dữ liệu chưa hợp lệ, bộ xử lý đăng ký trên app trả lỗi theo trường hoặc điều khoản cho giao diện đăng ký trên app.
7. Giao diện đăng ký trên app giữ biểu mẫu để chỉnh sửa.
8. Nếu dữ liệu hợp lệ, bộ xử lý đăng ký tài khoản trên app gọi hàm "`AuthController.register(request)`" để đăng ký tài khoản.
9. Bộ điều khiển gọi hàm "`AuthService.register(request)`" để kiểm tra và đăng ký tài khoản.
10. Dịch vụ xử lý gọi hàm "`UserRepository.existsByEmail(email)`" để tra cứu email và định danh liên quan.
11. Kho dữ liệu trả kết quả kiểm tra định danh cho dịch vụ xử lý.
12. Nếu thông tin đăng ký không hợp lệ hoặc trùng định danh, dịch vụ xử lý trả lỗi đăng ký cho bộ điều khiển "`AuthController`".
13. Nếu thông tin đăng ký hợp lệ, dịch vụ xử lý thực hiện các lời gọi "`PasswordEncoder.encode(password)`", "`UserMapper.toNewUser(...)`" để băm mật khẩu và gán vai trò USER.
14. Dịch vụ xử lý gọi các hàm "`UserRepository.insert(user)`", "`UserCredentialRepository.insert(credential)`" để tạo User và UserCredential.
15. Kho dữ liệu trả thông tin tài khoản đã tạo cho dịch vụ xử lý.
16. Dịch vụ xử lý thực hiện lời gọi "`TokenService.issueTokens(user)`" để sinh access token và refresh token.
17. Dịch vụ xử lý gọi các hàm "`RefreshTokenRepository.insert(token)`", "`AuditLogRepository.insert(log)`" để lưu băm refresh token và nhật ký đăng ký.
18. Dịch vụ xử lý trả tài khoản và cặp mã cho bộ điều khiển "`AuthController`".
19. Bộ điều khiển "`AuthController`" trả kết quả đăng ký cho bộ xử lý đăng ký trên app.
20. Nếu đăng ký thành công, bộ xử lý đăng ký tài khoản trên app gọi hàm "`TokenStorage.save(...)`" để lưu access token và refresh token.
21. Bộ lưu trữ phiên trên thiết bị xác nhận với bộ xử lý đăng ký trên app rằng dữ liệu đã được lưu.
22. Bộ xử lý đăng ký trên app thông báo đăng ký thành công cho giao diện đăng ký trên app.
23. Giao diện đăng ký tài khoản trên app thực hiện các lời gọi "`Navigator.of(context).pop(true)`", "`Navigator.of(context).pushAndRemoveUntil(...)`" để đóng Đăng ký, mở Dự báo và xóa màn hình xác thực.
24. Giao diện đăng ký trên app hiển thị màn hình Dự báo cho khách.
25. Nếu bị từ chối hoặc kết nối lỗi, bộ xử lý đăng ký trên app trả lỗi trường hoặc lỗi chung cho giao diện đăng ký trên app.
26. Giao diện đăng ký trên app giữ màn hình để sửa hoặc thử lại.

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
    alt Dữ liệu chưa hợp lệ
        M-->>UI: Lỗi theo trường hoặc điều khoản
        UI-->>U: Giữ biểu mẫu để chỉnh sửa
    else Dữ liệu hợp lệ
        M->>C: AuthController.register(request)
        C->>S: AuthService.register(request)
        S->>D: UserRepository.existsByEmail(email)
        D-->>S: Kết quả kiểm tra định danh
        alt Thông tin đăng ký không hợp lệ hoặc trùng định danh
            S-->>C: Lỗi đăng ký
        else Thông tin đăng ký hợp lệ
            S->>S: PasswordEncoder.encode(password)#59; UserMapper.toNewUser(...)
            S->>D: UserRepository.insert(user)#59; UserCredentialRepository.insert(credential)
            D-->>S: Tài khoản đã tạo
            S->>S: TokenService.issueTokens(user)
            S->>D: RefreshTokenRepository.insert(token)#59; AuditLogRepository.insert(log)
            S-->>C: Tài khoản và cặp mã
        end
        C-->>M: Kết quả đăng ký
        alt Đăng ký thành công
            M->>L: TokenStorage.save(...)
            L-->>M: Đã lưu
            M-->>UI: Đăng ký thành công
            UI->>UI: Navigator.of(context).pop(true)#59; Navigator.of(context).pushAndRemoveUntil(...)
            UI-->>U: Màn hình Dự báo
        else Bị từ chối hoặc kết nối lỗi
            M-->>UI: Lỗi trường hoặc lỗi chung
            UI-->>U: Giữ màn hình để sửa hoặc thử lại
        end
    end
```

**Hình 20b: Biểu đồ tuần tự đăng ký tài khoản trên ứng dụng di động**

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
alt Dữ liệu chưa hợp lệ
    M --> UI : Lỗi theo trường hoặc điều khoản
    UI --> U : Giữ biểu mẫu để chỉnh sửa
else Dữ liệu hợp lệ
    M -> C : AuthController.register(request)
    C -> S : AuthService.register(request)
    S -> D : UserRepository.existsByEmail(email)
    activate D
    D --> S : Kết quả kiểm tra định danh
    deactivate D
    alt Thông tin đăng ký không hợp lệ hoặc trùng định danh
        S --> C : Lỗi đăng ký
    else Thông tin đăng ký hợp lệ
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
    end
    C --> M : Kết quả đăng ký
    alt Đăng ký thành công
        M -> L : TokenStorage.save(...)
        activate L
        L --> M : Đã lưu
        deactivate L
        M --> UI : Đăng ký thành công
        activate UI
        UI -> UI : Navigator.of(context).pop(true);\nNavigator.of(context).pushAndRemoveUntil(...)
        deactivate UI
        UI --> U : Màn hình Dự báo
    else Bị từ chối hoặc kết nối lỗi
        M --> UI : Lỗi trường hoặc lỗi chung
        UI --> U : Giữ màn hình để sửa hoặc thử lại
    end
end
@enduml
```

**Kết quả trên app:** Tài khoản mới được tạo và app đã lưu phiên trước khi vào Dự báo; việc đồng ý điều khoản được kiểm tra trên giao diện app.

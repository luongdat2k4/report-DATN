### 4.1. Module đăng ký tài khoản

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.1 và biểu đồ hoạt động tại mục 3.1.

**Luồng trên web**

Kịch bản dưới đây mô tả trình tự tương tác được thể hiện trong biểu đồ tuần tự đăng ký tài khoản, tương ứng với chức năng tại mục 2.1.

**Phạm vi biểu đồ:** Khách đăng ký tài khoản bằng thư điện tử, số điện thoại và mật khẩu hợp lệ, sau đó nhận phiên đăng nhập và mở màn hình chính.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `AuthController` | **Control** | API backend — authen-service | Đối tượng AuthController; tiếp nhận `register(request)`. |
| `AuthService` | **Control** | Xử lý backend — authen-service | Đối tượng AuthService; tiếp nhận `register(request)`. |
| `UserRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng UserRepository; tiếp nhận `existsByEmail(email)`, `existsByPhone(phone)`, `insert(user)`. |
| `UserCredentialRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng UserCredentialRepository; tiếp nhận `insert(credential)`. |
| `TokenService` | **Control** | Xử lý backend — authen-service | Đối tượng TokenService; tiếp nhận `issueTokens(user)`. |
| `RefreshTokenRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng RefreshTokenRepository; tiếp nhận `insert(token)`. |
| `UserProfileService` | **Control** | Xử lý backend — authen-service | Đối tượng UserProfileService; tiếp nhận `buildResponse(user)`. |
| `AuditLogService` | **Control** | Xử lý backend — authen-service | Đối tượng AuditLogService; tiếp nhận `record(registerEvent)`. |
| `AuditLogRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng AuditLogRepository; tiếp nhận `insert(log)`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Mục tiêu và điều kiện:** Khách đăng ký tài khoản bằng thư điện tử, số điện thoại và mật khẩu hợp lệ, sau đó nhận phiên đăng nhập và mở màn hình chính. Khách đang ở biểu mẫu đăng ký; thông tin nhập hợp lệ, thư điện tử và số điện thoại chưa được sử dụng.

**Kịch bản trên web:**

1. Người dùng thao tác trên Giao diện đăng ký tài khoản trên web: Nhập thông tin hợp lệ và chọn Đăng ký.
2. Giao diện đăng ký tài khoản trên web gọi phương thức `register(request)` của AuthController.
3. AuthController gọi phương thức `register(request)` của AuthService.
4. AuthService gọi phương thức `existsByEmail(email)` của UserRepository.
5. UserRepository trả về cho AuthService: false — email chưa được sử dụng.
6. AuthService gọi phương thức `existsByPhone(phone)` của UserRepository.
7. UserRepository trả về cho AuthService: false — số điện thoại chưa được sử dụng.
8. AuthService gọi phương thức `insert(user)` của UserRepository.
9. UserRepository trả về cho AuthService: Tài khoản vừa tạo.
10. AuthService gọi phương thức `insert(credential)` của UserCredentialRepository.
11. UserCredentialRepository trả về cho AuthService: Thông tin xác thực đã lưu.
12. AuthService gọi phương thức `issueTokens(user)` của TokenService.
13. TokenService gọi phương thức `insert(token)` của RefreshTokenRepository.
14. RefreshTokenRepository trả về cho TokenService: Refresh token đã lưu.
15. TokenService gọi phương thức `buildResponse(user)` của UserProfileService.
16. UserProfileService trả về cho TokenService: Thông tin tài khoản.
17. TokenService trả về cho AuthService: AuthResponse gồm tài khoản và cặp token.
18. AuthService gọi phương thức `record(registerEvent)` của AuditLogService.
19. AuditLogService gọi phương thức `insert(log)` của AuditLogRepository.
20. AuditLogRepository trả về cho AuditLogService: Bản ghi nhật ký.
21. AuditLogService trả về cho AuthService: Hoàn tất ghi nhật ký.
22. AuthService trả về cho AuthController: Kết quả xác thực thành công.
23. AuthController trả về cho Giao diện đăng ký tài khoản trên web: Kết quả xác thực thành công.
24. Giao diện đăng ký tài khoản trên web hiển thị cho người dùng: Mở màn hình chính.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện đăng ký tài khoản trên web
    participant AuthController as «control» AuthController
    participant AuthService as «control» AuthService
    participant UserRepository as «repository» UserRepository
    participant UserCredentialRepository as «repository» UserCredentialRepository
    participant TokenService as «control» TokenService
    participant RefreshTokenRepository as «repository» RefreshTokenRepository
    participant UserProfileService as «control» UserProfileService
    participant AuditLogService as «control» AuditLogService
    participant AuditLogRepository as «repository» AuditLogRepository
    U->>UI: Nhập thông tin hợp lệ và chọn Đăng ký
    UI->>AuthController: register(request)
    AuthController->>AuthService: register(request)
    AuthService->>UserRepository: existsByEmail(email)
    UserRepository-->>AuthService: false — email chưa được sử dụng
    AuthService->>UserRepository: existsByPhone(phone)
    UserRepository-->>AuthService: false — số điện thoại chưa được sử dụng
    Note over AuthService: Kiểm tra dữ liệu, băm mật khẩu và dựng tài khoản có vai trò USER.
    AuthService->>UserRepository: insert(user)
    UserRepository-->>AuthService: Tài khoản vừa tạo
    AuthService->>UserCredentialRepository: insert(credential)
    UserCredentialRepository-->>AuthService: Thông tin xác thực đã lưu
    AuthService->>TokenService: issueTokens(user)
    Note over TokenService: Sinh access token và refresh token, băm refresh token trước khi lưu.
    TokenService->>RefreshTokenRepository: insert(token)
    RefreshTokenRepository-->>TokenService: Refresh token đã lưu
    TokenService->>UserProfileService: buildResponse(user)
    UserProfileService-->>TokenService: Thông tin tài khoản
    TokenService-->>AuthService: AuthResponse gồm tài khoản và cặp token
    AuthService->>AuditLogService: record(registerEvent)
    AuditLogService->>AuditLogRepository: insert(log)
    AuditLogRepository-->>AuditLogService: Bản ghi nhật ký
    AuditLogService-->>AuthService: Hoàn tất ghi nhật ký
    AuthService-->>AuthController: Kết quả xác thực thành công
    AuthController-->>UI: Kết quả xác thực thành công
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
actor "Người dùng" as U
participant "«boundary»\nGiao diện đăng ký tài khoản trên web" as UI
participant "«control»\nAuthController" as AuthController
participant "«control»\nAuthService" as AuthService
participant "«repository»\nUserRepository" as UserRepository
participant "«repository»\nUserCredentialRepository" as UserCredentialRepository
participant "«control»\nTokenService" as TokenService
participant "«repository»\nRefreshTokenRepository" as RefreshTokenRepository
participant "«control»\nUserProfileService" as UserProfileService
participant "«control»\nAuditLogService" as AuditLogService
participant "«repository»\nAuditLogRepository" as AuditLogRepository
U -> UI : Nhập thông tin hợp lệ và chọn Đăng ký
UI -> AuthController : register(request)
AuthController -> AuthService : register(request)
AuthService -> UserRepository : existsByEmail(email)
UserRepository --> AuthService : false — email chưa được sử dụng
AuthService -> UserRepository : existsByPhone(phone)
UserRepository --> AuthService : false — số điện thoại chưa được sử dụng
note over AuthService : Kiểm tra dữ liệu, băm mật khẩu và dựng tài khoản có vai trò USER.
AuthService -> UserRepository : insert(user)
UserRepository --> AuthService : Tài khoản vừa tạo
AuthService -> UserCredentialRepository : insert(credential)
UserCredentialRepository --> AuthService : Thông tin xác thực đã lưu
AuthService -> TokenService : issueTokens(user)
note over TokenService : Sinh access token và refresh token, băm refresh token trước khi lưu.
TokenService -> RefreshTokenRepository : insert(token)
RefreshTokenRepository --> TokenService : Refresh token đã lưu
TokenService -> UserProfileService : buildResponse(user)
UserProfileService --> TokenService : Thông tin tài khoản
TokenService --> AuthService : AuthResponse gồm tài khoản và cặp token
AuthService -> AuditLogService : record(registerEvent)
AuditLogService -> AuditLogRepository : insert(log)
AuditLogRepository --> AuditLogService : Bản ghi nhật ký
AuditLogService --> AuthService : Hoàn tất ghi nhật ký
AuthService --> AuthController : Kết quả xác thực thành công
AuthController --> UI : Kết quả xác thực thành công
UI --> U : Mở màn hình chính
@enduml
```

**Kết quả:** Tài khoản mới có vai trò USER; hệ thống lưu mật khẩu và refresh token dưới dạng băm, đồng thời cấp phiên đăng nhập cho người dùng.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `AuthRepositories` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng AuthRepositories; tiếp nhận `register(...)`. |
| `AuthServiceApp` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng AuthService (Flutter); tiếp nhận `register(request)`. |
| `TokenStorage` | **Lifeline** | Thiết bị / nền tảng | Đối tượng TokenStorage; tiếp nhận `save(...)`. |
| `AuthController` | **Control** | API backend — authen-service | Đối tượng AuthController; tiếp nhận `register(request)`. |
| `AuthService` | **Control** | Xử lý backend — authen-service | Đối tượng AuthService; tiếp nhận `register(request)`. |
| `UserRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng UserRepository; tiếp nhận `existsByEmail(email)`, `insert(user)`. |
| `UserCredentialRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng UserCredentialRepository; tiếp nhận `insert(credential)`. |
| `TokenService` | **Control** | Xử lý backend — authen-service | Đối tượng TokenService; tiếp nhận `issueTokens(user)`. |
| `RefreshTokenRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng RefreshTokenRepository; tiếp nhận `insert(token)`. |
| `UserProfileService` | **Control** | Xử lý backend — authen-service | Đối tượng UserProfileService; tiếp nhận `buildResponse(user)`. |
| `AuditLogService` | **Control** | Xử lý backend — authen-service | Đối tượng AuditLogService; tiếp nhận `record(registerEvent)`. |
| `AuditLogRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng AuditLogRepository; tiếp nhận `insert(log)`. |

**Mục tiêu và điều kiện trên app:** Khách đăng ký từ màn hình Đăng nhập, đồng ý điều khoản và hoàn tất việc lưu phiên trước khi mở Dự báo. Khách nhập đầy đủ thông tin hợp lệ, xác nhận mật khẩu trùng khớp và đồng ý điều khoản; thư điện tử chưa được sử dụng.

**Kịch bản trên app:**

1. Người dùng thao tác trên Đăng ký trên app: Mở Đăng ký từ Đăng nhập.
2. Đăng ký trên app hiển thị cho người dùng: Biểu mẫu và ô đồng ý điều khoản.
3. Người dùng thao tác trên Đăng ký trên app: Nhập thông tin hợp lệ và chọn Đăng ký.
4. Đăng ký trên app gọi phương thức `register(...)` của AuthRepositories.
5. AuthRepositories gọi phương thức `register(request)` của AuthService (Flutter).
6. AuthService (Flutter) gọi phương thức `register(request)` của AuthController.
7. AuthController gọi phương thức `register(request)` của AuthService.
8. AuthService gọi phương thức `existsByEmail(email)` của UserRepository.
9. UserRepository trả về cho AuthService: false — email chưa được sử dụng.
10. AuthService gọi phương thức `insert(user)` của UserRepository.
11. UserRepository trả về cho AuthService: Tài khoản vừa tạo.
12. AuthService gọi phương thức `insert(credential)` của UserCredentialRepository.
13. UserCredentialRepository trả về cho AuthService: Thông tin xác thực đã lưu.
14. AuthService gọi phương thức `issueTokens(user)` của TokenService.
15. TokenService gọi phương thức `insert(token)` của RefreshTokenRepository.
16. RefreshTokenRepository trả về cho TokenService: Refresh token đã lưu.
17. TokenService gọi phương thức `buildResponse(user)` của UserProfileService.
18. UserProfileService trả về cho TokenService: Thông tin tài khoản.
19. TokenService trả về cho AuthService: AuthResponse gồm tài khoản và cặp token.
20. AuthService gọi phương thức `record(registerEvent)` của AuditLogService.
21. AuditLogService gọi phương thức `insert(log)` của AuditLogRepository.
22. AuditLogRepository trả về cho AuditLogService: Bản ghi nhật ký.
23. AuditLogService trả về cho AuthService: Hoàn tất ghi nhật ký.
24. AuthService trả về cho AuthController: Kết quả xác thực thành công.
25. AuthController trả về cho AuthService (Flutter): Kết quả xác thực thành công.
26. AuthService (Flutter) trả về cho AuthRepositories: Kết quả xác thực thành công.
27. AuthRepositories gọi phương thức `save(...)` của TokenStorage.
28. TokenStorage trả về cho AuthRepositories: Đã lưu cặp token theo lựa chọn ghi nhớ.
29. AuthRepositories trả về cho Đăng ký trên app: Xác thực thành công.
30. Đăng ký trên app hiển thị cho người dùng: Màn hình Dự báo.

```mermaid
sequenceDiagram
    autonumber
    actor U as Khách trên app
    participant UI as «boundary» Đăng ký trên app
    participant AuthRepositories as «control» AuthRepositories
    participant AuthServiceApp as «control» AuthService (Flutter)
    participant TokenStorage as TokenStorage
    participant AuthController as «control» AuthController
    participant AuthService as «control» AuthService
    participant UserRepository as «repository» UserRepository
    participant UserCredentialRepository as «repository» UserCredentialRepository
    participant TokenService as «control» TokenService
    participant RefreshTokenRepository as «repository» RefreshTokenRepository
    participant UserProfileService as «control» UserProfileService
    participant AuditLogService as «control» AuditLogService
    participant AuditLogRepository as «repository» AuditLogRepository
    U->>UI: Mở Đăng ký từ Đăng nhập
    UI-->>U: Biểu mẫu và ô đồng ý điều khoản
    U->>UI: Nhập thông tin hợp lệ và chọn Đăng ký
    UI->>AuthRepositories: register(...)
    Note over AuthRepositories: Kiểm tra dữ liệu nhập hợp lệ trước khi gửi yêu cầu.
    AuthRepositories->>AuthServiceApp: register(request)
    AuthServiceApp->>AuthController: register(request)
    AuthController->>AuthService: register(request)
    AuthService->>UserRepository: existsByEmail(email)
    UserRepository-->>AuthService: false — email chưa được sử dụng
    Note over AuthService: Kiểm tra dữ liệu, băm mật khẩu và dựng tài khoản có vai trò USER.
    AuthService->>UserRepository: insert(user)
    UserRepository-->>AuthService: Tài khoản vừa tạo
    AuthService->>UserCredentialRepository: insert(credential)
    UserCredentialRepository-->>AuthService: Thông tin xác thực đã lưu
    AuthService->>TokenService: issueTokens(user)
    Note over TokenService: Sinh access token và refresh token, băm refresh token trước khi lưu.
    TokenService->>RefreshTokenRepository: insert(token)
    RefreshTokenRepository-->>TokenService: Refresh token đã lưu
    TokenService->>UserProfileService: buildResponse(user)
    UserProfileService-->>TokenService: Thông tin tài khoản
    TokenService-->>AuthService: AuthResponse gồm tài khoản và cặp token
    AuthService->>AuditLogService: record(registerEvent)
    AuditLogService->>AuditLogRepository: insert(log)
    AuditLogRepository-->>AuditLogService: Bản ghi nhật ký
    AuditLogService-->>AuthService: Hoàn tất ghi nhật ký
    AuthService-->>AuthController: Kết quả xác thực thành công
    AuthController-->>AuthServiceApp: Kết quả xác thực thành công
    AuthServiceApp-->>AuthRepositories: Kết quả xác thực thành công
    AuthRepositories->>TokenStorage: save(...)
    TokenStorage-->>AuthRepositories: Đã lưu cặp token theo lựa chọn ghi nhớ
    AuthRepositories-->>UI: Xác thực thành công
    Note over UI: Điều hướng đến Dự báo và xóa các màn hình xác thực.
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
actor "Khách trên app" as U
participant "«boundary»\nĐăng ký trên app" as UI
participant "«control»\nAuthRepositories" as AuthRepositories
participant "«control»\nAuthService (Flutter)" as AuthServiceApp
participant "TokenStorage" as TokenStorage
participant "«control»\nAuthController" as AuthController
participant "«control»\nAuthService" as AuthService
participant "«repository»\nUserRepository" as UserRepository
participant "«repository»\nUserCredentialRepository" as UserCredentialRepository
participant "«control»\nTokenService" as TokenService
participant "«repository»\nRefreshTokenRepository" as RefreshTokenRepository
participant "«control»\nUserProfileService" as UserProfileService
participant "«control»\nAuditLogService" as AuditLogService
participant "«repository»\nAuditLogRepository" as AuditLogRepository
U -> UI : Mở Đăng ký từ Đăng nhập
UI --> U : Biểu mẫu và ô đồng ý điều khoản
U -> UI : Nhập thông tin hợp lệ và chọn Đăng ký
UI -> AuthRepositories : register(...)
note over AuthRepositories : Kiểm tra dữ liệu nhập hợp lệ trước khi gửi yêu cầu.
AuthRepositories -> AuthServiceApp : register(request)
AuthServiceApp -> AuthController : register(request)
AuthController -> AuthService : register(request)
AuthService -> UserRepository : existsByEmail(email)
UserRepository --> AuthService : false — email chưa được sử dụng
note over AuthService : Kiểm tra dữ liệu, băm mật khẩu và dựng tài khoản có vai trò USER.
AuthService -> UserRepository : insert(user)
UserRepository --> AuthService : Tài khoản vừa tạo
AuthService -> UserCredentialRepository : insert(credential)
UserCredentialRepository --> AuthService : Thông tin xác thực đã lưu
AuthService -> TokenService : issueTokens(user)
note over TokenService : Sinh access token và refresh token, băm refresh token trước khi lưu.
TokenService -> RefreshTokenRepository : insert(token)
RefreshTokenRepository --> TokenService : Refresh token đã lưu
TokenService -> UserProfileService : buildResponse(user)
UserProfileService --> TokenService : Thông tin tài khoản
TokenService --> AuthService : AuthResponse gồm tài khoản và cặp token
AuthService -> AuditLogService : record(registerEvent)
AuditLogService -> AuditLogRepository : insert(log)
AuditLogRepository --> AuditLogService : Bản ghi nhật ký
AuditLogService --> AuthService : Hoàn tất ghi nhật ký
AuthService --> AuthController : Kết quả xác thực thành công
AuthController --> AuthServiceApp : Kết quả xác thực thành công
AuthServiceApp --> AuthRepositories : Kết quả xác thực thành công
AuthRepositories -> TokenStorage : save(...)
TokenStorage --> AuthRepositories : Đã lưu cặp token theo lựa chọn ghi nhớ
AuthRepositories --> UI : Xác thực thành công
note over UI : Điều hướng đến Dự báo và xóa các màn hình xác thực.
UI --> U : Màn hình Dự báo
@enduml
```

**Kết quả trên app:** App lưu cặp token của tài khoản mới và chuyển người dùng đến màn hình Dự báo.

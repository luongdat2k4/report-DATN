### 4.2. Module đăng nhập và cấp lại phiên đăng nhập

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.2 và biểu đồ hoạt động tại mục 3.2.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.2.

**Phạm vi biểu đồ:** Người dùng đăng nhập thành công bằng thư điện tử và mật khẩu rồi mở màn hình chính.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `AuthController` | **Control** | API backend — authen-service | Đối tượng AuthController; tiếp nhận `login(request)`. |
| `AuthService` | **Control** | Xử lý backend — authen-service | Đối tượng AuthService; tiếp nhận `login(request)`, `authenticate(user, password)`. |
| `UserRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng UserRepository; tiếp nhận `findByEmail(email)`, `updateLastLoginAt(...)`. |
| `UserCredentialRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng UserCredentialRepository; tiếp nhận `findById(userId)`. |
| `TokenService` | **Control** | Xử lý backend — authen-service | Đối tượng TokenService; tiếp nhận `issueTokens(user)`. |
| `RefreshTokenRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng RefreshTokenRepository; tiếp nhận `insert(token)`. |
| `UserProfileService` | **Control** | Xử lý backend — authen-service | Đối tượng UserProfileService; tiếp nhận `buildResponse(user)`. |
| `AuditLogService` | **Control** | Xử lý backend — authen-service | Đối tượng AuditLogService; tiếp nhận `record(loginEvent)`. |
| `AuditLogRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng AuditLogRepository; tiếp nhận `insert(log)`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Mục tiêu và điều kiện:** Người dùng đăng nhập thành công bằng thư điện tử và mật khẩu rồi mở màn hình chính. Tài khoản đang hoạt động, có thông tin xác thực bằng mật khẩu; thư điện tử và mật khẩu được nhập chính xác.

**Kịch bản trên web:**

1. Người dùng thao tác trên Giao diện đăng nhập / ứng dụng web trên web: Nhập thư điện tử, mật khẩu và chọn Đăng nhập.
2. Giao diện đăng nhập / ứng dụng web trên web gọi phương thức `login(request)` của AuthController.
3. AuthController gọi phương thức `login(request)` của AuthService.
4. AuthService gọi phương thức `findByEmail(email)` của UserRepository.
5. UserRepository trả về cho AuthService: Tài khoản đang hoạt động.
6. AuthService gọi phương thức nội bộ `authenticate(user, password)`.
7. AuthService gọi phương thức `findById(userId)` của UserCredentialRepository.
8. UserCredentialRepository trả về cho AuthService: Thông tin xác thực và passwordHash.
9. AuthService gọi phương thức `updateLastLoginAt(...)` của UserRepository.
10. UserRepository trả về cho AuthService: Đã cập nhật lần đăng nhập.
11. AuthService gọi phương thức `issueTokens(user)` của TokenService.
12. TokenService gọi phương thức `insert(token)` của RefreshTokenRepository.
13. RefreshTokenRepository trả về cho TokenService: Refresh token đã lưu.
14. TokenService gọi phương thức `buildResponse(user)` của UserProfileService.
15. UserProfileService trả về cho TokenService: Thông tin tài khoản.
16. TokenService trả về cho AuthService: AuthResponse gồm tài khoản và cặp token.
17. AuthService trả về cho AuthService: AuthResponse hợp lệ.
18. AuthService gọi phương thức `record(loginEvent)` của AuditLogService.
19. AuditLogService gọi phương thức `insert(log)` của AuditLogRepository.
20. AuditLogRepository trả về cho AuditLogService: Bản ghi nhật ký.
21. AuditLogService trả về cho AuthService: Hoàn tất ghi nhật ký.
22. AuthService trả về cho AuthController: Kết quả xác thực thành công.
23. AuthController trả về cho Giao diện đăng nhập / ứng dụng web trên web: Kết quả xác thực thành công.
24. Giao diện đăng nhập / ứng dụng web trên web hiển thị cho người dùng: Mở màn hình chính.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện đăng nhập / ứng dụng web trên web
    participant AuthController as «control» AuthController
    participant AuthService as «control» AuthService
    participant UserRepository as «repository» UserRepository
    participant UserCredentialRepository as «repository» UserCredentialRepository
    participant TokenService as «control» TokenService
    participant RefreshTokenRepository as «repository» RefreshTokenRepository
    participant UserProfileService as «control» UserProfileService
    participant AuditLogService as «control» AuditLogService
    participant AuditLogRepository as «repository» AuditLogRepository
    U->>UI: Nhập thư điện tử, mật khẩu và chọn Đăng nhập
    UI->>AuthController: login(request)
    AuthController->>AuthService: login(request)
    AuthService->>UserRepository: findByEmail(email)
    UserRepository-->>AuthService: Tài khoản đang hoạt động
    AuthService->>AuthService: authenticate(user, password)
    AuthService->>UserCredentialRepository: findById(userId)
    UserCredentialRepository-->>AuthService: Thông tin xác thực và passwordHash
    Note over AuthService: Đối chiếu mật khẩu và kiểm tra trạng thái tài khoản.
    AuthService->>UserRepository: updateLastLoginAt(...)
    UserRepository-->>AuthService: Đã cập nhật lần đăng nhập
    AuthService->>TokenService: issueTokens(user)
    Note over TokenService: Sinh access token và refresh token, băm refresh token trước khi lưu.
    TokenService->>RefreshTokenRepository: insert(token)
    RefreshTokenRepository-->>TokenService: Refresh token đã lưu
    TokenService->>UserProfileService: buildResponse(user)
    UserProfileService-->>TokenService: Thông tin tài khoản
    TokenService-->>AuthService: AuthResponse gồm tài khoản và cặp token
    AuthService-->>AuthService: AuthResponse hợp lệ
    AuthService->>AuditLogService: record(loginEvent)
    AuditLogService->>AuditLogRepository: insert(log)
    AuditLogRepository-->>AuditLogService: Bản ghi nhật ký
    AuditLogService-->>AuthService: Hoàn tất ghi nhật ký
    AuthService-->>AuthController: Kết quả xác thực thành công
    AuthController-->>UI: Kết quả xác thực thành công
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
actor "Người dùng" as U
participant "«boundary»\nGiao diện đăng nhập / ứng dụng web trên web" as UI
participant "«control»\nAuthController" as AuthController
participant "«control»\nAuthService" as AuthService
participant "«repository»\nUserRepository" as UserRepository
participant "«repository»\nUserCredentialRepository" as UserCredentialRepository
participant "«control»\nTokenService" as TokenService
participant "«repository»\nRefreshTokenRepository" as RefreshTokenRepository
participant "«control»\nUserProfileService" as UserProfileService
participant "«control»\nAuditLogService" as AuditLogService
participant "«repository»\nAuditLogRepository" as AuditLogRepository
U -> UI : Nhập thư điện tử, mật khẩu và chọn Đăng nhập
UI -> AuthController : login(request)
AuthController -> AuthService : login(request)
AuthService -> UserRepository : findByEmail(email)
UserRepository --> AuthService : Tài khoản đang hoạt động
AuthService -> AuthService : authenticate(user, password)
AuthService -> UserCredentialRepository : findById(userId)
UserCredentialRepository --> AuthService : Thông tin xác thực và passwordHash
note over AuthService : Đối chiếu mật khẩu và kiểm tra trạng thái tài khoản.
AuthService -> UserRepository : updateLastLoginAt(...)
UserRepository --> AuthService : Đã cập nhật lần đăng nhập
AuthService -> TokenService : issueTokens(user)
note over TokenService : Sinh access token và refresh token, băm refresh token trước khi lưu.
TokenService -> RefreshTokenRepository : insert(token)
RefreshTokenRepository --> TokenService : Refresh token đã lưu
TokenService -> UserProfileService : buildResponse(user)
UserProfileService --> TokenService : Thông tin tài khoản
TokenService --> AuthService : AuthResponse gồm tài khoản và cặp token
AuthService --> AuthService : AuthResponse hợp lệ
AuthService -> AuditLogService : record(loginEvent)
AuditLogService -> AuditLogRepository : insert(log)
AuditLogRepository --> AuditLogService : Bản ghi nhật ký
AuditLogService --> AuthService : Hoàn tất ghi nhật ký
AuthService --> AuthController : Kết quả xác thực thành công
AuthController --> UI : Kết quả xác thực thành công
UI --> U : Mở màn hình chính
@enduml
```

**Kết quả:** Người dùng nhận được cặp token và truy cập màn hình chính bằng phiên vừa được cấp.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `AuthRepositories` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng AuthRepositories; tiếp nhận `login(...)`. |
| `AuthServiceApp` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng AuthService (Flutter); tiếp nhận `login(email, password)`. |
| `TokenStorage` | **Lifeline** | Thiết bị / nền tảng | Đối tượng TokenStorage; tiếp nhận `save(...)`. |
| `AuthController` | **Control** | API backend — authen-service | Đối tượng AuthController; tiếp nhận `login(request)`. |
| `AuthService` | **Control** | Xử lý backend — authen-service | Đối tượng AuthService; tiếp nhận `login(request)`, `authenticate(user, password)`. |
| `UserRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng UserRepository; tiếp nhận `findByEmail(email)`, `updateLastLoginAt(...)`. |
| `UserCredentialRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng UserCredentialRepository; tiếp nhận `findById(userId)`. |
| `TokenService` | **Control** | Xử lý backend — authen-service | Đối tượng TokenService; tiếp nhận `issueTokens(user)`. |
| `RefreshTokenRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng RefreshTokenRepository; tiếp nhận `insert(token)`. |
| `UserProfileService` | **Control** | Xử lý backend — authen-service | Đối tượng UserProfileService; tiếp nhận `buildResponse(user)`. |
| `AuditLogService` | **Control** | Xử lý backend — authen-service | Đối tượng AuditLogService; tiếp nhận `record(loginEvent)`. |
| `AuditLogRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng AuditLogRepository; tiếp nhận `insert(log)`. |

**Mục tiêu và điều kiện trên app:** Người dùng đăng nhập bằng thư điện tử và mật khẩu trên app, chọn ghi nhớ phiên và chuyển đến Dự báo. Người dùng đang ở màn hình Đăng nhập; tài khoản hoạt động, thông tin nhập chính xác và lựa chọn ghi nhớ đã được xác định.

**Kịch bản trên app:**

1. Người dùng thao tác trên Đăng nhập trên app: Nhập thư điện tử, mật khẩu và chọn Đăng nhập.
2. Đăng nhập trên app gọi phương thức `login(...)` của AuthRepositories.
3. AuthRepositories gọi phương thức `login(email, password)` của AuthService (Flutter).
4. AuthService (Flutter) gọi phương thức `login(request)` của AuthController.
5. AuthController gọi phương thức `login(request)` của AuthService.
6. AuthService gọi phương thức `findByEmail(email)` của UserRepository.
7. UserRepository trả về cho AuthService: Tài khoản đang hoạt động.
8. AuthService gọi phương thức nội bộ `authenticate(user, password)`.
9. AuthService gọi phương thức `findById(userId)` của UserCredentialRepository.
10. UserCredentialRepository trả về cho AuthService: Thông tin xác thực và passwordHash.
11. AuthService gọi phương thức `updateLastLoginAt(...)` của UserRepository.
12. UserRepository trả về cho AuthService: Đã cập nhật lần đăng nhập.
13. AuthService gọi phương thức `issueTokens(user)` của TokenService.
14. TokenService gọi phương thức `insert(token)` của RefreshTokenRepository.
15. RefreshTokenRepository trả về cho TokenService: Refresh token đã lưu.
16. TokenService gọi phương thức `buildResponse(user)` của UserProfileService.
17. UserProfileService trả về cho TokenService: Thông tin tài khoản.
18. TokenService trả về cho AuthService: AuthResponse gồm tài khoản và cặp token.
19. AuthService trả về cho AuthService: AuthResponse hợp lệ.
20. AuthService gọi phương thức `record(loginEvent)` của AuditLogService.
21. AuditLogService gọi phương thức `insert(log)` của AuditLogRepository.
22. AuditLogRepository trả về cho AuditLogService: Bản ghi nhật ký.
23. AuditLogService trả về cho AuthService: Hoàn tất ghi nhật ký.
24. AuthService trả về cho AuthController: Kết quả xác thực thành công.
25. AuthController trả về cho AuthService (Flutter): Kết quả xác thực thành công.
26. AuthService (Flutter) trả về cho AuthRepositories: Kết quả xác thực thành công.
27. AuthRepositories gọi phương thức `save(...)` của TokenStorage.
28. TokenStorage trả về cho AuthRepositories: Đã lưu cặp token theo lựa chọn ghi nhớ.
29. AuthRepositories trả về cho Đăng nhập trên app: Xác thực thành công.
30. Đăng nhập trên app hiển thị cho người dùng: Màn hình Dự báo.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Đăng nhập trên app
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
    U->>UI: Nhập thư điện tử, mật khẩu và chọn Đăng nhập
    UI->>AuthRepositories: login(...)
    Note over AuthRepositories: Kiểm tra dữ liệu nhập hợp lệ trước khi gửi yêu cầu.
    AuthRepositories->>AuthServiceApp: login(email, password)
    AuthServiceApp->>AuthController: login(request)
    AuthController->>AuthService: login(request)
    AuthService->>UserRepository: findByEmail(email)
    UserRepository-->>AuthService: Tài khoản đang hoạt động
    AuthService->>AuthService: authenticate(user, password)
    AuthService->>UserCredentialRepository: findById(userId)
    UserCredentialRepository-->>AuthService: Thông tin xác thực và passwordHash
    Note over AuthService: Đối chiếu mật khẩu và kiểm tra trạng thái tài khoản.
    AuthService->>UserRepository: updateLastLoginAt(...)
    UserRepository-->>AuthService: Đã cập nhật lần đăng nhập
    AuthService->>TokenService: issueTokens(user)
    Note over TokenService: Sinh access token và refresh token, băm refresh token trước khi lưu.
    TokenService->>RefreshTokenRepository: insert(token)
    RefreshTokenRepository-->>TokenService: Refresh token đã lưu
    TokenService->>UserProfileService: buildResponse(user)
    UserProfileService-->>TokenService: Thông tin tài khoản
    TokenService-->>AuthService: AuthResponse gồm tài khoản và cặp token
    AuthService-->>AuthService: AuthResponse hợp lệ
    AuthService->>AuditLogService: record(loginEvent)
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
actor "Người dùng trên app" as U
participant "«boundary»\nĐăng nhập trên app" as UI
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
U -> UI : Nhập thư điện tử, mật khẩu và chọn Đăng nhập
UI -> AuthRepositories : login(...)
note over AuthRepositories : Kiểm tra dữ liệu nhập hợp lệ trước khi gửi yêu cầu.
AuthRepositories -> AuthServiceApp : login(email, password)
AuthServiceApp -> AuthController : login(request)
AuthController -> AuthService : login(request)
AuthService -> UserRepository : findByEmail(email)
UserRepository --> AuthService : Tài khoản đang hoạt động
AuthService -> AuthService : authenticate(user, password)
AuthService -> UserCredentialRepository : findById(userId)
UserCredentialRepository --> AuthService : Thông tin xác thực và passwordHash
note over AuthService : Đối chiếu mật khẩu và kiểm tra trạng thái tài khoản.
AuthService -> UserRepository : updateLastLoginAt(...)
UserRepository --> AuthService : Đã cập nhật lần đăng nhập
AuthService -> TokenService : issueTokens(user)
note over TokenService : Sinh access token và refresh token, băm refresh token trước khi lưu.
TokenService -> RefreshTokenRepository : insert(token)
RefreshTokenRepository --> TokenService : Refresh token đã lưu
TokenService -> UserProfileService : buildResponse(user)
UserProfileService --> TokenService : Thông tin tài khoản
TokenService --> AuthService : AuthResponse gồm tài khoản và cặp token
AuthService --> AuthService : AuthResponse hợp lệ
AuthService -> AuditLogService : record(loginEvent)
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

**Kết quả trên app:** App lưu token theo lựa chọn ghi nhớ và mở Dự báo sau khi đăng nhập thành công.

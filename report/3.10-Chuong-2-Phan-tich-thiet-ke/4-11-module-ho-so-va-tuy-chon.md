### 4.11. Module quản lý hồ sơ và tùy chọn cá nhân

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.11 và biểu đồ hoạt động tại mục 3.11.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.11.

**Phạm vi biểu đồ:** Người dùng mở hồ sơ, chỉnh sửa họ tên hoặc thông tin liên hệ được phép và lưu thay đổi trên web.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `AuthController` | **Control** | API backend — authen-service | Đối tượng AuthController; tiếp nhận `me(principal)`, `updateProfile(principal, request)`. |
| `AuthService` | **Control** | Xử lý backend — authen-service | Đối tượng AuthService; tiếp nhận `getProfile(userId)`, `updateProfile(userId, request)`. |
| `UserRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng UserRepository; tiếp nhận `findById(userId)`, `findByPhone(phone)`, `updateProfile(...)`. |
| `UserProfileService` | **Control** | Xử lý backend — authen-service | Đối tượng UserProfileService; tiếp nhận `buildResponse(user)`, `buildResponse(updated)`. |
| `AuditLogService` | **Control** | Xử lý backend — authen-service | Đối tượng AuditLogService; tiếp nhận `record(profileChangedEvent)`. |
| `AuditLogRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng AuditLogRepository; tiếp nhận `insert(log)`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Mục tiêu và điều kiện:** Người dùng mở hồ sơ, chỉnh sửa họ tên hoặc thông tin liên hệ được phép và lưu thay đổi trên web. Người dùng có phiên hợp lệ; các trường cập nhật hợp lệ và số điện thoại mới, nếu có, đáp ứng điều kiện sử dụng của hệ thống.

**Kịch bản trên web:**

1. Người dùng thao tác trên Giao diện tài khoản cá nhân trên web: Mở hồ sơ cá nhân.
2. Giao diện tài khoản cá nhân trên web gọi phương thức `me(principal)` của AuthController.
3. AuthController gọi phương thức `getProfile(userId)` của AuthService.
4. AuthService gọi phương thức `findById(userId)` của UserRepository.
5. UserRepository trả về cho AuthService: Tài khoản hiện tại.
6. AuthService gọi phương thức `buildResponse(user)` của UserProfileService.
7. UserProfileService trả về cho AuthService: DTO hồ sơ.
8. AuthService trả về cho AuthController: Hồ sơ cá nhân.
9. AuthController trả về cho Giao diện tài khoản cá nhân trên web: Hồ sơ cá nhân.
10. Giao diện tài khoản cá nhân trên web hiển thị cho người dùng: Hồ sơ hiện tại.
11. Người dùng thao tác trên Giao diện tài khoản cá nhân trên web: Chỉnh trường được phép và chọn Lưu.
12. Giao diện tài khoản cá nhân trên web gọi phương thức `updateProfile(principal, request)` của AuthController.
13. AuthController gọi phương thức `updateProfile(userId, request)` của AuthService.
14. AuthService gọi phương thức `findById(userId)` của UserRepository.
15. UserRepository trả về cho AuthService: Tài khoản đang hoạt động.
16. AuthService gọi phương thức `findByPhone(phone)` của UserRepository.
17. UserRepository trả về cho AuthService: Không có tài khoản khác sử dụng.
18. AuthService gọi phương thức `updateProfile(...)` của UserRepository.
19. UserRepository trả về cho AuthService: Tài khoản đã cập nhật.
20. AuthService gọi phương thức `record(profileChangedEvent)` của AuditLogService.
21. AuditLogService gọi phương thức `insert(log)` của AuditLogRepository.
22. AuditLogRepository trả về cho AuditLogService: Bản ghi nhật ký.
23. AuditLogService trả về cho AuthService: Hoàn tất ghi nhật ký.
24. AuthService gọi phương thức `buildResponse(updated)` của UserProfileService.
25. UserProfileService trả về cho AuthService: DTO hồ sơ mới.
26. AuthService trả về cho AuthController: Hồ sơ sau cập nhật.
27. AuthController trả về cho Giao diện tài khoản cá nhân trên web: Hồ sơ sau cập nhật.
28. Giao diện tài khoản cá nhân trên web hiển thị cho người dùng: Hiển thị hồ sơ đã cập nhật.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện tài khoản cá nhân trên web
    participant AuthController as «control» AuthController
    participant AuthService as «control» AuthService
    participant UserRepository as «repository» UserRepository
    participant UserProfileService as «control» UserProfileService
    participant AuditLogService as «control» AuditLogService
    participant AuditLogRepository as «repository» AuditLogRepository
    U->>UI: Mở hồ sơ cá nhân
    UI->>AuthController: me(principal)
    AuthController->>AuthService: getProfile(userId)
    AuthService->>UserRepository: findById(userId)
    UserRepository-->>AuthService: Tài khoản hiện tại
    AuthService->>UserProfileService: buildResponse(user)
    UserProfileService-->>AuthService: DTO hồ sơ
    AuthService-->>AuthController: Hồ sơ cá nhân
    AuthController-->>UI: Hồ sơ cá nhân
    UI-->>U: Hồ sơ hiện tại
    U->>UI: Chỉnh trường được phép và chọn Lưu
    UI->>AuthController: updateProfile(principal, request)
    AuthController->>AuthService: updateProfile(userId, request)
    AuthService->>UserRepository: findById(userId)
    UserRepository-->>AuthService: Tài khoản đang hoạt động
    opt Số điện thoại mới khác số hiện tại
    AuthService->>UserRepository: findByPhone(phone)
    UserRepository-->>AuthService: Không có tài khoản khác sử dụng
    end
    AuthService->>UserRepository: updateProfile(...)
    UserRepository-->>AuthService: Tài khoản đã cập nhật
    AuthService->>AuditLogService: record(profileChangedEvent)
    AuditLogService->>AuditLogRepository: insert(log)
    AuditLogRepository-->>AuditLogService: Bản ghi nhật ký
    AuditLogService-->>AuthService: Hoàn tất ghi nhật ký
    AuthService->>UserProfileService: buildResponse(updated)
    UserProfileService-->>AuthService: DTO hồ sơ mới
    AuthService-->>AuthController: Hồ sơ sau cập nhật
    AuthController-->>UI: Hồ sơ sau cập nhật
    UI-->>U: Hiển thị hồ sơ đã cập nhật
```

**Hình 30a: Biểu đồ tuần tự cập nhật hồ sơ cá nhân trên web**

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
participant "«boundary»\nGiao diện tài khoản cá nhân trên web" as UI
participant "«control»\nAuthController" as AuthController
participant "«control»\nAuthService" as AuthService
participant "«repository»\nUserRepository" as UserRepository
participant "«control»\nUserProfileService" as UserProfileService
participant "«control»\nAuditLogService" as AuditLogService
participant "«repository»\nAuditLogRepository" as AuditLogRepository
U -> UI : Mở hồ sơ cá nhân
UI -> AuthController : me(principal)
AuthController -> AuthService : getProfile(userId)
AuthService -> UserRepository : findById(userId)
UserRepository --> AuthService : Tài khoản hiện tại
AuthService -> UserProfileService : buildResponse(user)
UserProfileService --> AuthService : DTO hồ sơ
AuthService --> AuthController : Hồ sơ cá nhân
AuthController --> UI : Hồ sơ cá nhân
UI --> U : Hồ sơ hiện tại
U -> UI : Chỉnh trường được phép và chọn Lưu
UI -> AuthController : updateProfile(principal, request)
AuthController -> AuthService : updateProfile(userId, request)
AuthService -> UserRepository : findById(userId)
UserRepository --> AuthService : Tài khoản đang hoạt động
opt Số điện thoại mới khác số hiện tại
AuthService -> UserRepository : findByPhone(phone)
UserRepository --> AuthService : Không có tài khoản khác sử dụng
end
AuthService -> UserRepository : updateProfile(...)
UserRepository --> AuthService : Tài khoản đã cập nhật
AuthService -> AuditLogService : record(profileChangedEvent)
AuditLogService -> AuditLogRepository : insert(log)
AuditLogRepository --> AuditLogService : Bản ghi nhật ký
AuditLogService --> AuthService : Hoàn tất ghi nhật ký
AuthService -> UserProfileService : buildResponse(updated)
UserProfileService --> AuthService : DTO hồ sơ mới
AuthService --> AuthController : Hồ sơ sau cập nhật
AuthController --> UI : Hồ sơ sau cập nhật
UI --> U : Hiển thị hồ sơ đã cập nhật
@enduml
```

**Kết quả:** Hồ sơ của tài khoản hiện tại được cập nhật và thay đổi được ghi nhật ký.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `AccountRepositories` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng AccountRepositories; tiếp nhận `loadAccount()`. |
| `AccountService` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng AccountService; tiếp nhận `getMe()`, `updateProfile(request)`. |
| `AccountProfileRepositories` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng AccountProfileRepositories; tiếp nhận `save(...)`. |
| `AuthController` | **Control** | API backend — authen-service | Đối tượng AuthController; tiếp nhận `me(principal)`, `updateProfile(principal, request)`. |
| `AuthService` | **Control** | Xử lý backend — authen-service | Đối tượng AuthService; tiếp nhận `getProfile(userId)`, `updateProfile(userId, request)`. |
| `UserRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng UserRepository; tiếp nhận `findById(userId)`, `findByPhone(phone)`, `updateProfile(...)`. |
| `UserProfileService` | **Control** | Xử lý backend — authen-service | Đối tượng UserProfileService; tiếp nhận `buildResponse(user)`, `buildResponse(updated)`. |
| `AuditLogService` | **Control** | Xử lý backend — authen-service | Đối tượng AuditLogService; tiếp nhận `record(profileChangedEvent)`. |
| `AuditLogRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — authen-service | Đối tượng AuditLogRepository; tiếp nhận `insert(log)`. |

**Mục tiêu và điều kiện trên app:** Người dùng mở Tài khoản trên app, chỉnh sửa hồ sơ và lưu thành công để quay lại màn hình Tài khoản. Người dùng đã đăng nhập; họ tên, số điện thoại và đơn vị nhập vào đáp ứng quy tắc kiểm tra của app và backend.

**Kịch bản trên app:**

1. Người dùng thao tác trên Hồ sơ cá nhân trên app: Mở hồ sơ cá nhân.
2. Hồ sơ cá nhân trên app gọi phương thức `loadAccount()` của AccountRepositories.
3. AccountRepositories gọi phương thức `getMe()` của AccountService.
4. AccountService gọi phương thức `me(principal)` của AuthController.
5. AuthController gọi phương thức `getProfile(userId)` của AuthService.
6. AuthService gọi phương thức `findById(userId)` của UserRepository.
7. UserRepository trả về cho AuthService: Tài khoản hiện tại.
8. AuthService gọi phương thức `buildResponse(user)` của UserProfileService.
9. UserProfileService trả về cho AuthService: DTO hồ sơ.
10. AuthService trả về cho AuthController: Hồ sơ cá nhân.
11. AuthController trả về cho AccountService: Hồ sơ cá nhân.
12. AccountService trả về cho AccountRepositories: Hồ sơ cá nhân.
13. AccountRepositories trả về cho Hồ sơ cá nhân trên app: Hồ sơ hiện tại.
14. Hồ sơ cá nhân trên app hiển thị cho người dùng: Hồ sơ hiện tại.
15. Người dùng thao tác trên Hồ sơ cá nhân trên app: Chỉnh trường được phép và chọn Lưu.
16. Hồ sơ cá nhân trên app gọi phương thức `save(...)` của AccountProfileRepositories.
17. AccountProfileRepositories gọi phương thức `updateProfile(request)` của AccountService.
18. AccountService gọi phương thức `updateProfile(principal, request)` của AuthController.
19. AuthController gọi phương thức `updateProfile(userId, request)` của AuthService.
20. AuthService gọi phương thức `findById(userId)` của UserRepository.
21. UserRepository trả về cho AuthService: Tài khoản đang hoạt động.
22. AuthService gọi phương thức `findByPhone(phone)` của UserRepository.
23. UserRepository trả về cho AuthService: Không có tài khoản khác sử dụng.
24. AuthService gọi phương thức `updateProfile(...)` của UserRepository.
25. UserRepository trả về cho AuthService: Tài khoản đã cập nhật.
26. AuthService gọi phương thức `record(profileChangedEvent)` của AuditLogService.
27. AuditLogService gọi phương thức `insert(log)` của AuditLogRepository.
28. AuditLogRepository trả về cho AuditLogService: Bản ghi nhật ký.
29. AuditLogService trả về cho AuthService: Hoàn tất ghi nhật ký.
30. AuthService gọi phương thức `buildResponse(updated)` của UserProfileService.
31. UserProfileService trả về cho AuthService: DTO hồ sơ mới.
32. AuthService trả về cho AuthController: Hồ sơ sau cập nhật.
33. AuthController trả về cho AccountService: Hồ sơ sau cập nhật.
34. AccountService trả về cho AccountProfileRepositories: Hồ sơ sau cập nhật.
35. AccountProfileRepositories trả về cho Hồ sơ cá nhân trên app: Hồ sơ đã cập nhật.
36. Hồ sơ cá nhân trên app hiển thị cho người dùng: Hiển thị hồ sơ đã cập nhật.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Hồ sơ cá nhân trên app
    participant AccountRepositories as «control» AccountRepositories
    participant AccountService as «control» AccountService
    participant AccountProfileRepositories as «control» AccountProfileRepositories
    participant AuthController as «control» AuthController
    participant AuthService as «control» AuthService
    participant UserRepository as «repository» UserRepository
    participant UserProfileService as «control» UserProfileService
    participant AuditLogService as «control» AuditLogService
    participant AuditLogRepository as «repository» AuditLogRepository
    U->>UI: Mở hồ sơ cá nhân
    UI->>AccountRepositories: loadAccount()
    AccountRepositories->>AccountService: getMe()
    AccountService->>AuthController: me(principal)
    AuthController->>AuthService: getProfile(userId)
    AuthService->>UserRepository: findById(userId)
    UserRepository-->>AuthService: Tài khoản hiện tại
    AuthService->>UserProfileService: buildResponse(user)
    UserProfileService-->>AuthService: DTO hồ sơ
    AuthService-->>AuthController: Hồ sơ cá nhân
    AuthController-->>AccountService: Hồ sơ cá nhân
    AccountService-->>AccountRepositories: Hồ sơ cá nhân
    AccountRepositories-->>UI: Hồ sơ hiện tại
    UI-->>U: Hồ sơ hiện tại
    U->>UI: Chỉnh trường được phép và chọn Lưu
    UI->>AccountProfileRepositories: save(...)
    AccountProfileRepositories->>AccountService: updateProfile(request)
    AccountService->>AuthController: updateProfile(principal, request)
    AuthController->>AuthService: updateProfile(userId, request)
    AuthService->>UserRepository: findById(userId)
    UserRepository-->>AuthService: Tài khoản đang hoạt động
    opt Số điện thoại mới khác số hiện tại
    AuthService->>UserRepository: findByPhone(phone)
    UserRepository-->>AuthService: Không có tài khoản khác sử dụng
    end
    AuthService->>UserRepository: updateProfile(...)
    UserRepository-->>AuthService: Tài khoản đã cập nhật
    AuthService->>AuditLogService: record(profileChangedEvent)
    AuditLogService->>AuditLogRepository: insert(log)
    AuditLogRepository-->>AuditLogService: Bản ghi nhật ký
    AuditLogService-->>AuthService: Hoàn tất ghi nhật ký
    AuthService->>UserProfileService: buildResponse(updated)
    UserProfileService-->>AuthService: DTO hồ sơ mới
    AuthService-->>AuthController: Hồ sơ sau cập nhật
    AuthController-->>AccountService: Hồ sơ sau cập nhật
    AccountService-->>AccountProfileRepositories: Hồ sơ sau cập nhật
    AccountProfileRepositories-->>UI: Hồ sơ đã cập nhật
    UI-->>U: Hiển thị hồ sơ đã cập nhật
```

**Hình 30b: Biểu đồ tuần tự cập nhật hồ sơ cá nhân trên ứng dụng di động**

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
participant "«boundary»\nHồ sơ cá nhân trên app" as UI
participant "«control»\nAccountRepositories" as AccountRepositories
participant "«control»\nAccountService" as AccountService
participant "«control»\nAccountProfileRepositories" as AccountProfileRepositories
participant "«control»\nAuthController" as AuthController
participant "«control»\nAuthService" as AuthService
participant "«repository»\nUserRepository" as UserRepository
participant "«control»\nUserProfileService" as UserProfileService
participant "«control»\nAuditLogService" as AuditLogService
participant "«repository»\nAuditLogRepository" as AuditLogRepository
U -> UI : Mở hồ sơ cá nhân
UI -> AccountRepositories : loadAccount()
AccountRepositories -> AccountService : getMe()
AccountService -> AuthController : me(principal)
AuthController -> AuthService : getProfile(userId)
AuthService -> UserRepository : findById(userId)
UserRepository --> AuthService : Tài khoản hiện tại
AuthService -> UserProfileService : buildResponse(user)
UserProfileService --> AuthService : DTO hồ sơ
AuthService --> AuthController : Hồ sơ cá nhân
AuthController --> AccountService : Hồ sơ cá nhân
AccountService --> AccountRepositories : Hồ sơ cá nhân
AccountRepositories --> UI : Hồ sơ hiện tại
UI --> U : Hồ sơ hiện tại
U -> UI : Chỉnh trường được phép và chọn Lưu
UI -> AccountProfileRepositories : save(...)
AccountProfileRepositories -> AccountService : updateProfile(request)
AccountService -> AuthController : updateProfile(principal, request)
AuthController -> AuthService : updateProfile(userId, request)
AuthService -> UserRepository : findById(userId)
UserRepository --> AuthService : Tài khoản đang hoạt động
opt Số điện thoại mới khác số hiện tại
AuthService -> UserRepository : findByPhone(phone)
UserRepository --> AuthService : Không có tài khoản khác sử dụng
end
AuthService -> UserRepository : updateProfile(...)
UserRepository --> AuthService : Tài khoản đã cập nhật
AuthService -> AuditLogService : record(profileChangedEvent)
AuditLogService -> AuditLogRepository : insert(log)
AuditLogRepository --> AuditLogService : Bản ghi nhật ký
AuditLogService --> AuthService : Hoàn tất ghi nhật ký
AuthService -> UserProfileService : buildResponse(updated)
UserProfileService --> AuthService : DTO hồ sơ mới
AuthService --> AuthController : Hồ sơ sau cập nhật
AuthController --> AccountService : Hồ sơ sau cập nhật
AccountService --> AccountProfileRepositories : Hồ sơ sau cập nhật
AccountProfileRepositories --> UI : Hồ sơ đã cập nhật
UI --> U : Hiển thị hồ sơ đã cập nhật
@enduml
```

**Kết quả trên app:** App nhận hồ sơ mới từ backend và cập nhật thông tin trên màn hình Tài khoản.

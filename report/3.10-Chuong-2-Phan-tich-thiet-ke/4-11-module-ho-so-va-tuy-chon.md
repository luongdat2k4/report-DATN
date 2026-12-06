### 4.11. Module quản lý hồ sơ và tùy chọn cá nhân

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.11 và biểu đồ hoạt động tại mục 3.11.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.11.

**Phạm vi biểu đồ:** Người dùng mở hồ sơ, chỉnh sửa họ tên hoặc thông tin liên hệ được phép và lưu thay đổi trên web.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện tài khoản cá nhân trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API thuộc hai dịch vụ backend | `AuthController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` và `service1` | `AuthService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository`, `AuditLogRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng mở hồ sơ, chỉnh sửa họ tên hoặc thông tin liên hệ được phép và lưu thay đổi trên web. Người dùng có phiên hợp lệ; các trường cập nhật hợp lệ và số điện thoại mới, nếu có, đáp ứng điều kiện sử dụng của hệ thống.

**Kịch bản trên web:**

1. Người dùng mở hồ sơ cá nhân trên giao diện.
2. Giao diện gọi hàm "`AuthController.me(principal)`" để lấy hồ sơ của tài khoản hiện tại.
3. Bộ điều khiển gọi hàm "`AuthService.getProfile(userId)`" để đọc hồ sơ theo định danh người dùng.
4. Dịch vụ xử lý gọi hàm "`UserRepository.findById(userId)`" để tra cứu hồ sơ tài khoản.
5. Kho dữ liệu trả hồ sơ đã lưu cho dịch vụ xử lý.
6. Dịch vụ xử lý trả dữ liệu hiển thị cho bộ điều khiển.
7. Bộ điều khiển trả thông tin tài khoản cho giao diện.
8. Người dùng chỉnh sửa và chọn Lưu trên giao diện.
9. Giao diện gọi hàm "`AuthController.updateProfile(principal, request)`" để gửi các trường hồ sơ được chỉnh sửa.
10. Bộ điều khiển gọi hàm "`AuthService.updateProfile(userId, request)`" để kiểm tra và cập nhật hồ sơ.
11. Dịch vụ xử lý gọi hàm "`UserRepository.updateProfile(...)`" để lưu các trường hồ sơ được phép thay đổi.
12. Kho dữ liệu trả giá trị sau cập nhật cho dịch vụ xử lý.
13. Dịch vụ xử lý gọi hàm "`AuditLogRepository.insert(log)`" để ghi nhật ký thay đổi hồ sơ.
14. Dịch vụ xử lý trả dữ liệu đã lưu cho bộ điều khiển.
15. Bộ điều khiển trả kết quả cập nhật cho giao diện.
16. Giao diện hiển thị hồ sơ đã cập nhật cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện tài khoản cá nhân trên web
    participant C as «control» AuthController
    participant S as «control» AuthService
    participant D as Repository / weather_auth_db (Lifeline gộp)
    U->>UI: Mở hồ sơ cá nhân
    UI->>C: AuthController.me(principal)
    C->>S: AuthService.getProfile(userId)
    S->>D: UserRepository.findById(userId)
    D-->>S: Hồ sơ đã lưu
    S-->>C: Dữ liệu hiển thị
    C-->>UI: Thông tin tài khoản
    U->>UI: Chỉnh sửa và chọn Lưu
    UI->>C: AuthController.updateProfile(principal, request)
    C->>S: AuthService.updateProfile(userId, request)
    S->>D: UserRepository.updateProfile(...)
    D-->>S: Giá trị sau cập nhật
    S->>D: AuditLogRepository.insert(log)
    S-->>C: Dữ liệu đã lưu
    C-->>UI: Kết quả cập nhật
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng" as U
participant "«boundary»\nGiao diện tài khoản cá nhân\ntrên web" as UI
participant "«control»\nAuthController" as C
participant "«control»\nAuthService" as S
participant "Repository /\nweather_auth_db (Lifeline\ngộp)" as D
U -> UI : Mở hồ sơ cá nhân
UI -> C : AuthController.me(principal)
C -> S : AuthService.getProfile(userId)
S -> D : UserRepository.findById(userId)
activate D
D --> S : Hồ sơ đã lưu
deactivate D
S --> C : Dữ liệu hiển thị
C --> UI : Thông tin tài khoản
U -> UI : Chỉnh sửa và chọn Lưu
UI -> C : AuthController.updateProfile(principal, request)
C -> S : AuthService.updateProfile(userId, request)
S -> D : UserRepository.updateProfile(...)
activate D
D --> S : Giá trị sau cập nhật
deactivate D
S -> D : AuditLogRepository.insert(log)
S --> C : Dữ liệu đã lưu
C --> UI : Kết quả cập nhật
UI --> U : Hiển thị hồ sơ đã cập nhật
@enduml
```

**Kết quả:** Hồ sơ của tài khoản hiện tại được cập nhật và thay đổi được ghi nhật ký.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Hồ sơ cá nhân trên app: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `AccountRepositories / AccountProfileRepositories / AccountService`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | API authen-service | `AuthController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Nghiệp vụ authen-service | `AuthService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository`, `AuditLogRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Mục tiêu và điều kiện trên app:** Người dùng mở Tài khoản trên app, chỉnh sửa hồ sơ và lưu thành công để quay lại màn hình Tài khoản. Người dùng đã đăng nhập; họ tên, số điện thoại và đơn vị nhập vào đáp ứng quy tắc kiểm tra của app và backend.

**Kịch bản trên app:**

1. Người dùng mở Tài khoản trên giao diện.
2. Giao diện gọi hàm "`AccountRepositories.loadAccount()`" để tải hồ sơ.
3. Bộ xử lý trên app gọi hàm "`AuthController.me(principal)`" để lấy hồ sơ tài khoản hiện tại.
4. Bộ điều khiển gọi hàm "`AuthService.getProfile(userId)`" để lấy hồ sơ tài khoản hiện tại.
5. Dịch vụ xử lý gọi hàm "`UserRepository.findById(userId)`" để đọc tài khoản.
6. Dịch vụ xử lý trả hồ sơ cho bộ điều khiển.
7. Bộ điều khiển trả kết quả cho bộ xử lý trên app.
8. Bộ xử lý trên app trả hồ sơ hiện tại cho giao diện.
9. Người dùng chỉnh trường được phép rồi lưu trên giao diện.
10. Giao diện gọi hàm "`AccountProfileRepositories.save(...)`" để kiểm tra dữ liệu.
11. Bộ xử lý trên app gọi hàm "`AuthController.updateProfile(principal, request)`" để cập nhật hồ sơ tài khoản.
12. Bộ điều khiển gọi hàm "`AuthService.updateProfile(userId, request)`" để kiểm tra và cập nhật hồ sơ.
13. Dịch vụ xử lý gọi các hàm "`UserRepository.updateProfile(...)`", "`AuditLogRepository.insert(log)`" để lưu hồ sơ mới và nhật ký thay đổi.
14. Dịch vụ xử lý trả hồ sơ đã cập nhật cho bộ điều khiển.
15. Bộ điều khiển trả kết quả cho bộ xử lý trên app.
16. Bộ xử lý trên app trả cập nhật hồ sơ mới trên màn hình Tài khoản cho giao diện.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Hồ sơ cá nhân trên app
    participant M as «control» AccountRepositories / AccountProfileRepositories / AccountService
    participant C as «control» AuthController
    participant S as «control» AuthService
    participant D as Repository / weather_auth_db
    U->>UI: Mở Tài khoản
    UI->>M: AccountRepositories.loadAccount()
    M->>C: AuthController.me(principal)
    C->>S: AuthService.getProfile(userId)
    S->>D: UserRepository.findById(userId)
    S-->>C: Hồ sơ
    C-->>M: Kết quả
    M-->>UI: Hồ sơ hiện tại
    U->>UI: Chỉnh trường được phép rồi lưu
    UI->>M: AccountProfileRepositories.save(...)
    M->>C: AuthController.updateProfile(principal, request)
    C->>S: AuthService.updateProfile(userId, request)
    S->>D: UserRepository.updateProfile(...)#59; AuditLogRepository.insert(log)
    S-->>C: Hồ sơ đã cập nhật
    C-->>M: Kết quả
    M-->>UI: Cập nhật hồ sơ mới trên màn hình Tài khoản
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng trên app" as U
participant "«boundary»\nHồ sơ cá nhân trên app" as UI
participant "«control»\nAccountRepositories /\nAccountProfileRepositories\n/ AccountService" as M
participant "«control»\nAuthController" as C
participant "«control»\nAuthService" as S
participant "Repository /\nweather_auth_db" as D
U -> UI : Mở Tài khoản
UI -> M : AccountRepositories.loadAccount()
M -> C : AuthController.me(principal)
C -> S : AuthService.getProfile(userId)
S -> D : UserRepository.findById(userId)
S --> C : Hồ sơ
C --> M : Kết quả
M --> UI : Hồ sơ hiện tại
U -> UI : Chỉnh trường được phép rồi lưu
UI -> M : AccountProfileRepositories.save(...)
M -> C : AuthController.updateProfile(principal, request)
C -> S : AuthService.updateProfile(userId, request)
S -> D : UserRepository.updateProfile(...);\nAuditLogRepository.insert(log)
S --> C : Hồ sơ đã cập nhật
C --> M : Kết quả
M --> UI : Cập nhật hồ sơ mới trên màn hình Tài khoản
@enduml
```

**Kết quả trên app:** App nhận hồ sơ mới từ backend và cập nhật thông tin trên màn hình Tài khoản.

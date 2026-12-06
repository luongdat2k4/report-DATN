### 4.11. Module quản lý hồ sơ và tùy chọn cá nhân

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.11 cùng biểu đồ hoạt động tại mục 3.11. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.11.

**Phạm vi đối chiếu với use case:** Hình mô tả cập nhật hồ sơ/tùy chọn và xem lịch sử cá nhân của mục 2.11. Chỉ các trường hồ sơ được phép mới được thay đổi; thư điện tử và vai trò không được sửa ở đây. Đổi hoặc đặt mật khẩu là luồng thay thế của mục 2.11, không được triển khai thành chuỗi thông điệp riêng trong hình này.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện tài khoản cá nhân: phần xem và chỉnh sửa hồ sơ, tùy chọn cá nhân và phần Lịch sử cá nhân để tra cứu hoạt động của chính tài khoản. |
| C | **Control** | Tầng API thuộc hai dịch vụ backend | `AuthController` của `authen-service` nhận hồ sơ, mật khẩu và lịch sử cá nhân; `PreferenceController` của `service1` nhận tùy chọn. Hình gộp đầu mối để mô tả cùng module nghiệp vụ. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` và `service1` | `AuthService`, `TokenService`, `AuditLogService` xử lý tài khoản; `PreferenceService` xử lý tùy chọn. Đây là các lớp và lời gọi riêng, không phải một service duy nhất dùng chung hai database. |
| D | **Lifeline thường** — nhóm Repository/Database | Nhóm repository và dữ liệu của hai dịch vụ | Phía `authen-service`: `UserRepository`, `UserCredentialRepository`, `RefreshTokenRepository`, `AuditLogRepository` truy cập `weather_auth_db.users`, `user_credentials`, `refresh_tokens`, `audit_logs`. Phía `service1`: `UserPreferenceRepository` truy cập `weather_db.user_preferences`. Việc gộp đường sống không biểu thị giao dịch liên dịch vụ. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng cập nhật hồ sơ hoặc tùy chọn và xem lịch sử hoạt động của chính mình. Có phiên hợp lệ; định danh người thao tác được lấy từ JWT, không lấy tùy ý từ biểu mẫu.

**Kịch bản trên web:**

1. Người dùng mở tài khoản và chọn phần cần xem trên giao diện tài khoản cá nhân.
2. Giao diện tài khoản cá nhân gọi các hàm "`AuthController.me(principal)`" hoặc "`PreferenceController.get(user)`" để lấy hồ sơ hoặc tùy chọn kèm JWT.
3. Bộ điều khiển gọi các hàm "`AuthService.getProfile(userId)`" hoặc "`PreferenceService.get(userId)`" để đọc dữ liệu theo người dùng hiện tại.
4. Dịch vụ xử lý gọi các hàm "`UserRepository.findById(userId)`" hoặc "`UserPreferenceRepository.findPersonalById(userId)`" để truy vấn hồ sơ hoặc tùy chọn.
5. Kho dữ liệu trả dữ liệu đã lưu hoặc giá trị mặc định cho dịch vụ xử lý.
6. Dịch vụ xử lý trả dữ liệu hiển thị cho bộ điều khiển.
7. Bộ điều khiển trả thông tin tài khoản về giao diện tài khoản cá nhân.
8. Người dùng chỉnh sửa thông tin và chọn Lưu trên giao diện tài khoản cá nhân.
9. Giao diện tài khoản cá nhân gọi các hàm "`AuthController.updateProfile(principal, request)`" hoặc "`PreferenceController.update(user, request)`" để gửi thay đổi tới bộ điều khiển tương ứng.
10. Bộ điều khiển gọi các hàm "`AuthService.updateProfile(userId, request)`" hoặc "`PreferenceService.update(userId, request)`" để kiểm tra nội dung và danh tính.
11. Nếu dữ liệu không hợp lệ, dịch vụ xử lý trả lỗi trường dữ liệu hoặc quy tắc nghiệp vụ cho bộ điều khiển.
12. Bộ điều khiển trả nội dung cần sửa về giao diện tài khoản cá nhân.
13. Giao diện tài khoản cá nhân giữ thông tin đã lưu của người dùng.
14. Nếu thay đổi hợp lệ, dịch vụ xử lý gọi các hàm "`UserRepository.updateProfile(...)`" hoặc "`UserPreferenceRepository.setPersonal(...)`" để lưu hồ sơ hoặc tùy chọn của tài khoản.
15. Kho dữ liệu trả giá trị sau cập nhật cho dịch vụ xử lý.
16. Nếu thao tác là cập nhật hồ sơ, dịch vụ xử lý gọi hàm "`AuditLogRepository.insert(log)`" để ghi nhật ký thay đổi hồ sơ.
17. Dịch vụ xử lý trả dữ liệu đã lưu cho bộ điều khiển.
18. Bộ điều khiển trả kết quả cập nhật về giao diện tài khoản cá nhân.
19. Giao diện tài khoản cá nhân áp dụng thông tin và tùy chọn mới cho người dùng.
20. Khi muốn xem lịch sử hoạt động, người dùng mở Lịch sử cá nhân trên giao diện tài khoản cá nhân.
21. Giao diện tài khoản cá nhân gọi hàm "`AuthController.myAuditLogs(...)`" để yêu cầu nhật ký của chính mình.
22. Bộ điều khiển gọi hàm "`AuditLogService.searchOwn(...)`" để tra cứu theo định danh trong JWT.
23. Dịch vụ xử lý gọi hàm "`AuditLogRepository.search(filter, pageable)`" để lọc nhật ký theo người dùng hiện tại.
24. Kho dữ liệu trả hoạt động cá nhân cho dịch vụ xử lý.
25. Dịch vụ xử lý trả danh sách nhật ký cho bộ điều khiển.
26. Bộ điều khiển trả kết quả lịch sử về giao diện tài khoản cá nhân.
27. Giao diện tài khoản cá nhân hiển thị hoạt động cá nhân cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện tài khoản cá nhân trên web
    participant C as «control» AuthController / PreferenceController
    participant S as «control» AuthService / PreferenceService
    participant D as Repository / hai database (Lifeline gộp)
    U->>UI: Mở tài khoản và chọn phần cần xem
    UI->>C: AuthController.me(principal) / PreferenceController.get(user)
    C->>S: AuthService.getProfile(userId) / PreferenceService.get(userId)
    S->>D: UserRepository.findById(userId) / UserPreferenceRepository.findPersonalById(userId)
    D-->>S: Dữ liệu đã lưu hoặc giá trị mặc định
    S-->>C: Dữ liệu hiển thị
    C-->>UI: Thông tin tài khoản
    U->>UI: Chỉnh sửa và chọn Lưu
    UI->>C: AuthController.updateProfile(principal, request) / PreferenceController.update(user, request)
    C->>S: AuthService.updateProfile(userId, request) / PreferenceService.update(userId, request)
    alt Dữ liệu không hợp lệ
        S-->>C: Lỗi trường hoặc quy tắc nghiệp vụ
        C-->>UI: Nội dung cần sửa
        UI-->>U: Giữ thông tin đã lưu
    else Thay đổi hợp lệ
        S->>D: UserRepository.updateProfile(...) / UserPreferenceRepository.setPersonal(...)
        D-->>S: Giá trị sau cập nhật
        opt Thao tác cập nhật hồ sơ
            S->>D: AuditLogRepository.insert(log)
        end
        S-->>C: Dữ liệu đã lưu
        C-->>UI: Kết quả cập nhật
        UI-->>U: Áp dụng thông tin và tùy chọn mới
    end
    opt Người dùng xem lịch sử hoạt động
        U->>UI: Mở Lịch sử cá nhân
        UI->>C: AuthController.myAuditLogs(...)
        C->>S: AuditLogService.searchOwn(...)
        S->>D: AuditLogRepository.search(filter, pageable)
        D-->>S: Hoạt động cá nhân
        S-->>C: Danh sách nhật ký
        C-->>UI: Kết quả lịch sử
        UI-->>U: Hiển thị hoạt động cá nhân
    end
```

**Hình 30a: Biểu đồ tuần tự module quản lý hồ sơ và tùy chọn cá nhân trên web**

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
participant "«control»\nAuthController /\nPreferenceController" as C
participant "«control»\nAuthService /\nPreferenceService" as S
participant "Repository / hai database\n(Lifeline gộp)" as D
U -> UI : Mở tài khoản và chọn phần cần xem
UI -> C : AuthController.me(principal) /\nPreferenceController.get(user)
C -> S : AuthService.getProfile(userId) /\nPreferenceService.get(userId)
S -> D : UserRepository.findById(userId) /\nUserPreferenceRepository.findPersonalById(userId)
activate D
D --> S : Dữ liệu đã lưu hoặc giá trị mặc định
deactivate D
S --> C : Dữ liệu hiển thị
C --> UI : Thông tin tài khoản
U -> UI : Chỉnh sửa và chọn Lưu
UI -> C : AuthController.updateProfile(principal, request) /\nPreferenceController.update(user, request)
C -> S : AuthService.updateProfile(userId, request) /\nPreferenceService.update(userId, request)
alt Dữ liệu không hợp lệ
    S --> C : Lỗi trường hoặc quy tắc nghiệp vụ
    C --> UI : Nội dung cần sửa
    UI --> U : Giữ thông tin đã lưu
else Thay đổi hợp lệ
    S -> D : UserRepository.updateProfile(...) /\nUserPreferenceRepository.setPersonal(...)
    activate D
    D --> S : Giá trị sau cập nhật
    deactivate D
    opt Thao tác cập nhật hồ sơ
        S -> D : AuditLogRepository.insert(log)
    end
    S --> C : Dữ liệu đã lưu
    C --> UI : Kết quả cập nhật
    UI --> U : Áp dụng thông tin và tùy chọn mới
end
opt Người dùng xem lịch sử hoạt động
    U -> UI : Mở Lịch sử cá nhân
    UI -> C : AuthController.myAuditLogs(...)
    C -> S : AuditLogService.searchOwn(...)
    S -> D : AuditLogRepository.search(filter, pageable)
    activate D
    D --> S : Hoạt động cá nhân
    deactivate D
    S --> C : Danh sách nhật ký
    C --> UI : Kết quả lịch sử
    UI --> U : Hiển thị hoạt động cá nhân
end
@enduml
```

**Kết quả:** Các thay đổi chỉ tác động tài khoản hiện tại; không coi hồ sơ, tùy chọn và nhật ký là một giao dịch cập nhật chung giữa hai dịch vụ.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `AccountScreen`, các màn hình hồ sơ/mật khẩu và `AccountPreferencesScreen`: Tài khoản, hồ sơ, mật khẩu và tùy chọn trên app. |
| M | **Control** | Xử lý và giao tiếp API phía app | Các repository tài khoản, `AccountService` và `PersonalPreferences`. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | API authen-service | AuthController: hồ sơ hiện tại và đổi/đặt mật khẩu. |
| S | **Control** | Nghiệp vụ authen-service | AuthService và TokenService, phối hợp ghi nhật ký khi cập nhật. |
| D | **Lifeline thường** | Repository và MongoDB weather_auth_db | Các repository tài khoản, thông tin đăng nhập, refresh token và audit_logs; không lưu tùy chọn mobile tại đây. |
| L | **Lifeline thường** | Lưu trữ trên thiết bị | `TokenStorage` lưu phiên mới; `SharedPreferences` lưu đơn vị và ngôn ngữ theo tài khoản, không phải MongoDB. |

**Mục tiêu và điều kiện trên app:** Người dùng đã đăng nhập. Cập nhật hồ sơ/mật khẩu đi qua dịch vụ tài khoản; tùy chọn đơn vị và ngôn ngữ được lưu trên thiết bị.

**Kịch bản trên app:**

1. Người dùng mở Tài khoản trên giao diện tài khoản trên app.
2. Giao diện tài khoản cá nhân trên app gọi hàm "`AccountRepositories.loadAccount()`" để tải hồ sơ.
3. Bộ xử lý tài khoản cá nhân trên app gọi hàm "`AuthController.me(principal)`" để lấy hồ sơ tài khoản hiện tại.
4. Bộ điều khiển gọi hàm "`AuthService.getProfile(userId)`" để lấy hồ sơ tài khoản hiện tại.
5. Dịch vụ xử lý gọi hàm "`UserRepository.findById(userId)`" để đọc tài khoản.
6. Dịch vụ "`AuthService`" và "`TokenService`" trả hồ sơ cho bộ điều khiển "`AuthController`".
7. Bộ điều khiển "`AuthController`" trả kết quả cho bộ xử lý tài khoản và tùy chọn trên app.
8. Bộ xử lý tài khoản và tùy chọn trên app trả hồ sơ hoặc lỗi tải cho giao diện tài khoản trên app.
9. Nếu người dùng sửa hồ sơ, người dùng chỉnh trường được phép rồi lưu trên giao diện tài khoản trên app.
10. Giao diện tài khoản cá nhân trên app gọi hàm "`AccountProfileRepositories.save(...)`" để kiểm tra dữ liệu.
11. Nếu hợp lệ phía app, bộ xử lý tài khoản cá nhân trên app gọi hàm "`AuthController.updateProfile(principal, request)`" để cập nhật hồ sơ tài khoản.
12. Bộ điều khiển gọi hàm "`AuthService.updateProfile(userId, request)`" để kiểm tra và cập nhật hồ sơ.
13. Dịch vụ xử lý gọi các hàm "`UserRepository.updateProfile(...)`", "`AuditLogRepository.insert(log)`" để lưu thay đổi và nhật ký nếu hợp lệ.
14. Dịch vụ "`AuthService`" và "`TokenService`" trả hồ sơ mới hoặc lỗi cho bộ điều khiển "`AuthController`".
15. Bộ điều khiển "`AuthController`" trả kết quả cho bộ xử lý tài khoản và tùy chọn trên app.
16. Bộ xử lý tài khoản và tùy chọn trên app trả phản hồi để giao diện tài khoản trên app thành công thì trả hồ sơ mới về Tài khoản, lỗi thì giữ màn hình.
17. Nếu người dùng đổi hoặc đặt mật khẩu, người dùng nhập mật khẩu và xác nhận trên giao diện tài khoản trên app.
18. Giao diện tài khoản cá nhân trên app gọi hàm "`AccountPasswordRepositories.submit(...)`" để kiểm tra dữ liệu theo có / chưa có mật khẩu.
19. Nếu hợp lệ phía app, bộ xử lý tài khoản cá nhân trên app gọi hàm "`AuthController.changePassword(principal, request)`" để đổi hoặc đặt mật khẩu.
20. Bộ điều khiển gọi hàm "`AuthService.changePassword(userId, request)`" để kiểm tra, đổi / đặt mật khẩu và cấp lại phiên.
21. Dịch vụ xử lý gọi các hàm "`UserCredentialRepository.updatePasswordHashIfMatches(...)`", "`RefreshTokenRepository.revokeAllActive(userId)`", "`RefreshTokenRepository.insert(token)`", "`AuditLogRepository.insert(log)`" để cập nhật thông tin đăng nhập, phiên và nhật ký nếu hợp lệ.
22. Dịch vụ "`AuthService`" và "`TokenService`" trả cặp mã mới hoặc lỗi cho bộ điều khiển "`AuthController`".
23. Bộ điều khiển "`AuthController`" trả kết quả cho bộ xử lý tài khoản và tùy chọn trên app.
24. Nếu thành công, bộ xử lý tài khoản cá nhân trên app gọi hàm "`TokenStorage.save(...)`" để lưu cặp mã mới.
25. Bộ xử lý tài khoản và tùy chọn trên app trả phản hồi để giao diện tài khoản trên app quay lại Tài khoản.
26. Nếu thất bại, bộ xử lý tài khoản và tùy chọn trên app trả phản hồi để giao diện tài khoản trên app báo lỗi, giữ màn hình mật khẩu.
27. Nếu người dùng chỉnh tùy chọn, người dùng chọn đơn vị nhiệt độ, gió hoặc ngôn ngữ trên giao diện tài khoản trên app.
28. Giao diện tài khoản cá nhân trên app gọi hàm "`PersonalPreferences.update(...)`" để tự lưu thay đổi theo tài khoản.
29. Bộ xử lý tài khoản cá nhân trên app gọi hàm "`SharedPreferences.setString(key, value)`" để ghi tùy chọn vào SharedPreferences.
30. Bộ lưu trữ trên thiết bị trả kết quả lưu cho bộ xử lý tài khoản và tùy chọn trên app.
31. Nếu lưu thành công, bộ xử lý tài khoản và tùy chọn trên app trả phản hồi để giao diện tài khoản trên app áp dụng đơn vị và ngôn ngữ mới.
32. Nếu lưu lỗi, bộ xử lý tài khoản và tùy chọn trên app trả phản hồi để giao diện tài khoản trên app báo lỗi, giữ tùy chọn cũ.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Tài khoản / các màn hình con
    participant M as «control» Repository tài khoản / PersonalPreferences
    participant C as «control» AuthController
    participant S as «control» AuthService / TokenService
    participant D as Repository / weather_auth_db
    participant L as TokenStorage / SharedPreferences trên thiết bị
    U->>UI: Mở Tài khoản
    UI->>M: AccountRepositories.loadAccount()
    M->>C: AuthController.me(principal)
    C->>S: AuthService.getProfile(userId)
    S->>D: UserRepository.findById(userId)
    S-->>C: Hồ sơ
    C-->>M: Kết quả
    M-->>UI: Hồ sơ hoặc lỗi tải
    alt Người dùng sửa hồ sơ
        U->>UI: Chỉnh trường được phép rồi lưu
        UI->>M: AccountProfileRepositories.save(...)
        opt Hợp lệ phía app
            M->>C: AuthController.updateProfile(principal, request)
            C->>S: AuthService.updateProfile(userId, request)
            S->>D: UserRepository.updateProfile(...)#59; AuditLogRepository.insert(log)
            S-->>C: Hồ sơ mới hoặc lỗi
            C-->>M: Kết quả
            M-->>UI: Thành công thì trả hồ sơ mới về Tài khoản, lỗi thì giữ màn hình
        end
    else Người dùng đổi hoặc đặt mật khẩu
        U->>UI: Nhập mật khẩu và xác nhận
        UI->>M: AccountPasswordRepositories.submit(...)
        opt Hợp lệ phía app
            M->>C: AuthController.changePassword(principal, request)
            C->>S: AuthService.changePassword(userId, request)
            S->>D: UserCredentialRepository.updatePasswordHashIfMatches(...)#59; RefreshTokenRepository.revokeAllActive(userId)#59; RefreshTokenRepository.insert(token)#59; AuditLogRepository.insert(log)
            S-->>C: Cặp mã mới hoặc lỗi
            C-->>M: Kết quả
            alt Thành công
                M->>L: TokenStorage.save(...)
                M-->>UI: Quay lại Tài khoản
            else Thất bại
                M-->>UI: Báo lỗi, giữ màn hình mật khẩu
            end
        end
    else Người dùng chỉnh tùy chọn
        U->>UI: Chọn đơn vị nhiệt độ, gió hoặc ngôn ngữ
        UI->>M: PersonalPreferences.update(...)
        M->>L: SharedPreferences.setString(key, value)
        L-->>M: Kết quả lưu
        alt Lưu thành công
            M-->>UI: Áp dụng đơn vị và ngôn ngữ mới
        else Lưu lỗi
            M-->>UI: Báo lỗi, giữ tùy chọn cũ
        end
        Note over M,C: Không gọi API tùy chọn ở nhánh này
    end
    Note over UI,M: Dữ liệu không hợp lệ phía app được báo tại màn hình trước khi gọi API
    Note over UI,M: Xem lịch sử cá nhân theo mục 4.10
```

**Hình 30b: Biểu đồ tuần tự quản lý hồ sơ và tùy chọn cá nhân trên ứng dụng di động**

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
participant "«boundary»\nTài khoản / các màn hình\ncon" as UI
participant "«control»\nRepository tài khoản /\nPersonalPreferences" as M
participant "«control»\nAuthController" as C
participant "«control»\nAuthService / TokenService" as S
participant "Repository /\nweather_auth_db" as D
participant "TokenStorage /\nSharedPreferences trên\nthiết bị" as L
U -> UI : Mở Tài khoản
UI -> M : AccountRepositories.loadAccount()
M -> C : AuthController.me(principal)
C -> S : AuthService.getProfile(userId)
S -> D : UserRepository.findById(userId)
S --> C : Hồ sơ
C --> M : Kết quả
M --> UI : Hồ sơ hoặc lỗi tải
alt Người dùng sửa hồ sơ
    U -> UI : Chỉnh trường được phép rồi lưu
    UI -> M : AccountProfileRepositories.save(...)
    opt Hợp lệ phía app
        M -> C : AuthController.updateProfile(principal, request)
        C -> S : AuthService.updateProfile(userId, request)
        S -> D : UserRepository.updateProfile(...);\nAuditLogRepository.insert(log)
        S --> C : Hồ sơ mới hoặc lỗi
        C --> M : Kết quả
        M --> UI : Thành công thì trả hồ sơ mới về Tài khoản,\nlỗi thì giữ màn hình
    end
else Người dùng đổi hoặc đặt mật khẩu
    U -> UI : Nhập mật khẩu và xác nhận
    UI -> M : AccountPasswordRepositories.submit(...)
    opt Hợp lệ phía app
        M -> C : AuthController.changePassword(principal, request)
        C -> S : AuthService.changePassword(userId, request)
        S -> D : UserCredentialRepository.updatePasswordHashIfMatches(...);\nRefreshTokenRepository.revokeAllActive(userId);\nRefreshTokenRepository.insert(token);\nAuditLogRepository.insert(log)
        S --> C : Cặp mã mới hoặc lỗi
        C --> M : Kết quả
        alt Thành công
            M -> L : TokenStorage.save(...)
            M --> UI : Quay lại Tài khoản
        else Thất bại
            M --> UI : Báo lỗi, giữ màn hình mật khẩu
        end
    end
else Người dùng chỉnh tùy chọn
    U -> UI : Chọn đơn vị nhiệt độ, gió hoặc ngôn ngữ
    UI -> M : PersonalPreferences.update(...)
    M -> L : SharedPreferences.setString(key, value)
    activate L
    L --> M : Kết quả lưu
    deactivate L
    alt Lưu thành công
        M --> UI : Áp dụng đơn vị và ngôn ngữ mới
    else Lưu lỗi
        M --> UI : Báo lỗi, giữ tùy chọn cũ
    end
    note over M,C : Không gọi API tùy chọn ở nhánh này
end
note over UI,M : Dữ liệu không hợp lệ phía app được báo tại màn hình trước khi gọi\nAPI
note over UI,M : Xem lịch sử cá nhân theo mục 4.10
@enduml
```

**Kết quả trên app:** App phân biệt cập nhật tài khoản qua backend với tùy chọn lưu cục bộ; không đưa lời gọi API tùy chọn của web vào nhánh app.

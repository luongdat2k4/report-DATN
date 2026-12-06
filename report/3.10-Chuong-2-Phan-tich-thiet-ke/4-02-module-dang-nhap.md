### 4.2. Module đăng nhập và cấp lại phiên đăng nhập

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.2 cùng biểu đồ hoạt động tại mục 3.2. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.2.

**Phạm vi đối chiếu với use case:** Hình mô tả đăng nhập bằng mật khẩu và cấp lại phiên của mục 2.2, gồm các nhánh xác thực thất bại và mã làm mới không hợp lệ. Đăng nhập bằng mã điện thoại hoặc nhà cung cấp bên ngoài vẫn tuân theo mục 2.2, không được vẽ chi tiết ở đây.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện đăng nhập: biểu mẫu nhập thư điện tử hoặc số điện thoại và mật khẩu, hiển thị lỗi và chuyển đến màn hình chính khi thành công. Ở nhánh cấp lại phiên, UI đại diện cho ứng dụng web đang sử dụng, tự gửi refresh token và mở lại màn hình đăng nhập nếu bị từ chối. |
| C | **Control** | Tầng API của `authen-service` | `AuthController`: tiếp nhận đăng nhập và yêu cầu cấp lại token. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AuthService`, `TokenService` và `AuditLogService`: kiểm tra xác thực, cấp/thay thế token và ghi nhật ký. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository`, `UserCredentialRepository`, `RefreshTokenRepository`, `AuditLogRepository` truy cập lần lượt `users`, `user_credentials`, `refresh_tokens`, `audit_logs`. Luồng OTP/SSO thay thế còn dùng `otp_codes` hoặc `social_accounts`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Xác thực bằng mật khẩu và duy trì phiên bằng refresh token khi access token hết hạn. Tài khoản có thông tin đăng nhập phù hợp; thao tác cấp lại phiên cần refresh token còn hiệu lực.

**Kịch bản trên web:**

1. Người dùng nhập thư điện tử hoặc số điện thoại cùng mật khẩu trên giao diện đăng nhập.
2. Giao diện đăng nhập gọi hàm "`AuthController.login(request)`" để yêu cầu đăng nhập.
3. Bộ điều khiển gọi hàm "`AuthService.login(request)`" để xác thực thông tin.
4. Dịch vụ xử lý gọi các hàm "`UserRepository.findByEmail(email)`" hoặc "`UserRepository.findByPhone(phone)`", "`UserCredentialRepository.findById(userId)`" để đọc tài khoản và thông tin đăng nhập.
5. Kho dữ liệu trả tài khoản, trạng thái và bản băm mật khẩu cho AuthService.
6. Dịch vụ xử lý thực hiện lời gọi "`AuthServiceImpl.authenticate(user, password)`" để kiểm tra trạng thái và đối chiếu mật khẩu.
7. Nếu xác thực thất bại, dịch vụ xử lý gọi hàm "`AuditLogRepository.insert(log)`" để ghi nhật ký đăng nhập thất bại.
8. AuthService trả lỗi xác thực hoặc lỗi tài khoản bị khóa cho AuthController.
9. AuthController trả thông báo đăng nhập thất bại về giao diện đăng nhập.
10. Giao diện đăng nhập cho phép người dùng nhập lại thông tin đăng nhập.
11. Nếu xác thực thành công, dịch vụ xử lý gọi hàm "`UserRepository.updateLastLoginAt(...)`" để cập nhật lần đăng nhập gần nhất.
12. Nếu xác thực thành công, dịch vụ xử lý thực hiện lời gọi "`TokenService.issueTokens(user)`" để sinh cặp token.
13. Dịch vụ xử lý gọi các hàm "`RefreshTokenRepository.insert(token)`", "`AuditLogRepository.insert(log)`" để cập nhật tài khoản, lưu băm token và nhật ký.
14. AuthService trả thông tin tài khoản và cặp token cho AuthController.
15. AuthController trả kết quả đăng nhập về giao diện đăng nhập.
16. Giao diện đăng nhập mở màn hình chính cho người dùng.
17. Khi access token hết hạn trong quá trình sử dụng, giao diện đăng nhập gọi hàm "`AuthController.refresh(request)`" để yêu cầu cấp lại bằng refresh token.
18. Bộ điều khiển gọi hàm "`TokenService.refresh(refreshToken)`" để kiểm tra và thay thế refresh token.
19. Dịch vụ xử lý gọi các hàm "`RefreshTokenRepository.rotate(hash, now)`", "`UserRepository.findById(userId)`", "`RefreshTokenRepository.insert(token)`" để đọc token và tài khoản, cập nhật token nếu hợp lệ.
20. Kho dữ liệu trả kết quả kiểm tra và cập nhật cho AuthService.
21. Nếu refresh token hợp lệ, AuthService trả cặp token mới cho AuthController.
22. AuthController trả phiên mới về ứng dụng web.
23. Nếu refresh token không hợp lệ, AuthService thông báo từ chối cấp lại phiên cho AuthController.
24. AuthController yêu cầu ứng dụng web chuyển người dùng về màn hình đăng nhập.
25. Ứng dụng khách hiển thị màn hình đăng nhập cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện đăng nhập / ứng dụng web trên web
    participant C as «control» AuthController
    participant S as «control» AuthService / TokenService
    participant D as Repository / weather_auth_db (Lifeline gộp)
    U->>UI: Nhập định danh và mật khẩu
    UI->>C: AuthController.login(request)
    C->>S: AuthService.login(request)
    S->>D: UserRepository.findByEmail(email) / UserRepository.findByPhone(phone)#59; UserCredentialRepository.findById(userId)
    D-->>S: Tài khoản, trạng thái và passwordHash
    S->>S: AuthServiceImpl.authenticate(user, password)
    alt Xác thực thất bại
        S->>D: AuditLogRepository.insert(log)
        S-->>C: Lỗi xác thực hoặc tài khoản bị khóa
        C-->>UI: Thông báo đăng nhập thất bại
        UI-->>U: Cho phép nhập lại
    else Xác thực thành công
        S->>D: UserRepository.updateLastLoginAt(...)
        S->>S: TokenService.issueTokens(user)
        S->>D: RefreshTokenRepository.insert(token)#59; AuditLogRepository.insert(log)
        S-->>C: Tài khoản và cặp token
        C-->>UI: Kết quả đăng nhập
        UI-->>U: Mở màn hình chính
        opt Access token hết hạn khi tiếp tục sử dụng
            UI->>C: AuthController.refresh(request)
            C->>S: TokenService.refresh(refreshToken)
            S->>D: RefreshTokenRepository.rotate(hash, now)#59; UserRepository.findById(userId)#59; RefreshTokenRepository.insert(token)
            D-->>S: Kết quả kiểm tra và cập nhật
            alt Refresh token hợp lệ
                S-->>C: Cặp token mới
                C-->>UI: Phiên mới
            else Refresh token không hợp lệ
                S-->>C: Từ chối cấp lại
                C-->>UI: Yêu cầu đăng nhập lại
                UI-->>U: Hiển thị màn hình đăng nhập
            end
        end
    end
```

**Hình 21a: Biểu đồ tuần tự module đăng nhập và cấp lại phiên đăng nhập trên web**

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
U -> UI : Nhập định danh và mật khẩu
UI -> C : AuthController.login(request)
C -> S : AuthService.login(request)
S -> D : UserRepository.findByEmail(email) /\nUserRepository.findByPhone(phone);\nUserCredentialRepository.findById(userId)
activate D
D --> S : Tài khoản, trạng thái và passwordHash
deactivate D
activate S
S -> S : AuthServiceImpl.authenticate(user, password)
deactivate S
alt Xác thực thất bại
    S -> D : AuditLogRepository.insert(log)
    S --> C : Lỗi xác thực hoặc tài khoản bị khóa
    C --> UI : Thông báo đăng nhập thất bại
    UI --> U : Cho phép nhập lại
else Xác thực thành công
    S -> D : UserRepository.updateLastLoginAt(...)
    activate S
    S -> S : TokenService.issueTokens(user)
    deactivate S
    S -> D : RefreshTokenRepository.insert(token);\nAuditLogRepository.insert(log)
    S --> C : Tài khoản và cặp token
    C --> UI : Kết quả đăng nhập
    UI --> U : Mở màn hình chính
    opt Access token hết hạn khi tiếp tục sử dụng
        UI -> C : AuthController.refresh(request)
        C -> S : TokenService.refresh(refreshToken)
        S -> D : RefreshTokenRepository.rotate(hash, now);\nUserRepository.findById(userId);\nRefreshTokenRepository.insert(token)
        activate D
        D --> S : Kết quả kiểm tra và cập nhật
        deactivate D
        alt Refresh token hợp lệ
            S --> C : Cặp token mới
            C --> UI : Phiên mới
        else Refresh token không hợp lệ
            S --> C : Từ chối cấp lại
            C --> UI : Yêu cầu đăng nhập lại
            UI --> U : Hiển thị màn hình đăng nhập
        end
    end
end
@enduml
```

**Kết quả:** Chỉ thông tin xác thực hợp lệ mới nhận được cặp token; mỗi lần cấp lại dùng cơ chế thay thế refresh token.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `SplashScreen`, `LoginScreen`, `BodyLoginWidget`: Khởi động và Đăng nhập trên app. |
| M | **Control** | Xử lý và giao tiếp API phía app | `SplashRepositories`, `AuthRepositories`, các service và `AuthInterceptor`. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | API authen-service | AuthController: phiên, đăng nhập mật khẩu và đổi Google ID token. |
| S | **Control** | Nghiệp vụ authen-service | AuthService, GoogleTokenLoginService, TokenService; xử lý tương ứng với từng phương thức. |
| D | **Lifeline thường** | Repository và MongoDB weather_auth_db | Các repository tài khoản, thông tin đăng nhập, refresh token và nhật ký. |
| L | **Lifeline thường** | Lưu trữ trên thiết bị | `TokenStorage`; phiên kết thúc qua `SessionManager`. |
| G | **Lifeline thường, «service»** | Xác thực Google trên thiết bị | `GoogleAuth`: mở giao diện chọn tài khoản và lấy Google ID token. |

**Mục tiêu và điều kiện trên app:** Xác định phiên khi mở app, đăng nhập bằng mật khẩu hoặc Google và làm mới phiên khi cần. Tài khoản phải hoạt động; Google cần được cấu hình cho thiết bị.

**Kịch bản trên app:**

1. Người dùng mở app trên giao diện khởi động và đăng nhập.
2. Giao diện đăng nhập trên app gọi hàm "`SplashRepositories.checkSession()`" để kiểm tra phiên khởi động.
3. Bộ xử lý đăng nhập trên app gọi các hàm "`TokenStorage.hasSession()`", "`TokenStorage.accessToken()`" để đọc phiên đã lưu.
4. Bộ lưu trữ phiên trên thiết bị trả phiên hoặc chưa có phiên cho bộ xử lý phiên và đăng nhập trên app.
5. Nếu có phiên để kiểm tra, bộ xử lý đăng nhập trên app gọi hàm "`AuthController.me(principal)`" để lấy hồ sơ của tài khoản hiện tại.
6. Bộ điều khiển gọi hàm "`AuthService.getProfile(userId)`" để xác minh và lấy tài khoản hiện tại.
7. Dịch vụ xử lý gọi hàm "`UserRepository.findById(userId)`" để đọc tài khoản.
8. Kho dữ liệu trả tài khoản hoặc lỗi cho dịch vụ xác thực và quản lý phiên.
9. Dịch vụ xác thực và quản lý phiên trả kết quả cho bộ điều khiển "`AuthController`".
10. Bộ điều khiển "`AuthController`" trả hồ sơ hoặc lỗi phiên / kết nối cho bộ xử lý phiên và đăng nhập trên app.
11. Nếu phiên hợp lệ, bộ xử lý phiên và đăng nhập trên app trả phản hồi để giao diện khởi động và đăng nhập mở Dự báo.
12. Nếu phiên không còn hợp lệ, bộ xử lý đăng nhập trên app gọi hàm "`SessionManager.end(expired: false)`" để kết thúc phiên.
13. Bộ xử lý phiên và đăng nhập trên app trả phản hồi để giao diện khởi động và đăng nhập mở Đăng nhập.
14. Nếu lỗi mạng hoặc máy chủ, bộ xử lý phiên và đăng nhập trên app trả phản hồi để giao diện khởi động và đăng nhập báo lỗi tại khởi động và cho Thử lại.
15. Nếu chưa có phiên, bộ xử lý phiên và đăng nhập trên app trả phản hồi để giao diện khởi động và đăng nhập mở Đăng nhập.
16. Nếu người dùng thực hiện đăng nhập mới, người dùng chọn phương thức và lựa chọn ghi nhớ trên giao diện khởi động và đăng nhập.
17. Nếu người dùng chọn đăng nhập bằng mật khẩu, người dùng nhập định danh và mật khẩu trên giao diện khởi động và đăng nhập.
18. Giao diện đăng nhập trên app gọi hàm "`AuthRepositories.login(...)`" để kiểm tra dữ liệu.
19. Nếu dữ liệu không hợp lệ, bộ xử lý phiên và đăng nhập trên app trả lỗi nhập liệu, chưa gọi bộ điều khiển cho giao diện khởi động và đăng nhập.
20. Nếu hợp lệ, bộ xử lý đăng nhập trên app gọi hàm "`AuthController.login(request)`" để đăng nhập bằng định danh và mật khẩu.
21. Bộ điều khiển gọi hàm "`AuthService.login(request)`" để xác thực và cấp phiên.
22. Dịch vụ xử lý gọi các hàm "`UserRepository.findByEmail(email)`" hoặc "`UserRepository.findByPhone(phone)`", "`UserCredentialRepository.findById(userId)`", "`RefreshTokenRepository.insert(token)`", "`AuditLogRepository.insert(log)`" để đọc tài khoản, lưu phiên và nhật ký theo kết quả.
23. Dịch vụ xác thực và quản lý phiên trả phiên hoặc lỗi xác thực cho bộ điều khiển "`AuthController`".
24. Bộ điều khiển "`AuthController`" trả kết quả cho bộ xử lý phiên và đăng nhập trên app.
25. Nếu người dùng chọn Google, giao diện đăng nhập trên app gọi hàm "`AuthRepositories.loginWithGoogle(remember: remember)`" để bắt đầu đăng nhập.
26. Bộ xử lý đăng nhập trên app gọi hàm "`GoogleAuth.idToken()`" để mở bước chọn tài khoản và lấy ID token.
27. Thành phần đăng nhập Google trên thiết bị trả ID token, hủy hoặc lỗi cho bộ xử lý phiên và đăng nhập trên app.
28. Nếu có ID token, bộ xử lý đăng nhập trên app gọi hàm "`AuthController.googleTokenLogin(request)`" để đăng nhập bằng ID token Google.
29. Bộ điều khiển gọi hàm "`GoogleTokenLoginService.login(request)`" để kiểm tra ID token, tạo / liên kết tài khoản và cấp phiên.
30. Dịch vụ xử lý gọi các hàm "`UserRepository.findByEmail(email)`", "`SocialAccountRepository.insert(account)`", "`RefreshTokenRepository.insert(token)`", "`AuditLogRepository.insert(log)`" để đọc / ghi tài khoản, phiên và nhật ký.
31. Dịch vụ xác thực và quản lý phiên trả phiên hoặc lỗi cho bộ điều khiển "`AuthController`".
32. Bộ điều khiển "`AuthController`" trả kết quả cho bộ xử lý phiên và đăng nhập trên app.
33. Nếu nhận được phiên hợp lệ, bộ xử lý đăng nhập trên app gọi hàm "`TokenStorage.save(...)`" để lưu cặp mã theo lựa chọn ghi nhớ.
34. Bộ xử lý phiên và đăng nhập trên app trả phản hồi để giao diện khởi động và đăng nhập mở Dự báo và xóa các màn hình xác thực.
35. Nếu xác thực hoặc kết nối thất bại, bộ xử lý phiên và đăng nhập trên app trả phản hồi để giao diện khởi động và đăng nhập hiển thị lỗi để nhập lại.
36. Nếu yêu cầu có mã truy cập gặp lỗi phiên có thể làm mới, bộ xử lý đăng nhập trên app gọi hàm "`TokenStorage.refreshToken()`" để đọc refresh token.
37. Bộ xử lý đăng nhập trên app gọi hàm "`AuthController.refresh(request)`" để làm mới phiên đăng nhập.
38. Bộ điều khiển gọi hàm "`TokenService.refresh(refreshToken)`" để kiểm tra và thay refresh token.
39. Dịch vụ xử lý gọi các hàm "`RefreshTokenRepository.rotate(hash, now)`", "`UserRepository.findById(userId)`", "`RefreshTokenRepository.insert(token)`" để đọc và cập nhật phiên hợp lệ.
40. Dịch vụ xác thực và quản lý phiên trả cặp mã mới hoặc lỗi cho bộ điều khiển "`AuthController`".
41. Bộ điều khiển "`AuthController`" trả kết quả làm mới cho bộ xử lý phiên và đăng nhập trên app.
42. Nếu có cặp mã mới, bộ xử lý đăng nhập trên app gọi hàm "`TokenStorage.save(...)`" để lưu phiên mới.
43. Bộ xử lý đăng nhập trên app thực hiện lời gọi "`Dio.fetch(requestOptions)`" để gọi lại yêu cầu ban đầu bằng mã mới.
44. Nếu phiên không còn hợp lệ, bộ xử lý đăng nhập trên app gọi hàm "`SessionManager.expire()`" để xóa phiên và thông báo kết thúc.
45. Bộ lưu trữ phiên trên thiết bị trả phản hồi để giao diện khởi động và đăng nhập mở Đăng nhập.
46. Nếu lỗi mạng, bộ xử lý phiên và đăng nhập trên app trả trả lỗi kết nối cho màn hình xử lý cho giao diện khởi động và đăng nhập.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Khởi động / Đăng nhập
    participant M as «control» Repository / Service / AuthInterceptor
    participant L as TokenStorage / SessionManager
    participant G as «service» Google trên thiết bị
    participant C as «control» AuthController
    participant S as «control» AuthService / GoogleTokenLoginService / TokenService
    participant D as Repository / weather_auth_db
    U->>UI: Mở app
    UI->>M: SplashRepositories.checkSession()
    M->>L: TokenStorage.hasSession()#59; TokenStorage.accessToken()
    L-->>M: Phiên hoặc chưa có phiên
    alt Có phiên để kiểm tra
        M->>C: AuthController.me(principal)
        C->>S: AuthService.getProfile(userId)
        S->>D: UserRepository.findById(userId)
        D-->>S: Tài khoản hoặc lỗi
        S-->>C: Kết quả
        C-->>M: Hồ sơ hoặc lỗi phiên / kết nối
        Note over M,L: Lỗi phiên có thể được làm mới theo nhánh cuối hình
        alt Phiên hợp lệ
            M-->>UI: Mở Dự báo
        else Phiên không còn hợp lệ
            M->>L: SessionManager.end(expired: false)
            M-->>UI: Mở Đăng nhập
        else Lỗi mạng hoặc máy chủ
            M-->>UI: Báo lỗi tại khởi động và cho Thử lại
        end
    else Chưa có phiên
        M-->>UI: Mở Đăng nhập
    end
    opt Người dùng thực hiện đăng nhập mới
        U->>UI: Chọn phương thức và lựa chọn ghi nhớ
        alt Mật khẩu
            U->>UI: Nhập định danh và mật khẩu
            UI->>M: AuthRepositories.login(...)
            alt Dữ liệu không hợp lệ
                M-->>UI: Lỗi nhập liệu, chưa gọi API
            else Hợp lệ
                M->>C: AuthController.login(request)
                C->>S: AuthService.login(request)
                S->>D: UserRepository.findByEmail(email) / UserRepository.findByPhone(phone)#59; UserCredentialRepository.findById(userId)#59; RefreshTokenRepository.insert(token)#59; AuditLogRepository.insert(log)
                S-->>C: Phiên hoặc lỗi xác thực
                C-->>M: Kết quả
            end
        else Google
            UI->>M: AuthRepositories.loginWithGoogle(remember: remember)
            M->>G: GoogleAuth.idToken()
            G-->>M: ID token, hủy hoặc lỗi
            opt Có ID token
                M->>C: AuthController.googleTokenLogin(request)
                C->>S: GoogleTokenLoginService.login(request)
                S->>D: UserRepository.findByEmail(email)#59; SocialAccountRepository.insert(account)#59; RefreshTokenRepository.insert(token)#59; AuditLogRepository.insert(log)
                S-->>C: Phiên hoặc lỗi
                C-->>M: Kết quả
            end
            Note over UI,M: Hủy chọn Google thì giữ Đăng nhập, không báo lỗi
        end
        opt Nhận được phiên hợp lệ
            M->>L: TokenStorage.save(...)
            M-->>UI: Mở Dự báo và xóa các màn hình xác thực
        end
        opt Xác thực hoặc kết nối thất bại
            M-->>UI: Hiển thị lỗi để nhập lại
        end
    end
    opt Yêu cầu có mã truy cập gặp lỗi phiên có thể làm mới
        M->>L: TokenStorage.refreshToken()
        M->>C: AuthController.refresh(request)
        C->>S: TokenService.refresh(refreshToken)
        S->>D: RefreshTokenRepository.rotate(hash, now)#59; UserRepository.findById(userId)#59; RefreshTokenRepository.insert(token)
        S-->>C: Cặp mã mới hoặc lỗi
        C-->>M: Kết quả làm mới
        alt Có cặp mã mới
            M->>L: TokenStorage.save(...)
            M->>M: Dio.fetch(requestOptions)
        else Phiên không còn hợp lệ
            M->>L: SessionManager.expire()
            L-->>UI: Mở Đăng nhập
        else Lỗi mạng
            M-->>UI: Trả lỗi kết nối cho màn hình xử lý
        end
    end
```

**Hình 21b: Biểu đồ tuần tự đăng nhập và cấp lại phiên đăng nhập trên ứng dụng di động**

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
participant "«boundary»\nKhởi động / Đăng nhập" as UI
participant "«control»\nRepository / Service /\nAuthInterceptor" as M
participant "TokenStorage /\nSessionManager" as L
participant "«service»\nGoogle trên thiết bị" as G
participant "«control»\nAuthController" as C
participant "«control»\nAuthService /\nGoogleTokenLoginService /\nTokenService" as S
participant "Repository /\nweather_auth_db" as D
U -> UI : Mở app
UI -> M : SplashRepositories.checkSession()
M -> L : TokenStorage.hasSession();\nTokenStorage.accessToken()
activate L
L --> M : Phiên hoặc chưa có phiên
deactivate L
alt Có phiên để kiểm tra
    M -> C : AuthController.me(principal)
    C -> S : AuthService.getProfile(userId)
    S -> D : UserRepository.findById(userId)
    activate D
    D --> S : Tài khoản hoặc lỗi
    deactivate D
    S --> C : Kết quả
    C --> M : Hồ sơ hoặc lỗi phiên / kết nối
    note over M,L : Lỗi phiên có thể được làm mới theo nhánh cuối hình
    alt Phiên hợp lệ
        M --> UI : Mở Dự báo
    else Phiên không còn hợp lệ
        M -> L : SessionManager.end(expired: false)
        M --> UI : Mở Đăng nhập
    else Lỗi mạng hoặc máy chủ
        M --> UI : Báo lỗi tại khởi động và cho Thử lại
    end
else Chưa có phiên
    M --> UI : Mở Đăng nhập
end
opt Người dùng thực hiện đăng nhập mới
    U -> UI : Chọn phương thức và lựa chọn ghi nhớ
    alt Mật khẩu
        U -> UI : Nhập định danh và mật khẩu
        UI -> M : AuthRepositories.login(...)
        alt Dữ liệu không hợp lệ
            M --> UI : Lỗi nhập liệu, chưa gọi API
        else Hợp lệ
            M -> C : AuthController.login(request)
            C -> S : AuthService.login(request)
            S -> D : UserRepository.findByEmail(email) /\nUserRepository.findByPhone(phone);\nUserCredentialRepository.findById(userId);\nRefreshTokenRepository.insert(token);\nAuditLogRepository.insert(log)
            S --> C : Phiên hoặc lỗi xác thực
            C --> M : Kết quả
        end
    else Google
        UI -> M : AuthRepositories.loginWithGoogle(remember: remember)
        M -> G : GoogleAuth.idToken()
        activate G
        G --> M : ID token, hủy hoặc lỗi
        deactivate G
        opt Có ID token
            M -> C : AuthController.googleTokenLogin(request)
            C -> S : GoogleTokenLoginService.login(request)
            S -> D : UserRepository.findByEmail(email);\nSocialAccountRepository.insert(account);\nRefreshTokenRepository.insert(token);\nAuditLogRepository.insert(log)
            S --> C : Phiên hoặc lỗi
            C --> M : Kết quả
        end
        note over UI,M : Hủy chọn Google thì giữ Đăng nhập, không báo lỗi
    end
    opt Nhận được phiên hợp lệ
        M -> L : TokenStorage.save(...)
        M --> UI : Mở Dự báo và xóa các màn hình xác thực
    end
    opt Xác thực hoặc kết nối thất bại
        M --> UI : Hiển thị lỗi để nhập lại
    end
end
opt Yêu cầu có mã truy cập gặp lỗi phiên có thể làm mới
    M -> L : TokenStorage.refreshToken()
    M -> C : AuthController.refresh(request)
    C -> S : TokenService.refresh(refreshToken)
    S -> D : RefreshTokenRepository.rotate(hash, now);\nUserRepository.findById(userId);\nRefreshTokenRepository.insert(token)
    S --> C : Cặp mã mới hoặc lỗi
    C --> M : Kết quả làm mới
    alt Có cặp mã mới
        M -> L : TokenStorage.save(...)
        activate M
        M -> M : Dio.fetch(requestOptions)
        deactivate M
    else Phiên không còn hợp lệ
        M -> L : SessionManager.expire()
        L --> UI : Mở Đăng nhập
    else Lỗi mạng
        M --> UI : Trả lỗi kết nối cho màn hình xử lý
    end
end
@enduml
```

**Kết quả trên app:** Luồng Google trên app đổi ID token lấy phiên hệ thống; app tự quản lý việc lưu và làm mới phiên. Khác luồng web, app không chuyển hướng OAuth bằng trình duyệt trong kịch bản này.

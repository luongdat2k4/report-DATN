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
2. Giao diện đăng nhập gửi yêu cầu đăng nhập đến AuthController.
3. AuthController yêu cầu AuthService xác thực thông tin đăng nhập.
4. AuthService yêu cầu kho dữ liệu đọc tài khoản và thông tin đăng nhập.
5. Kho dữ liệu trả tài khoản, trạng thái và bản băm mật khẩu cho AuthService.
6. AuthService kiểm tra trạng thái tài khoản và đối chiếu mật khẩu.
7. Nếu xác thực thất bại, AuthService yêu cầu kho dữ liệu ghi nhật ký đăng nhập thất bại.
8. AuthService trả lỗi xác thực hoặc lỗi tài khoản bị khóa cho AuthController.
9. AuthController trả thông báo đăng nhập thất bại về giao diện đăng nhập.
10. Giao diện đăng nhập cho phép người dùng nhập lại thông tin đăng nhập.
11. Nếu xác thực thành công, AuthService phối hợp TokenService sinh cặp token.
12. AuthService yêu cầu kho dữ liệu cập nhật tài khoản, lưu bản băm token và nhật ký đăng nhập.
13. AuthService trả thông tin tài khoản và cặp token cho AuthController.
14. AuthController trả kết quả đăng nhập về giao diện đăng nhập.
15. Giao diện đăng nhập mở màn hình chính cho người dùng.
16. Khi access token hết hạn trong quá trình sử dụng, ứng dụng web gửi refresh token đến AuthController để yêu cầu cấp lại phiên.
17. AuthController yêu cầu AuthService kiểm tra và thay thế refresh token.
18. AuthService yêu cầu kho dữ liệu đọc token và tài khoản, đồng thời cập nhật token nếu hợp lệ.
19. Kho dữ liệu trả kết quả kiểm tra và cập nhật cho AuthService.
20. Nếu refresh token hợp lệ, AuthService trả cặp token mới cho AuthController.
21. AuthController trả phiên mới về ứng dụng web.
22. Nếu refresh token không hợp lệ, AuthService thông báo từ chối cấp lại phiên cho AuthController.
23. AuthController yêu cầu ứng dụng web chuyển người dùng về màn hình đăng nhập.
24. Ứng dụng khách hiển thị màn hình đăng nhập cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện đăng nhập / ứng dụng web trên web
    participant C as «control» AuthController
    participant S as «control» AuthService / TokenService
    participant D as Repository / weather_auth_db (Lifeline gộp)
    U->>UI: Nhập định danh và mật khẩu
    UI->>C: Yêu cầu đăng nhập
    C->>S: Xác thực thông tin
    S->>D: Đọc tài khoản và thông tin đăng nhập
    D-->>S: Tài khoản, trạng thái và passwordHash
    S->>S: Kiểm tra trạng thái và đối chiếu mật khẩu
    alt Xác thực thất bại
        S->>D: Ghi nhật ký đăng nhập thất bại
        S-->>C: Lỗi xác thực hoặc tài khoản bị khóa
        C-->>UI: Thông báo đăng nhập thất bại
        UI-->>U: Cho phép nhập lại
    else Xác thực thành công
        S->>S: Sinh cặp token
        S->>D: Cập nhật tài khoản, lưu băm token và nhật ký
        S-->>C: Tài khoản và cặp token
        C-->>UI: Kết quả đăng nhập
        UI-->>U: Mở màn hình chính
        opt Access token hết hạn khi tiếp tục sử dụng
            UI->>C: Yêu cầu cấp lại bằng refresh token
            C->>S: Kiểm tra và thay thế refresh token
            S->>D: Đọc token và tài khoản, cập nhật token nếu hợp lệ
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
UI -> C : Yêu cầu đăng nhập
C -> S : Xác thực thông tin
S -> D : Đọc tài khoản và thông tin đăng nhập
activate D
D --> S : Tài khoản, trạng thái và passwordHash
deactivate D
activate S
S -> S : Kiểm tra trạng thái và đối chiếu mật khẩu
deactivate S
alt Xác thực thất bại
    S -> D : Ghi nhật ký đăng nhập thất bại
    S --> C : Lỗi xác thực hoặc tài khoản bị khóa
    C --> UI : Thông báo đăng nhập thất bại
    UI --> U : Cho phép nhập lại
else Xác thực thành công
    activate S
    S -> S : Sinh cặp token
    deactivate S
    S -> D : Cập nhật tài khoản, lưu băm token và nhật\nký
    S --> C : Tài khoản và cặp token
    C --> UI : Kết quả đăng nhập
    UI --> U : Mở màn hình chính
    opt Access token hết hạn khi tiếp tục sử dụng
        UI -> C : Yêu cầu cấp lại bằng refresh token
        C -> S : Kiểm tra và thay thế refresh token
        S -> D : Đọc token và tài khoản, cập nhật token nếu\nhợp lệ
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
2. Giao diện khởi động và đăng nhập yêu cầu bộ xử lý phiên và đăng nhập trên app kiểm tra phiên khởi động.
3. Bộ xử lý phiên và đăng nhập trên app yêu cầu bộ lưu trữ phiên trên thiết bị đọc phiên đã lưu.
4. Bộ lưu trữ phiên trên thiết bị trả phiên hoặc chưa có phiên cho bộ xử lý phiên và đăng nhập trên app.
5. Nếu có phiên để kiểm tra, bộ xử lý phiên và đăng nhập trên app gửi yêu cầu GET /auth/me kèm mã truy cập đến bộ điều khiển `AuthController`.
6. Bộ điều khiển `AuthController` yêu cầu dịch vụ xác thực và quản lý phiên xác minh và lấy tài khoản hiện tại.
7. Dịch vụ xác thực và quản lý phiên yêu cầu kho dữ liệu đọc tài khoản.
8. Kho dữ liệu trả tài khoản hoặc lỗi cho dịch vụ xác thực và quản lý phiên.
9. Dịch vụ xác thực và quản lý phiên trả kết quả cho bộ điều khiển `AuthController`.
10. Bộ điều khiển `AuthController` trả hồ sơ hoặc lỗi phiên / kết nối cho bộ xử lý phiên và đăng nhập trên app.
11. Nếu phiên hợp lệ, bộ xử lý phiên và đăng nhập trên app trả phản hồi để giao diện khởi động và đăng nhập mở Dự báo.
12. Nếu phiên không còn hợp lệ, bộ xử lý phiên và đăng nhập trên app yêu cầu bộ lưu trữ phiên trên thiết bị kết thúc phiên.
13. Bộ xử lý phiên và đăng nhập trên app trả phản hồi để giao diện khởi động và đăng nhập mở Đăng nhập.
14. Nếu lỗi mạng hoặc máy chủ, bộ xử lý phiên và đăng nhập trên app trả phản hồi để giao diện khởi động và đăng nhập báo lỗi tại khởi động và cho Thử lại.
15. Nếu chưa có phiên, bộ xử lý phiên và đăng nhập trên app trả phản hồi để giao diện khởi động và đăng nhập mở Đăng nhập.
16. Nếu người dùng thực hiện đăng nhập mới, người dùng chọn phương thức và lựa chọn ghi nhớ trên giao diện khởi động và đăng nhập.
17. Nếu người dùng chọn đăng nhập bằng mật khẩu, người dùng nhập định danh và mật khẩu trên giao diện khởi động và đăng nhập.
18. Giao diện khởi động và đăng nhập yêu cầu bộ xử lý phiên và đăng nhập trên app kiểm tra dữ liệu.
19. Nếu dữ liệu không hợp lệ, bộ xử lý phiên và đăng nhập trên app trả lỗi nhập liệu, chưa gọi API cho giao diện khởi động và đăng nhập.
20. Nếu hợp lệ, bộ xử lý phiên và đăng nhập trên app gửi yêu cầu POST /auth/login đến bộ điều khiển `AuthController`.
21. Bộ điều khiển `AuthController` yêu cầu dịch vụ xác thực và quản lý phiên xác thực và cấp phiên.
22. Dịch vụ xác thực và quản lý phiên yêu cầu kho dữ liệu đọc tài khoản, lưu phiên và nhật ký theo kết quả.
23. Dịch vụ xác thực và quản lý phiên trả phiên hoặc lỗi xác thực cho bộ điều khiển `AuthController`.
24. Bộ điều khiển `AuthController` trả kết quả cho bộ xử lý phiên và đăng nhập trên app.
25. Nếu người dùng chọn đăng nhập bằng Google, giao diện khởi động và đăng nhập yêu cầu thành phần đăng nhập Google trên thiết bị mở chọn tài khoản.
26. Thành phần đăng nhập Google trên thiết bị trả ID token, hủy hoặc lỗi cho bộ xử lý phiên và đăng nhập trên app.
27. Nếu có ID token, bộ xử lý phiên và đăng nhập trên app gửi yêu cầu POST /auth/oauth2/google/token đến bộ điều khiển `AuthController`.
28. Bộ điều khiển `AuthController` yêu cầu dịch vụ xác thực và quản lý phiên kiểm tra ID token, tạo / liên kết tài khoản và cấp phiên.
29. Dịch vụ xác thực và quản lý phiên yêu cầu kho dữ liệu đọc / ghi tài khoản, phiên và nhật ký.
30. Dịch vụ xác thực và quản lý phiên trả phiên hoặc lỗi cho bộ điều khiển `AuthController`.
31. Bộ điều khiển `AuthController` trả kết quả cho bộ xử lý phiên và đăng nhập trên app.
32. Nếu nhận được phiên hợp lệ, bộ xử lý phiên và đăng nhập trên app yêu cầu bộ lưu trữ phiên trên thiết bị lưu cặp mã theo lựa chọn ghi nhớ.
33. Bộ xử lý phiên và đăng nhập trên app trả phản hồi để giao diện khởi động và đăng nhập mở Dự báo và xóa các màn hình xác thực.
34. Nếu xác thực hoặc kết nối thất bại, bộ xử lý phiên và đăng nhập trên app trả phản hồi để giao diện khởi động và đăng nhập hiển thị lỗi để nhập lại.
35. Nếu yêu cầu có mã truy cập gặp lỗi phiên có thể làm mới, bộ xử lý phiên và đăng nhập trên app yêu cầu bộ lưu trữ phiên trên thiết bị đọc refresh token.
36. Bộ xử lý phiên và đăng nhập trên app gửi yêu cầu POST /auth/refresh đến bộ điều khiển `AuthController`.
37. Bộ điều khiển `AuthController` yêu cầu dịch vụ xác thực và quản lý phiên kiểm tra và thay refresh token.
38. Dịch vụ xác thực và quản lý phiên yêu cầu kho dữ liệu đọc và cập nhật phiên hợp lệ.
39. Dịch vụ xác thực và quản lý phiên trả cặp mã mới hoặc lỗi cho bộ điều khiển `AuthController`.
40. Bộ điều khiển `AuthController` trả kết quả làm mới cho bộ xử lý phiên và đăng nhập trên app.
41. Nếu có cặp mã mới, bộ xử lý phiên và đăng nhập trên app yêu cầu bộ lưu trữ phiên trên thiết bị lưu phiên mới.
42. Bộ xử lý phiên và đăng nhập trên app gọi lại yêu cầu ban đầu bằng mã mới.
43. Nếu phiên không còn hợp lệ, bộ xử lý phiên và đăng nhập trên app yêu cầu bộ lưu trữ phiên trên thiết bị xóa phiên và thông báo kết thúc.
44. Bộ lưu trữ phiên trên thiết bị trả phản hồi để giao diện khởi động và đăng nhập mở Đăng nhập.
45. Nếu lỗi mạng, bộ xử lý phiên và đăng nhập trên app trả trả lỗi kết nối cho màn hình xử lý cho giao diện khởi động và đăng nhập.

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
    UI->>M: Kiểm tra phiên khởi động
    M->>L: Đọc phiên đã lưu
    L-->>M: Phiên hoặc chưa có phiên
    alt Có phiên để kiểm tra
        M->>C: GET /auth/me kèm mã truy cập
        C->>S: Xác minh và lấy tài khoản hiện tại
        S->>D: Đọc tài khoản
        D-->>S: Tài khoản hoặc lỗi
        S-->>C: Kết quả
        C-->>M: Hồ sơ hoặc lỗi phiên / kết nối
        Note over M,L: Lỗi phiên có thể được làm mới theo nhánh cuối hình
        alt Phiên hợp lệ
            M-->>UI: Mở Dự báo
        else Phiên không còn hợp lệ
            M->>L: Kết thúc phiên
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
            UI->>M: Kiểm tra dữ liệu
            alt Dữ liệu không hợp lệ
                M-->>UI: Lỗi nhập liệu, chưa gọi API
            else Hợp lệ
                M->>C: POST /auth/login
                C->>S: Xác thực và cấp phiên
                S->>D: Đọc tài khoản, lưu phiên và nhật ký theo kết quả
                S-->>C: Phiên hoặc lỗi xác thực
                C-->>M: Kết quả
            end
        else Google
            UI->>G: Mở chọn tài khoản
            G-->>M: ID token, hủy hoặc lỗi
            opt Có ID token
                M->>C: POST /auth/oauth2/google/token
                C->>S: Kiểm tra ID token, tạo / liên kết tài khoản và cấp phiên
                S->>D: Đọc / ghi tài khoản, phiên và nhật ký
                S-->>C: Phiên hoặc lỗi
                C-->>M: Kết quả
            end
            Note over UI,M: Hủy chọn Google thì giữ Đăng nhập, không báo lỗi
        end
        opt Nhận được phiên hợp lệ
            M->>L: Lưu cặp mã theo lựa chọn ghi nhớ
            M-->>UI: Mở Dự báo và xóa các màn hình xác thực
        end
        opt Xác thực hoặc kết nối thất bại
            M-->>UI: Hiển thị lỗi để nhập lại
        end
    end
    opt Yêu cầu có mã truy cập gặp lỗi phiên có thể làm mới
        M->>L: Đọc refresh token
        M->>C: POST /auth/refresh
        C->>S: Kiểm tra và thay refresh token
        S->>D: Đọc và cập nhật phiên hợp lệ
        S-->>C: Cặp mã mới hoặc lỗi
        C-->>M: Kết quả làm mới
        alt Có cặp mã mới
            M->>L: Lưu phiên mới
            M->>M: Gọi lại yêu cầu ban đầu bằng mã mới
        else Phiên không còn hợp lệ
            M->>L: Xóa phiên và thông báo kết thúc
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
UI -> M : Kiểm tra phiên khởi động
M -> L : Đọc phiên đã lưu
activate L
L --> M : Phiên hoặc chưa có phiên
deactivate L
alt Có phiên để kiểm tra
    M -> C : GET /auth/me kèm mã truy cập
    C -> S : Xác minh và lấy tài khoản hiện tại
    S -> D : Đọc tài khoản
    activate D
    D --> S : Tài khoản hoặc lỗi
    deactivate D
    S --> C : Kết quả
    C --> M : Hồ sơ hoặc lỗi phiên / kết nối
    note over M,L : Lỗi phiên có thể được làm mới theo nhánh cuối hình
    alt Phiên hợp lệ
        M --> UI : Mở Dự báo
    else Phiên không còn hợp lệ
        M -> L : Kết thúc phiên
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
        UI -> M : Kiểm tra dữ liệu
        alt Dữ liệu không hợp lệ
            M --> UI : Lỗi nhập liệu, chưa gọi API
        else Dữ liệu đăng nhập hợp lệ
            M -> C : POST /auth/login
            C -> S : Xác thực và cấp phiên
            S -> D : Đọc tài khoản, lưu phiên và nhật ký theo\nkết quả
            S --> C : Phiên hoặc lỗi xác thực
            C --> M : Kết quả
        end
    else Google
        UI -> G : Mở chọn tài khoản
        G --> M : ID token, hủy hoặc lỗi
        opt Có ID token
            M -> C : POST /auth/oauth2/google/token
            C -> S : Kiểm tra ID token, tạo / liên kết tài khoản\nvà cấp phiên
            S -> D : Đọc / ghi tài khoản, phiên và nhật ký
            S --> C : Phiên hoặc lỗi
            C --> M : Kết quả
        end
        note over UI,M : Hủy chọn Google thì giữ Đăng nhập, không báo lỗi
    end
    opt Nhận được phiên hợp lệ
        M -> L : Lưu cặp mã theo lựa chọn ghi nhớ
        M --> UI : Mở Dự báo và xóa các màn hình xác thực
    end
    opt Xác thực hoặc kết nối thất bại
        M --> UI : Hiển thị lỗi để nhập lại
    end
end
opt Yêu cầu có mã truy cập gặp lỗi phiên có thể làm mới
    M -> L : Đọc refresh token
    M -> C : POST /auth/refresh
    C -> S : Kiểm tra và thay refresh token
    S -> D : Đọc và cập nhật phiên hợp lệ
    S --> C : Cặp mã mới hoặc lỗi
    C --> M : Kết quả làm mới
    alt Có cặp mã mới
        M -> L : Lưu phiên mới
        activate M
        M -> M : Gọi lại yêu cầu ban đầu bằng mã mới
        deactivate M
    else Phiên không còn hợp lệ
        M -> L : Xóa phiên và thông báo kết thúc
        L --> UI : Mở Đăng nhập
    else Lỗi mạng
        M --> UI : Trả lỗi kết nối cho màn hình xử lý
    end
end
@enduml
```

**Kết quả trên app:** Luồng Google trên app đổi ID token lấy phiên hệ thống; app tự quản lý việc lưu và làm mới phiên. Khác luồng web, app không chuyển hướng OAuth bằng trình duyệt trong kịch bản này.

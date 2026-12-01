### 4.2. Module đăng nhập và cấp lại phiên đăng nhập

Kịch bản này làm rõ tương tác của chức năng tại mục 2.2.

**Phạm vi đối chiếu với use case:** Hình mô tả đăng nhập bằng mật khẩu và cấp lại phiên của mục 2.2, gồm các nhánh xác thực thất bại và mã làm mới không hợp lệ. Đăng nhập bằng mã điện thoại hoặc nhà cung cấp bên ngoài vẫn tuân theo mục 2.2, không được vẽ chi tiết ở đây.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Giao diện đăng nhập: biểu mẫu nhập thư điện tử hoặc số điện thoại và mật khẩu, hiển thị lỗi và chuyển đến màn hình chính khi thành công. Ở nhánh cấp lại phiên, UI đại diện cho ứng dụng khách đang sử dụng, tự gửi refresh token và mở lại màn hình đăng nhập nếu bị từ chối. |
| C | **Control** | Tầng API của `authen-service` | `AuthController`: tiếp nhận đăng nhập và yêu cầu cấp lại token. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AuthService`, `TokenService` và `AuditLogService`: kiểm tra xác thực, cấp/thay thế token và ghi nhật ký. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository`, `UserCredentialRepository`, `RefreshTokenRepository`, `AuditLogRepository` truy cập lần lượt `users`, `user_credentials`, `refresh_tokens`, `audit_logs`. Luồng OTP/SSO thay thế còn dùng `otp_codes` hoặc `social_accounts`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Xác thực bằng mật khẩu và duy trì phiên bằng refresh token khi access token hết hạn. Tài khoản có thông tin đăng nhập phù hợp; thao tác cấp lại phiên cần refresh token còn hiệu lực.

**Kịch bản:**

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
16. Khi access token hết hạn trong quá trình sử dụng, ứng dụng khách gửi refresh token đến AuthController để yêu cầu cấp lại phiên.
17. AuthController yêu cầu AuthService kiểm tra và thay thế refresh token.
18. AuthService yêu cầu kho dữ liệu đọc token và tài khoản, đồng thời cập nhật token nếu hợp lệ.
19. Kho dữ liệu trả kết quả kiểm tra và cập nhật cho AuthService.
20. Nếu refresh token hợp lệ, AuthService trả cặp token mới cho AuthController.
21. AuthController trả phiên mới về ứng dụng khách.
22. Nếu refresh token không hợp lệ, AuthService thông báo từ chối cấp lại phiên cho AuthController.
23. AuthController yêu cầu ứng dụng khách chuyển người dùng về màn hình đăng nhập.
24. Ứng dụng khách hiển thị màn hình đăng nhập cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện đăng nhập / ứng dụng khách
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

**Hình 21: Biểu đồ tuần tự module đăng nhập và cấp lại phiên đăng nhập**

**Kết quả:** Chỉ thông tin xác thực hợp lệ mới nhận được cặp token; mỗi lần cấp lại dùng cơ chế thay thế refresh token.

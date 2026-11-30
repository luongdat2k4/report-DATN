### 4.2. Module đăng nhập và cấp lại phiên

Kịch bản này làm rõ tương tác của chức năng tại mục 2.2.

**Phạm vi đối chiếu với use case:** Hình mô tả đăng nhập bằng mật khẩu và cấp lại phiên của mục 2.2, gồm các nhánh xác thực thất bại và mã làm mới không hợp lệ. Đăng nhập bằng mã điện thoại hoặc nhà cung cấp bên ngoài vẫn tuân theo mục 2.2, không được vẽ chi tiết ở đây.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. |
| C | **Control** | Tầng API của `authen-service` | `AuthController`: tiếp nhận đăng nhập và yêu cầu cấp lại token. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AuthService`, `TokenService` và `AuditLogService`: kiểm tra xác thực, cấp/thay thế token và ghi nhật ký. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository`, `UserCredentialRepository`, `RefreshTokenRepository`, `AuditLogRepository` truy cập lần lượt `users`, `user_credentials`, `refresh_tokens`, `audit_logs`. Luồng OTP/SSO thay thế còn dùng `otp_codes` hoặc `social_accounts`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Xác thực bằng mật khẩu và duy trì phiên bằng refresh token khi access token hết hạn. Tài khoản có thông tin đăng nhập phù hợp; thao tác cấp lại phiên cần refresh token còn hiệu lực.

**Kịch bản tương tác chính:**

1. Người dùng chọn chức năng **Đăng nhập**.
2. Hệ thống hiển thị màn hình đăng nhập và các phương thức xác thực đang được hỗ trợ.
3. Người dùng nhập thư điện tử hoặc số điện thoại cùng mật khẩu, sau đó chọn **Đăng nhập**.
4. Hệ thống kiểm tra thông tin xác thực và trạng thái hoạt động của tài khoản.
5. Hệ thống thiết lập phiên đăng nhập, ghi nhận lần đăng nhập và trả về thông tin tài khoản khi xác thực thành công.
6. Người dùng được chuyển tới màn hình chính và tiếp tục thao tác với quyền của tài khoản.
7. Hệ thống kiểm tra phiên khi người dùng tiếp tục sử dụng. Khi mã truy cập hết hạn, hệ thống tự yêu cầu cấp lại phiên bằng mã làm mới còn hiệu lực.
8. Hệ thống cấp phiên mới nếu đủ điều kiện, giúp người dùng tiếp tục thao tác mà không phải nhập lại mật khẩu.

**Luồng thay thế và ngoại lệ:**

1. Người dùng nhập sai thông tin đăng nhập. Hệ thống thông báo xác thực thất bại và cho phép nhập lại.
2. Người dùng đăng nhập bằng tài khoản đã bị khóa. Hệ thống thông báo tài khoản không thể đăng nhập và không cấp phiên.
3. Người dùng chọn đăng nhập bằng mã xác thực qua điện thoại hoặc Google/Microsoft khi phương thức đó khả dụng. Hệ thống hướng dẫn xác thực và mở màn hình chính nếu thành công.
4. Hệ thống không thể cấp lại phiên do mã làm mới hết hạn hoặc không hợp lệ. Hệ thống yêu cầu người dùng đăng nhập lại.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện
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

**Hình 21: Biểu đồ tuần tự module đăng nhập và cấp lại phiên**

**Kết quả:** Chỉ thông tin xác thực hợp lệ mới nhận được cặp token; mỗi lần cấp lại dùng cơ chế thay thế refresh token.

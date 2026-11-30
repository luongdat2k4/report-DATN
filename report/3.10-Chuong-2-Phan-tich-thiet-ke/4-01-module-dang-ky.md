### 4.1. Module đăng ký tài khoản

Kịch bản dưới đây mô tả trình tự tương tác được thể hiện trong biểu đồ tuần tự đăng ký tài khoản, tương ứng với chức năng tại mục 2.1.

**Phạm vi biểu đồ:** Đăng ký bằng thư điện tử và mật khẩu, bắt đầu khi khách gửi biểu mẫu. Biểu đồ thể hiện quá trình kiểm tra thông tin, phản hồi khi dữ liệu không hợp lệ hoặc trùng định danh, và tạo tài khoản kèm phiên đăng nhập khi thông tin hợp lệ.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Khách chưa đăng nhập, thực hiện đăng ký tài khoản mới. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Giao diện đăng ký tài khoản: biểu mẫu nhập họ tên, thư điện tử, số điện thoại tùy chọn, mật khẩu và xác nhận mật khẩu; gửi yêu cầu đăng ký, hiển thị lỗi và chuyển đến màn hình chính khi thành công. |
| C | **Control** | Tầng API của `authen-service` | `AuthController`: nhận yêu cầu đăng ký và trả phản hồi. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AuthService` (thực thi `AuthServiceImpl`), phối hợp `TokenService` và `AuditLogService`: tạo tài khoản, cấp token, ghi nhật ký. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository` → `users`; `UserCredentialRepository` → `user_credentials`; `RefreshTokenRepository` → `refresh_tokens`; `AuditLogRepository` → `audit_logs`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Khách gửi thông tin đăng ký bằng thư điện tử và mật khẩu để tạo tài khoản và nhận phiên đăng nhập. Khách đang ở biểu mẫu đăng ký; chức năng không yêu cầu đăng nhập trước đó.

**Kịch bản:**

1. Người dùng nhập thông tin vào biểu mẫu trên giao diện đăng ký tài khoản và chọn **Đăng ký**.
2. Giao diện đăng ký tài khoản gửi thông tin đăng ký đến bộ điều khiển `AuthController`.
3. Bộ điều khiển `AuthController` chuyển yêu cầu đến dịch vụ `AuthService` để kiểm tra và xử lý đăng ký.
4. Dịch vụ `AuthService` yêu cầu kho dữ liệu tra cứu thư điện tử và số điện thoại nếu có để kiểm tra định danh đã được sử dụng hay chưa.
5. Kho dữ liệu trả kết quả kiểm tra định danh cho dịch vụ `AuthService`.
6. Nếu dữ liệu không hợp lệ hoặc trùng định danh, dịch vụ `AuthService` trả lỗi đăng ký cho bộ điều khiển `AuthController`.
7. Bộ điều khiển `AuthController` trả mã lỗi và nội dung cần sửa về giao diện đăng ký tài khoản.
8. Giao diện đăng ký tài khoản hiển thị lỗi cho người dùng và giữ nguyên biểu mẫu, kết thúc xử lý yêu cầu trong trường hợp này.
9. Nếu thông tin hợp lệ, dịch vụ `AuthService` thực hiện băm mật khẩu và gán vai trò `USER` cho tài khoản.
10. Dịch vụ `AuthService` yêu cầu kho dữ liệu tạo tài khoản `User` và thông tin xác thực `UserCredential`.
11. Kho dữ liệu trả thông tin tài khoản đã tạo cho dịch vụ `AuthService`.
12. Dịch vụ `AuthService` sinh cặp access token và refresh token cho tài khoản vừa tạo.
13. Dịch vụ `AuthService` yêu cầu kho dữ liệu lưu bản băm refresh token và nhật ký đăng ký.
14. Kho dữ liệu trả kết quả lưu cho dịch vụ `AuthService`.
15. Dịch vụ `AuthService` trả thông tin tài khoản và cặp token cho bộ điều khiển `AuthController`.
16. Bộ điều khiển `AuthController` trả phản hồi đăng ký thành công về giao diện đăng ký tài khoản.
17. Giao diện đăng ký tài khoản chuyển người dùng đến màn hình chính để bắt đầu sử dụng hệ thống.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện đăng ký tài khoản
    participant C as «control» AuthController
    participant S as «control» AuthService / TokenService
    participant D as Repository / weather_auth_db (Lifeline gộp)
    U->>UI: Nhập thông tin và chọn Đăng ký
    UI->>C: Gửi thông tin đăng ký
    C->>S: Kiểm tra và xử lý đăng ký
    S->>D: Tra cứu email và số điện thoại nếu có
    D-->>S: Kết quả kiểm tra định danh
    alt Dữ liệu không hợp lệ hoặc trùng định danh
        S-->>C: Lỗi đăng ký
        C-->>UI: Mã lỗi và nội dung cần sửa
        UI-->>U: Hiển thị lỗi, giữ biểu mẫu
    else Thông tin hợp lệ
        S->>S: Băm mật khẩu, gán vai trò USER
        S->>D: Tạo User và UserCredential
        D-->>S: Tài khoản đã tạo
        S->>S: Sinh cặp access token và refresh token
        S->>D: Lưu băm refresh token và nhật ký đăng ký
        D-->>S: Kết quả lưu
        S-->>C: Thông tin tài khoản và cặp token
        C-->>UI: Đăng ký thành công
        UI-->>U: Mở màn hình chính
    end
```

**Hình 20: Biểu đồ tuần tự module đăng ký tài khoản**

**Kết quả:** Tài khoản mới có vai trò USER; mật khẩu và refresh token không được lưu dưới dạng đọc được.

### 4.1. Module đăng ký tài khoản

Kịch bản này làm rõ tương tác của chức năng tại mục 2.1.

**Phạm vi đối chiếu với use case:** Hình mô tả luồng đăng ký bằng mật khẩu thành công và nhánh dữ liệu không hợp lệ/trùng định danh của mục 2.1, bắt đầu từ lúc khách gửi biểu mẫu. Đăng ký qua nhà cung cấp bên ngoài là luồng thay thế tại mục 2.1, không được triển khai chi tiết trong hình này.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. |
| C | **Control** | Tầng API của `authen-service` | `AuthController`: nhận yêu cầu đăng ký và trả phản hồi. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AuthService` (thực thi `AuthServiceImpl`), phối hợp `TokenService` và `AuditLogService`: tạo tài khoản, cấp token, ghi nhật ký. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository` → `users`; `UserCredentialRepository` → `user_credentials`; `RefreshTokenRepository` → `refresh_tokens`; `AuditLogRepository` → `audit_logs`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Khách tạo tài khoản bằng thư điện tử và mật khẩu, nhận phiên đăng nhập để sử dụng ngay. Thông tin đăng ký đầy đủ; thư điện tử và số điện thoại nếu có chưa được sử dụng. Không yêu cầu phiên đăng nhập trước đó.

**Kịch bản tương tác chính:**

1. Khách chọn chức năng **Đăng ký tài khoản** trên màn hình chào hoặc màn hình đăng nhập.
2. Hệ thống hiển thị biểu mẫu gồm họ tên, thư điện tử, số điện thoại tùy chọn, mật khẩu và xác nhận mật khẩu.
3. Khách nhập thông tin vào biểu mẫu và chọn **Đăng ký**.
4. Hệ thống kiểm tra thông tin bắt buộc, định dạng thư điện tử, số điện thoại nếu có và sự trùng khớp của hai mật khẩu.
5. Hệ thống kiểm tra thư điện tử và số điện thoại đã được sử dụng hay chưa. Khi thông tin hợp lệ, hệ thống tạo tài khoản với quyền người dùng thông thường và bảo vệ mật khẩu trước khi lưu.
6. Hệ thống thiết lập phiên đăng nhập cho tài khoản vừa tạo và thông báo đăng ký thành công.
7. Khách được chuyển tới màn hình chính và có thể sử dụng các chức năng dành cho tài khoản đã đăng nhập.

**Luồng thay thế và ngoại lệ:**

1. Khách nhập thiếu hoặc sai thông tin. Hệ thống chỉ rõ nội dung cần sửa và giữ khách tại biểu mẫu đăng ký.
2. Khách nhập thư điện tử hoặc số điện thoại đã được sử dụng. Hệ thống thông báo thông tin bị trùng và yêu cầu khách chọn thông tin khác.
3. Khách chọn đăng ký bằng nhà cung cấp tài khoản bên ngoài đang được hỗ trợ. Hệ thống hướng dẫn xác thực tại nhà cung cấp, sau đó tạo hoặc liên kết tài khoản và đăng nhập khi thành công.
4. Hệ thống không thể hoàn thành việc tạo tài khoản do lỗi xử lý. Hệ thống thông báo chưa thể đăng ký và hướng dẫn khách thử lại.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện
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

### 4.11. Module hồ sơ và tùy chọn cá nhân

Kịch bản này làm rõ tương tác của chức năng tại mục 2.11.

**Phạm vi đối chiếu với use case:** Hình mô tả cập nhật hồ sơ/tùy chọn và xem lịch sử cá nhân của mục 2.11. Chỉ các trường hồ sơ được phép mới được thay đổi; thư điện tử và vai trò không được sửa ở đây. Đổi hoặc đặt mật khẩu là luồng thay thế của mục 2.11, không được triển khai thành chuỗi thông điệp riêng trong hình này.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. |
| C | **Control** | Tầng API thuộc hai dịch vụ backend | `AuthController` của `authen-service` nhận hồ sơ, mật khẩu và lịch sử cá nhân; `PreferenceController` của `service1` nhận tùy chọn. Hình gộp đầu mối để mô tả cùng module nghiệp vụ. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` và `service1` | `AuthService`, `TokenService`, `AuditLogService` xử lý tài khoản; `PreferenceService` xử lý tùy chọn. Đây là các lớp và lời gọi riêng, không phải một service duy nhất dùng chung hai database. |
| D | **Lifeline thường** — nhóm Repository/Database | Nhóm repository và dữ liệu của hai dịch vụ | Phía `authen-service`: `UserRepository`, `UserCredentialRepository`, `RefreshTokenRepository`, `AuditLogRepository` truy cập `weather_auth_db.users`, `user_credentials`, `refresh_tokens`, `audit_logs`. Phía `service1`: `UserPreferenceRepository` truy cập `weather_db.user_preferences`. Việc gộp đường sống không biểu thị giao dịch liên dịch vụ. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng cập nhật hồ sơ hoặc tùy chọn và xem lịch sử hoạt động của chính mình. Có phiên hợp lệ; định danh người thao tác được lấy từ JWT, không lấy tùy ý từ biểu mẫu.

**Kịch bản tương tác chính:**

1. Người dùng đã đăng nhập mở chức năng **Tài khoản** và chọn **Hồ sơ** hoặc **Tùy chọn**.
2. Hệ thống hiển thị thông tin đã lưu và các trường cho phép chỉnh sửa.
3. Người dùng sửa họ tên, số điện thoại, đơn vị công tác hoặc chọn vị trí mặc định, ngôn ngữ, đơn vị đo và chế độ giao diện theo nhu cầu. Thư điện tử và vai trò chỉ được xem trong chức năng hồ sơ.
4. Người dùng kiểm tra nội dung vừa nhập và chọn **Lưu**.
5. Hệ thống xác định tài khoản hiện tại, kiểm tra dữ liệu và lưu các thay đổi hợp lệ.
6. Hệ thống trả về thông tin đã lưu, thông báo thành công và cập nhật cách hiển thị theo tùy chọn mới.
7. Người dùng chọn phần **Lịch sử hoạt động** để xem các thao tác đã thực hiện.
8. Hệ thống trả về danh sách hoạt động của chính tài khoản đang đăng nhập.

**Luồng thay thế và ngoại lệ:**

1. Người dùng nhập thông tin sai định dạng hoặc trùng định danh. Hệ thống chỉ rõ nội dung cần sửa và giữ thông tin đã lưu trước đó.
2. Người dùng chọn **Đổi mật khẩu**, nhập mật khẩu hiện tại nếu tài khoản đã có mật khẩu, mật khẩu mới và xác nhận mật khẩu mới. Hệ thống kiểm tra, lưu mật khẩu hợp lệ và cấp lại phiên theo kết quả xử lý.
3. Người dùng nhập sai mật khẩu hiện tại hoặc hai mật khẩu mới không khớp. Hệ thống từ chối thay đổi và yêu cầu nhập lại.
4. Hệ thống phát hiện phiên đăng nhập không còn hợp lệ và không thể cấp lại theo mục 2.2. Hệ thống yêu cầu xác thực lại trước khi tiếp tục truy cập dữ liệu cá nhân.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện
    participant C as «control» API tài khoản / tùy chọn
    participant S as «control» AuthService / PreferenceService
    participant D as Repository / hai database (Lifeline gộp)
    U->>UI: Mở tài khoản và chọn phần cần xem
    UI->>C: Lấy hồ sơ hoặc tùy chọn kèm JWT
    C->>S: Đọc dữ liệu theo người dùng hiện tại
    S->>D: Truy vấn hồ sơ hoặc tùy chọn
    D-->>S: Dữ liệu đã lưu hoặc giá trị mặc định
    S-->>C: Dữ liệu hiển thị
    C-->>UI: Thông tin tài khoản
    U->>UI: Chỉnh sửa và chọn Lưu
    UI->>C: Gửi thay đổi tới API tương ứng
    C->>S: Kiểm tra nội dung và danh tính
    alt Dữ liệu không hợp lệ
        S-->>C: Lỗi trường hoặc quy tắc nghiệp vụ
        C-->>UI: Nội dung cần sửa
        UI-->>U: Giữ thông tin đã lưu
    else Thay đổi hợp lệ
        S->>D: Lưu hồ sơ hoặc tùy chọn của tài khoản
        D-->>S: Giá trị sau cập nhật
        opt Thao tác cập nhật hồ sơ
            S->>D: Ghi nhật ký thay đổi hồ sơ
        end
        S-->>C: Dữ liệu đã lưu
        C-->>UI: Kết quả cập nhật
        UI-->>U: Áp dụng thông tin và tùy chọn mới
    end
    opt Người dùng xem lịch sử hoạt động
        U->>UI: Mở Lịch sử cá nhân
        UI->>C: Yêu cầu nhật ký của chính mình
        C->>S: Tra cứu theo định danh trong JWT
        S->>D: Lọc nhật ký theo người dùng hiện tại
        D-->>S: Hoạt động cá nhân
        S-->>C: Danh sách nhật ký
        C-->>UI: Kết quả lịch sử
        UI-->>U: Hiển thị hoạt động cá nhân
    end
```

**Hình 30: Biểu đồ tuần tự module hồ sơ và tùy chọn cá nhân**

**Kết quả:** Các thay đổi chỉ tác động tài khoản hiện tại; không coi hồ sơ, tùy chọn và nhật ký là một giao dịch cập nhật chung giữa hai dịch vụ.

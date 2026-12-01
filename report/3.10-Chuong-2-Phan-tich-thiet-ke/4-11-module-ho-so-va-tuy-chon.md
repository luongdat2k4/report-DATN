### 4.11. Module quản lý hồ sơ và tùy chọn cá nhân

Kịch bản này làm rõ tương tác của chức năng tại mục 2.11.

**Phạm vi đối chiếu với use case:** Hình mô tả cập nhật hồ sơ/tùy chọn và xem lịch sử cá nhân của mục 2.11. Chỉ các trường hồ sơ được phép mới được thay đổi; thư điện tử và vai trò không được sửa ở đây. Đổi hoặc đặt mật khẩu là luồng thay thế của mục 2.11, không được triển khai thành chuỗi thông điệp riêng trong hình này.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Giao diện tài khoản cá nhân: phần xem và chỉnh sửa hồ sơ, tùy chọn cá nhân và phần Lịch sử cá nhân để tra cứu hoạt động của chính tài khoản. |
| C | **Control** | Tầng API thuộc hai dịch vụ backend | `AuthController` của `authen-service` nhận hồ sơ, mật khẩu và lịch sử cá nhân; `PreferenceController` của `service1` nhận tùy chọn. Hình gộp đầu mối để mô tả cùng module nghiệp vụ. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` và `service1` | `AuthService`, `TokenService`, `AuditLogService` xử lý tài khoản; `PreferenceService` xử lý tùy chọn. Đây là các lớp và lời gọi riêng, không phải một service duy nhất dùng chung hai database. |
| D | **Lifeline thường** — nhóm Repository/Database | Nhóm repository và dữ liệu của hai dịch vụ | Phía `authen-service`: `UserRepository`, `UserCredentialRepository`, `RefreshTokenRepository`, `AuditLogRepository` truy cập `weather_auth_db.users`, `user_credentials`, `refresh_tokens`, `audit_logs`. Phía `service1`: `UserPreferenceRepository` truy cập `weather_db.user_preferences`. Việc gộp đường sống không biểu thị giao dịch liên dịch vụ. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng cập nhật hồ sơ hoặc tùy chọn và xem lịch sử hoạt động của chính mình. Có phiên hợp lệ; định danh người thao tác được lấy từ JWT, không lấy tùy ý từ biểu mẫu.

**Kịch bản:**

1. Người dùng mở tài khoản và chọn phần cần xem trên giao diện tài khoản cá nhân.
2. Giao diện tài khoản cá nhân gửi yêu cầu lấy hồ sơ hoặc tùy chọn kèm JWT đến API tài khoản và tùy chọn.
3. API yêu cầu dịch vụ xử lý đọc dữ liệu theo người dùng hiện tại.
4. Dịch vụ xử lý yêu cầu kho dữ liệu truy vấn hồ sơ hoặc tùy chọn.
5. Kho dữ liệu trả dữ liệu đã lưu hoặc giá trị mặc định cho dịch vụ xử lý.
6. Dịch vụ xử lý trả dữ liệu hiển thị cho API.
7. API trả thông tin tài khoản về giao diện tài khoản cá nhân.
8. Người dùng chỉnh sửa thông tin và chọn Lưu trên giao diện tài khoản cá nhân.
9. Giao diện tài khoản cá nhân gửi thay đổi đến API tương ứng.
10. API yêu cầu dịch vụ xử lý kiểm tra nội dung và danh tính.
11. Nếu dữ liệu không hợp lệ, dịch vụ xử lý trả lỗi trường dữ liệu hoặc quy tắc nghiệp vụ cho API.
12. API trả nội dung cần sửa về giao diện tài khoản cá nhân.
13. Giao diện tài khoản cá nhân giữ thông tin đã lưu của người dùng.
14. Nếu thay đổi hợp lệ, dịch vụ xử lý yêu cầu kho dữ liệu lưu hồ sơ hoặc tùy chọn của tài khoản.
15. Kho dữ liệu trả giá trị sau cập nhật cho dịch vụ xử lý.
16. Nếu thao tác là cập nhật hồ sơ, dịch vụ xử lý yêu cầu kho dữ liệu ghi nhật ký thay đổi hồ sơ.
17. Dịch vụ xử lý trả dữ liệu đã lưu cho API.
18. API trả kết quả cập nhật về giao diện tài khoản cá nhân.
19. Giao diện tài khoản cá nhân áp dụng thông tin và tùy chọn mới cho người dùng.
20. Khi muốn xem lịch sử hoạt động, người dùng mở Lịch sử cá nhân trên giao diện tài khoản cá nhân.
21. Giao diện tài khoản cá nhân yêu cầu API cung cấp nhật ký của chính người dùng.
22. API yêu cầu dịch vụ xử lý tra cứu theo định danh trong JWT.
23. Dịch vụ xử lý yêu cầu kho dữ liệu lọc nhật ký theo người dùng hiện tại.
24. Kho dữ liệu trả hoạt động cá nhân cho dịch vụ xử lý.
25. Dịch vụ xử lý trả danh sách nhật ký cho API.
26. API trả kết quả lịch sử về giao diện tài khoản cá nhân.
27. Giao diện tài khoản cá nhân hiển thị hoạt động cá nhân cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện tài khoản cá nhân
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

**Hình 30: Biểu đồ tuần tự module quản lý hồ sơ và tùy chọn cá nhân**

**Kết quả:** Các thay đổi chỉ tác động tài khoản hiện tại; không coi hồ sơ, tùy chọn và nhật ký là một giao dịch cập nhật chung giữa hai dịch vụ.

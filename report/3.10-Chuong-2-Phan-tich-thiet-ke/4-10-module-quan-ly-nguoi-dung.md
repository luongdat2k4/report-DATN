### 4.10. Module quản lý người dùng và nhật ký thao tác

Kịch bản này làm rõ tương tác của chức năng tại mục 2.10.

**Phạm vi đối chiếu với use case:** Hình mô tả thay đổi vai trò, khóa/mở khóa và tra cứu nhật ký quản trị của mục 2.10. Tạo tài khoản mới là thao tác khác của cùng nhóm quản trị, không được vẽ chi tiết. Nhật ký của chính người dùng tại luồng thay thế mục 2.10 được mô tả riêng ở mục 2.11 và 4.11.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Giao diện quản lý người dùng và nhật ký dành cho quản trị viên: danh sách và chi tiết tài khoản, thao tác đổi vai trò, khóa/mở khóa, bộ lọc nhật ký và phần hiển thị trạng thái trước, sau thay đổi. |
| C | **Control** | Tầng API của `authen-service` | `AdminController`: tiếp nhận thao tác quản trị tài khoản và tra cứu nhật ký. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AdminUserService` và `AuditLogService`: bảo vệ quy tắc quản trị, cập nhật người dùng và ghi/đọc nhật ký. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository` → `users`; `AuditLogRepository` → `audit_logs`. Những thay đổi trong hình thuộc dữ liệu xác thực/quản trị, không phải collection cùng tên ở dịch vụ khác. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Quản trị viên đổi vai trò hoặc trạng thái tài khoản và tra cứu dấu vết thao tác. Tài khoản thực hiện còn hoạt động và có vai trò ADMIN; đối tượng cập nhật tồn tại.

**Kịch bản:**

1. Quản trị viên tìm kiếm và chọn tài khoản trên giao diện quản lý người dùng và nhật ký.
2. Giao diện quản lý người dùng và nhật ký gửi yêu cầu lấy danh sách hoặc chi tiết tài khoản kèm JWT đến API quản trị tài khoản.
3. API yêu cầu dịch vụ xử lý kiểm tra quyền quản trị hiện tại.
4. Dịch vụ xử lý yêu cầu kho dữ liệu đọc tài khoản và danh sách phù hợp.
5. Kho dữ liệu trả thông tin người dùng cho dịch vụ xử lý.
6. Dịch vụ xử lý trả danh sách hoặc chi tiết tài khoản cho API.
7. API trả thông tin tài khoản về giao diện quản lý người dùng và nhật ký để hiển thị.
8. Quản trị viên chọn đổi vai trò, khóa hoặc mở khóa tài khoản trên giao diện quản lý người dùng và nhật ký.
9. Giao diện quản lý người dùng và nhật ký gửi thay đổi và lý do đến API.
10. API yêu cầu dịch vụ xử lý kiểm tra các quy tắc cập nhật.
11. Dịch vụ xử lý yêu cầu kho dữ liệu đọc trạng thái trước thay đổi và các điều kiện quản trị.
12. Kho dữ liệu trả dữ liệu kiểm tra cho dịch vụ xử lý.
13. Nếu vi phạm quy tắc bảo vệ quản trị, dịch vụ xử lý thông báo từ chối thay đổi cho API.
14. API trả thông báo quy tắc bị vi phạm về giao diện quản lý người dùng và nhật ký.
15. Giao diện quản lý người dùng và nhật ký giữ thông tin cũ để quản trị viên xem.
16. Nếu thay đổi được phép, dịch vụ xử lý yêu cầu kho dữ liệu cập nhật tài khoản.
17. Kho dữ liệu trả trạng thái sau cập nhật cho dịch vụ xử lý.
18. Dịch vụ xử lý yêu cầu kho dữ liệu ghi nhật ký gồm người thực hiện và trạng thái trước, sau thay đổi.
19. Dịch vụ xử lý trả kết quả cập nhật cho API.
20. API trả thông tin mới về giao diện quản lý người dùng và nhật ký.
21. Giao diện quản lý người dùng và nhật ký thông báo thành công cho quản trị viên.
22. Khi muốn xem nhật ký, quản trị viên chọn bộ lọc nhật ký trên giao diện quản lý người dùng và nhật ký.
23. Giao diện quản lý người dùng và nhật ký gửi yêu cầu tra cứu nhật ký kèm JWT đến API.
24. API yêu cầu dịch vụ xử lý kiểm tra quyền và bộ lọc.
25. Dịch vụ xử lý yêu cầu kho dữ liệu đọc nhật ký phù hợp.
26. Kho dữ liệu trả danh sách nhật ký cho dịch vụ xử lý.
27. Dịch vụ xử lý trả kết quả tra cứu cho API.
28. API trả nhật ký cùng trạng thái trước và sau thay đổi về giao diện quản lý người dùng và nhật ký.
29. Giao diện quản lý người dùng và nhật ký hiển thị dữ liệu truy vết cho quản trị viên.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện quản lý người dùng và nhật ký
    participant C as «control» API quản trị tài khoản
    participant S as «control» AdminUserService / AuditLogService
    participant D as Repository / weather_auth_db (Lifeline gộp)
    U->>UI: Tìm kiếm và chọn tài khoản
    UI->>C: Yêu cầu danh sách hoặc chi tiết kèm JWT
    C->>S: Kiểm tra quyền quản trị hiện tại
    S->>D: Đọc tài khoản và danh sách phù hợp
    D-->>S: Thông tin người dùng
    S-->>C: Danh sách hoặc chi tiết
    C-->>UI: Hiển thị tài khoản
    U->>UI: Đổi vai trò hoặc khóa, mở khóa
    UI->>C: Gửi thay đổi và lý do
    C->>S: Kiểm tra quy tắc cập nhật
    S->>D: Đọc trạng thái trước và điều kiện quản trị
    D-->>S: Dữ liệu kiểm tra
    alt Vi phạm quy tắc bảo vệ quản trị
        S-->>C: Từ chối thay đổi
        C-->>UI: Thông báo quy tắc bị vi phạm
        UI-->>U: Giữ thông tin cũ
    else Thay đổi được phép
        S->>D: Cập nhật tài khoản
        D-->>S: Trạng thái sau cập nhật
        S->>D: Ghi nhật ký người thực hiện, trước và sau
        S-->>C: Kết quả cập nhật
        C-->>UI: Thông tin mới
        UI-->>U: Thông báo thành công
    end
    opt Quản trị viên xem nhật ký
        U->>UI: Chọn bộ lọc nhật ký
        UI->>C: Tra cứu nhật ký kèm JWT
        C->>S: Kiểm tra quyền và bộ lọc
        S->>D: Đọc nhật ký phù hợp
        D-->>S: Danh sách nhật ký
        S-->>C: Kết quả tra cứu
        C-->>UI: Nhật ký và trạng thái trước, sau
        UI-->>U: Hiển thị dữ liệu truy vết
    end
```

**Hình 29: Biểu đồ tuần tự module quản lý người dùng và nhật ký thao tác**

**Kết quả:** Cập nhật tài khoản có kiểm soát và truy vết được; nhật ký cá nhân của người dùng thường là luồng riêng ở mục 2.11.

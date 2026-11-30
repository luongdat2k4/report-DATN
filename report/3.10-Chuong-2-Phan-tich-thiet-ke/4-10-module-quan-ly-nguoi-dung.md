### 4.10. Module quản lý người dùng và nhật ký

Kịch bản này làm rõ tương tác của chức năng tại mục 2.10.

**Phạm vi đối chiếu với use case:** Hình mô tả thay đổi vai trò, khóa/mở khóa và tra cứu nhật ký quản trị của mục 2.10. Tạo tài khoản mới là thao tác khác của cùng nhóm quản trị, không được vẽ chi tiết. Nhật ký của chính người dùng tại luồng thay thế mục 2.10 được mô tả riêng ở mục 2.11 và 4.11.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. |
| C | **Control** | Tầng API của `authen-service` | `AdminController`: tiếp nhận thao tác quản trị tài khoản và tra cứu nhật ký. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AdminUserService` và `AuditLogService`: bảo vệ quy tắc quản trị, cập nhật người dùng và ghi/đọc nhật ký. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository` → `users`; `AuditLogRepository` → `audit_logs`. Những thay đổi trong hình thuộc dữ liệu xác thực/quản trị, không phải collection cùng tên ở dịch vụ khác. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Quản trị viên đổi vai trò hoặc trạng thái tài khoản và tra cứu dấu vết thao tác. Tài khoản thực hiện còn hoạt động và có vai trò ADMIN; đối tượng cập nhật tồn tại.

**Kịch bản tương tác chính:**

1. Quản trị viên mở chức năng **Quản trị** và chọn **Người dùng**.
2. Hệ thống kiểm tra quyền quản trị và hiển thị danh sách tài khoản.
3. Quản trị viên nhập từ khóa hoặc chọn bộ lọc để tìm tài khoản cần quản lý.
4. Hệ thống trả về danh sách phù hợp và hiển thị chi tiết khi quản trị viên chọn một tài khoản.
5. Quản trị viên chỉnh vai trò hoặc chọn khóa, mở khóa tài khoản, nhập lý do khi cần và xác nhận thao tác.
6. Hệ thống kiểm tra quy tắc bảo vệ tài khoản quản trị, sau đó cập nhật thay đổi hợp lệ và ghi nhật ký trước, sau.
7. Hệ thống trả về thông tin tài khoản sau cập nhật và thông báo thao tác thành công.
8. Quản trị viên chuyển sang phần **Nhật ký**, chọn người thực hiện, hành động, kết quả hoặc khoảng thời gian cần xem.
9. Hệ thống kiểm tra bộ lọc và hiển thị các bản ghi nhật ký phù hợp cùng thông tin truy vết.

**Luồng thay thế và ngoại lệ:**

1. Người dùng không còn quyền quản trị yêu cầu mở hoặc thao tác chức năng này. Hệ thống từ chối truy cập.
2. Quản trị viên tự gỡ quyền quản trị, tự khóa tài khoản hoặc thực hiện thay đổi làm mất quản trị viên hoạt động cuối cùng. Hệ thống thông báo vi phạm quy tắc và giữ dữ liệu cũ.
3. Quản trị viên nhập bộ lọc nhật ký không hợp lệ. Hệ thống yêu cầu chỉnh sửa trước khi tra cứu.
4. Quản trị viên thay đổi vai trò một tài khoản. Hệ thống lưu vai trò mới; quyền trong mã truy cập của tài khoản đó được cập nhật ở lần cấp mã tiếp theo.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện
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

**Hình 29: Biểu đồ tuần tự module quản lý người dùng và nhật ký**

**Kết quả:** Cập nhật tài khoản có kiểm soát và truy vết được; nhật ký cá nhân của người dùng thường là luồng riêng ở mục 2.11.

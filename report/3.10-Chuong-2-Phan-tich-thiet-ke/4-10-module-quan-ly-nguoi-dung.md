### 4.10. Module quản lý người dùng và nhật ký thao tác

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.10 cùng biểu đồ hoạt động tại mục 3.10. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.10.

**Phạm vi đối chiếu với use case:** Hình mô tả thay đổi vai trò, khóa/mở khóa và tra cứu nhật ký quản trị của mục 2.10. Tạo tài khoản mới là thao tác khác của cùng nhóm quản trị, không được vẽ chi tiết. Nhật ký cá nhân trên app được mô tả ở phần ứng dụng di động của mục này; mục 4.11 dẫn chiếu lại luồng đó.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện quản lý người dùng và nhật ký dành cho quản trị viên: danh sách và chi tiết tài khoản, thao tác đổi vai trò, khóa/mở khóa, bộ lọc nhật ký và phần hiển thị trạng thái trước, sau thay đổi. |
| C | **Control** | Tầng API của `authen-service` | `AdminController`: tiếp nhận thao tác quản trị tài khoản và tra cứu nhật ký. |
| S | **Control** | Tầng nghiệp vụ của `authen-service` | `AdminUserService` và `AuditLogService`: bảo vệ quy tắc quản trị, cập nhật người dùng và ghi/đọc nhật ký. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `authen-service` và MongoDB `weather_auth_db` | `UserRepository` → `users`; `AuditLogRepository` → `audit_logs`. Những thay đổi trong hình thuộc dữ liệu xác thực/quản trị, không phải collection cùng tên ở dịch vụ khác. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Quản trị viên đổi vai trò hoặc trạng thái tài khoản và tra cứu dấu vết thao tác. Tài khoản thực hiện còn hoạt động và có vai trò ADMIN; đối tượng cập nhật tồn tại.

**Kịch bản trên web:**

1. Quản trị viên tìm kiếm và chọn tài khoản trên giao diện quản lý người dùng và nhật ký.
2. Giao diện quản lý người dùng và nhật ký gọi các hàm "`AdminController.users(...)`" hoặc "`AdminController.user(id)`" để yêu cầu danh sách hoặc chi tiết kèm JWT.
3. Bộ điều khiển gọi các hàm "`AdminUserService.listUsers(...)`" hoặc "`AdminUserService.getUser(id)`" để kiểm tra quyền quản trị hiện tại.
4. Dịch vụ xử lý gọi các hàm "`UserRepository.search(...)`", "`UserRepository.findById(id)`" để đọc tài khoản và danh sách phù hợp.
5. Kho dữ liệu trả thông tin người dùng cho dịch vụ xử lý.
6. Dịch vụ xử lý trả danh sách hoặc chi tiết tài khoản cho bộ điều khiển.
7. Bộ điều khiển trả thông tin tài khoản về giao diện quản lý người dùng và nhật ký để hiển thị.
8. Quản trị viên chọn đổi vai trò, khóa hoặc mở khóa tài khoản trên giao diện quản lý người dùng và nhật ký.
9. Giao diện quản lý người dùng và nhật ký gọi các hàm "`AdminController.updateRoles(principal, id, request)`" hoặc "`AdminController.updateStatus(principal, id, request)`" để gửi thay đổi và lý do.
10. Bộ điều khiển gọi các hàm "`AdminUserService.updateRoles(adminId, id, request)`" hoặc "`AdminUserService.updateStatus(adminId, id, request)`" để kiểm tra quy tắc cập nhật.
11. Dịch vụ xử lý gọi các hàm "`UserRepository.findById(id)`", "`UserRepository.countActiveWithRole(...)`" để đọc trạng thái trước và điều kiện quản trị.
12. Kho dữ liệu trả dữ liệu kiểm tra cho dịch vụ xử lý.
13. Nếu vi phạm quy tắc bảo vệ quản trị, dịch vụ xử lý thông báo từ chối thay đổi cho bộ điều khiển.
14. Bộ điều khiển trả thông báo quy tắc bị vi phạm về giao diện quản lý người dùng và nhật ký.
15. Giao diện quản lý người dùng và nhật ký giữ thông tin cũ để quản trị viên xem.
16. Nếu thay đổi được phép, dịch vụ xử lý gọi các hàm "`UserRepository.updateRoles(...)`" hoặc "`UserRepository.updateStatus(...)`" để cập nhật tài khoản.
17. Kho dữ liệu trả trạng thái sau cập nhật cho dịch vụ xử lý.
18. Dịch vụ xử lý gọi hàm "`AuditLogRepository.insert(log)`" để ghi nhật ký người thực hiện, trước và sau.
19. Dịch vụ xử lý trả kết quả cập nhật cho bộ điều khiển.
20. Bộ điều khiển trả thông tin mới về giao diện quản lý người dùng và nhật ký.
21. Giao diện quản lý người dùng và nhật ký thông báo thành công cho quản trị viên.
22. Khi muốn xem nhật ký, quản trị viên chọn bộ lọc nhật ký trên giao diện quản lý người dùng và nhật ký.
23. Giao diện quản lý người dùng và nhật ký gọi hàm "`AdminController.auditLogs(...)`" để tra cứu nhật ký kèm JWT.
24. Bộ điều khiển gọi hàm "`AuditLogService.search(...)`" để kiểm tra quyền và bộ lọc.
25. Dịch vụ xử lý gọi hàm "`AuditLogRepository.search(filter, pageable)`" để đọc nhật ký phù hợp.
26. Kho dữ liệu trả danh sách nhật ký cho dịch vụ xử lý.
27. Dịch vụ xử lý trả kết quả tra cứu cho bộ điều khiển.
28. Bộ điều khiển trả nhật ký cùng trạng thái trước và sau thay đổi về giao diện quản lý người dùng và nhật ký.
29. Giao diện quản lý người dùng và nhật ký hiển thị dữ liệu truy vết cho quản trị viên.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện quản lý người dùng và nhật ký trên web
    participant C as «control» AdminController
    participant S as «control» AdminUserService / AuditLogService
    participant D as Repository / weather_auth_db (Lifeline gộp)
    U->>UI: Tìm kiếm và chọn tài khoản
    UI->>C: AdminController.users(...) / AdminController.user(id)
    C->>S: AdminUserService.listUsers(...) / AdminUserService.getUser(id)
    S->>D: UserRepository.search(...)#59; UserRepository.findById(id)
    D-->>S: Thông tin người dùng
    S-->>C: Danh sách hoặc chi tiết
    C-->>UI: Hiển thị tài khoản
    U->>UI: Đổi vai trò hoặc khóa, mở khóa
    UI->>C: AdminController.updateRoles(principal, id, request) / AdminController.updateStatus(principal, id, request)
    C->>S: AdminUserService.updateRoles(adminId, id, request) / AdminUserService.updateStatus(adminId, id, request)
    S->>D: UserRepository.findById(id)#59; UserRepository.countActiveWithRole(...)
    D-->>S: Dữ liệu kiểm tra
    alt Vi phạm quy tắc bảo vệ quản trị
        S-->>C: Từ chối thay đổi
        C-->>UI: Thông báo quy tắc bị vi phạm
        UI-->>U: Giữ thông tin cũ
    else Thay đổi được phép
        S->>D: UserRepository.updateRoles(...) / UserRepository.updateStatus(...)
        D-->>S: Trạng thái sau cập nhật
        S->>D: AuditLogRepository.insert(log)
        S-->>C: Kết quả cập nhật
        C-->>UI: Thông tin mới
        UI-->>U: Thông báo thành công
    end
    opt Quản trị viên xem nhật ký
        U->>UI: Chọn bộ lọc nhật ký
        UI->>C: AdminController.auditLogs(...)
        C->>S: AuditLogService.search(...)
        S->>D: AuditLogRepository.search(filter, pageable)
        D-->>S: Danh sách nhật ký
        S-->>C: Kết quả tra cứu
        C-->>UI: Nhật ký và trạng thái trước, sau
        UI-->>U: Hiển thị dữ liệu truy vết
    end
```

**Hình 29a: Biểu đồ tuần tự module quản lý người dùng và nhật ký thao tác trên web**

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
participant "«boundary»\nGiao diện quản lý người\ndùng và nhật ký trên web" as UI
participant "«control»\nAdminController" as C
participant "«control»\nAdminUserService /\nAuditLogService" as S
participant "Repository /\nweather_auth_db (Lifeline\ngộp)" as D
U -> UI : Tìm kiếm và chọn tài khoản
UI -> C : AdminController.users(...) /\nAdminController.user(id)
C -> S : AdminUserService.listUsers(...) /\nAdminUserService.getUser(id)
S -> D : UserRepository.search(...);\nUserRepository.findById(id)
activate D
D --> S : Thông tin người dùng
deactivate D
S --> C : Danh sách hoặc chi tiết
C --> UI : Hiển thị tài khoản
U -> UI : Đổi vai trò hoặc khóa, mở khóa
UI -> C : AdminController.updateRoles(principal, id, request) /\nAdminController.updateStatus(principal, id, request)
C -> S : AdminUserService.updateRoles(adminId, id, request) /\nAdminUserService.updateStatus(adminId, id, request)
S -> D : UserRepository.findById(id);\nUserRepository.countActiveWithRole(...)
activate D
D --> S : Dữ liệu kiểm tra
deactivate D
alt Vi phạm quy tắc bảo vệ quản trị
    S --> C : Từ chối thay đổi
    C --> UI : Thông báo quy tắc bị vi phạm
    UI --> U : Giữ thông tin cũ
else Thay đổi được phép
    S -> D : UserRepository.updateRoles(...) /\nUserRepository.updateStatus(...)
    activate D
    D --> S : Trạng thái sau cập nhật
    deactivate D
    S -> D : AuditLogRepository.insert(log)
    S --> C : Kết quả cập nhật
    C --> UI : Thông tin mới
    UI --> U : Thông báo thành công
end
opt Quản trị viên xem nhật ký
    U -> UI : Chọn bộ lọc nhật ký
    UI -> C : AdminController.auditLogs(...)
    C -> S : AuditLogService.search(...)
    S -> D : AuditLogRepository.search(filter, pageable)
    activate D
    D --> S : Danh sách nhật ký
    deactivate D
    S --> C : Kết quả tra cứu
    C --> UI : Nhật ký và trạng thái trước, sau
    UI --> U : Hiển thị dữ liệu truy vết
end
@enduml
```

**Kết quả:** Cập nhật tài khoản có kiểm soát và truy vết được; nhật ký cá nhân trên app được trình bày riêng bên dưới.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `AccountActivityScreen`, `BodyAccountActivityWidget`, bảng chi tiết hoạt động: Lịch sử hoạt động cá nhân trên app. |
| M | **Control** | Xử lý và giao tiếp API phía app | `AccountActivityRepositories`, `AccountService`. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | API authen-service | `AuthController.myAuditLogs(...)`: lấy người dùng từ JWT và chuyển yêu cầu đến dịch vụ nhật ký. |
| S | **Control** | Nghiệp vụ authen-service | AuditLogService.searchOwn: giới hạn nhật ký theo tài khoản đang đăng nhập. |
| D | **Lifeline thường** | Repository và MongoDB weather_auth_db | AuditLogRepository và audit_logs; không dùng API quản trị AdminController. |

**Mục tiêu và điều kiện trên app:** Người dùng đã đăng nhập xem nhật ký của chính mình. Kịch bản app dùng AuthController, không dùng API quản trị tài khoản của web.

**Kịch bản trên app:**

1. Người dùng mở Lịch sử hoạt động từ Tài khoản trên giao diện lịch sử hoạt động trên app.
2. Giao diện quản lý người dùng và nhật ký trên app gọi hàm "`AccountActivityRepositories.load()`" để tải trang đầu theo bộ lọc.
3. Bộ xử lý quản lý người dùng và nhật ký trên app gọi hàm "`AuthController.myAuditLogs(...)`" để lấy nhật ký của chính tài khoản.
4. Bộ điều khiển gọi hàm "`AuditLogService.searchOwn(...)`" để searchOwn với người dùng từ JWT.
5. Dịch vụ xử lý gọi hàm "`AuditLogRepository.search(filter, pageable)`" để đọc nhật ký của đúng tài khoản và bộ lọc.
6. Kho dữ liệu trả trang bản ghi cho dịch vụ "`AuditLogService`".
7. Dịch vụ "`AuditLogService`" trả kết quả phân trang cho bộ điều khiển "`AuthController`".
8. Bộ điều khiển "`AuthController`" trả nhật ký hoặc lỗi cho bộ xử lý lịch sử hoạt động trên app.
9. Nếu tải lỗi, bộ xử lý lịch sử hoạt động trên app trả lỗi và nút Thử lại cho giao diện lịch sử hoạt động trên app.
10. Nếu tải thành công, bộ xử lý lịch sử hoạt động trên app trả nhóm hoạt động theo ngày hoặc trạng thái trống cho giao diện lịch sử hoạt động trên app.
11. Nếu người dùng đổi bộ lọc, người dùng chọn hành động / khoảng thời gian trên giao diện lịch sử hoạt động trên app.
12. Giao diện quản lý người dùng và nhật ký trên app gọi các hàm "`AccountActivityRepositories.setRange(value)`" hoặc "`AccountActivityRepositories.setAction(value)`" để đặt bộ lọc và tải lại từ trang đầu.
13. Bộ xử lý quản lý người dùng và nhật ký trên app gọi hàm "`AuthController.myAuditLogs(...)`" để yêu cầu nhật ký cá nhân với bộ lọc mới.
14. Bộ điều khiển "`AuthController`" trả trang dữ liệu hoặc lỗi cho bộ xử lý lịch sử hoạt động trên app.
15. Bộ xử lý lịch sử hoạt động trên app trả phản hồi để giao diện lịch sử hoạt động trên app cập nhật danh sách hoặc lỗi.
16. Nếu cuộn tới cuối và còn dữ liệu, người dùng cuộn danh sách trên giao diện lịch sử hoạt động trên app.
17. Giao diện quản lý người dùng và nhật ký trên app gọi hàm "`AccountActivityRepositories.loadMore()`" để tải thêm khi chưa có yêu cầu đang xử lý.
18. Bộ xử lý quản lý người dùng và nhật ký trên app gọi hàm "`AuthController.myAuditLogs(...)`" để yêu cầu trang tiếp theo.
19. Bộ điều khiển "`AuthController`" trả trang dữ liệu hoặc lỗi cho bộ xử lý lịch sử hoạt động trên app.
20. Nếu tải thêm thành công, bộ xử lý lịch sử hoạt động trên app trả nối các bản ghi vào danh sách cho giao diện lịch sử hoạt động trên app.
21. Nếu tải thêm lỗi, bộ xử lý lịch sử hoạt động trên app trả phản hồi để giao diện lịch sử hoạt động trên app giữ danh sách hiện có.
22. Nếu người dùng xem chi tiết, người dùng chạm một hoạt động trên giao diện lịch sử hoạt động trên app.
23. Giao diện quản lý người dùng và nhật ký trên app thực hiện lời gọi "`showAccountActivityDetail(context, item)`" để mở bảng chi tiết từ dữ liệu đã tải.
24. Giao diện lịch sử hoạt động trên app hiển thị kết quả và thông tin thay đổi cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Lịch sử hoạt động cá nhân
    participant M as «control» AccountActivityRepositories / AccountService
    participant C as «control» AuthController
    participant S as «control» AuditLogService
    participant D as AuditLogRepository / weather_auth_db
    U->>UI: Mở Lịch sử hoạt động từ Tài khoản
    UI->>M: AccountActivityRepositories.load()
    M->>C: AuthController.myAuditLogs(...)
    C->>S: AuditLogService.searchOwn(...)
    S->>D: AuditLogRepository.search(filter, pageable)
    D-->>S: Trang bản ghi
    S-->>C: Kết quả phân trang
    C-->>M: Nhật ký hoặc lỗi
    alt Tải lỗi
        M-->>UI: Lỗi và nút Thử lại
    else Tải thành công
        M-->>UI: Nhóm hoạt động theo ngày hoặc trạng thái trống
        opt Người dùng đổi bộ lọc
            U->>UI: Chọn hành động / khoảng thời gian
            UI->>M: AccountActivityRepositories.setRange(value) / AccountActivityRepositories.setAction(value)
            M->>C: AuthController.myAuditLogs(...)
            C-->>M: Trang dữ liệu hoặc lỗi
            M-->>UI: Cập nhật danh sách hoặc lỗi
        end
        opt Cuộn tới cuối và còn dữ liệu
            U->>UI: Cuộn danh sách
            UI->>M: AccountActivityRepositories.loadMore()
            M->>C: AuthController.myAuditLogs(...)
            C-->>M: Trang dữ liệu hoặc lỗi
            alt Tải thêm thành công
                M-->>UI: Nối các bản ghi vào danh sách
            else Tải thêm lỗi
                M-->>UI: Giữ danh sách hiện có
            end
        end
        opt Người dùng xem chi tiết
            U->>UI: Chạm một hoạt động
            UI->>UI: showAccountActivityDetail(context, item)
            UI-->>U: Kết quả và thông tin thay đổi
        end
    end
```

**Hình 29b: Biểu đồ tuần tự xem lịch sử hoạt động cá nhân trên ứng dụng di động**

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
participant "«boundary»\nLịch sử hoạt động cá nhân" as UI
participant "«control»\nAccountActivityRepositories\n/ AccountService" as M
participant "«control»\nAuthController" as C
participant "«control»\nAuditLogService" as S
participant "AuditLogRepository /\nweather_auth_db" as D
U -> UI : Mở Lịch sử hoạt động từ Tài khoản
UI -> M : AccountActivityRepositories.load()
M -> C : AuthController.myAuditLogs(...)
C -> S : AuditLogService.searchOwn(...)
S -> D : AuditLogRepository.search(filter, pageable)
activate D
D --> S : Trang bản ghi
deactivate D
S --> C : Kết quả phân trang
C --> M : Nhật ký hoặc lỗi
alt Tải lỗi
    M --> UI : Lỗi và nút Thử lại
else Tải thành công
    M --> UI : Nhóm hoạt động theo ngày hoặc trạng thái\ntrống
    opt Người dùng đổi bộ lọc
        U -> UI : Chọn hành động / khoảng thời gian
        UI -> M : AccountActivityRepositories.setRange(value) /\nAccountActivityRepositories.setAction(value)
        M -> C : AuthController.myAuditLogs(...)
        activate C
        C --> M : Trang dữ liệu hoặc lỗi
        deactivate C
        M --> UI : Cập nhật danh sách hoặc lỗi
    end
    opt Cuộn tới cuối và còn dữ liệu
        U -> UI : Cuộn danh sách
        UI -> M : AccountActivityRepositories.loadMore()
        M -> C : AuthController.myAuditLogs(...)
        activate C
        C --> M : Trang dữ liệu hoặc lỗi
        deactivate C
        alt Tải thêm thành công
            M --> UI : Nối các bản ghi vào danh sách
        else Tải thêm lỗi
            M --> UI : Giữ danh sách hiện có
        end
    end
    opt Người dùng xem chi tiết
        U -> UI : Chạm một hoạt động
        activate UI
        UI -> UI : showAccountActivityDetail(context, item)
        deactivate UI
        UI --> U : Kết quả và thông tin thay đổi
    end
end
@enduml
```

**Kết quả trên app:** App chỉ xem nhật ký cá nhân. Các tương tác gán vai trò, khóa/mở khóa và nhật ký toàn hệ thống vẫn thuộc kịch bản web.

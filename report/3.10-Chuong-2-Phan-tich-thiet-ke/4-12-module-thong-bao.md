### 4.12. Module quản lý thông báo

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.12 và biểu đồ hoạt động tại mục 3.12.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.12.

**Phạm vi biểu đồ:** Người dùng mở danh sách và đọc một thông báo chưa đọc thuộc tài khoản trên web.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện thông báo trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API của `service1` | `NotificationController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Nghiệp vụ service1 | `Dịch vụ thông báo`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** | Repository và MongoDB weather_db | `UserNotificationRepository`, `NotificationEventRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng mở danh sách và đọc một thông báo chưa đọc thuộc tài khoản trên web. Người dùng có phiên hợp lệ; danh sách có một thông báo chưa đọc thuộc tài khoản và sự kiện thông báo còn tồn tại.

**Kịch bản trên web:**

1. Người dùng mở Thông báo trên giao diện.
2. Giao diện gọi các hàm "`NotificationController.list(...)`", "`NotificationController.unreadCount(user)`" để lấy danh sách và số chưa đọc kèm JWT.
3. Bộ điều khiển gọi các hàm "`NotificationService.list(...)`", "`NotificationService.unreadCount(userId)`" để tra cứu thông báo theo người dùng.
4. Dịch vụ xử lý gọi các hàm "`UserNotificationRepository.findPage(...)`", "`NotificationEventRepository.findAllById(ids)`", "`UserNotificationRepository.count(...)`" để đọc thông báo và trạng thái người nhận.
5. Kho dữ liệu trả danh sách và số chưa đọc cho dịch vụ xử lý.
6. Dịch vụ xử lý trả kết quả thông báo cho bộ điều khiển.
7. Bộ điều khiển trả dữ liệu hiển thị cho giao diện.
8. Giao diện hiển thị danh sách thông báo cho người dùng.
9. Người dùng mở một thông báo chưa đọc trên giao diện.
10. Giao diện gọi hàm "`NotificationController.markRead(id, user)`" để đánh dấu thông báo được chọn là đã đọc.
11. Bộ điều khiển gọi hàm "`NotificationService.markRead(userId, id)`" để cập nhật trạng thái đọc theo người nhận.
12. Dịch vụ xử lý gọi hàm "`UserNotificationRepository.markRead(...)`" để lưu trạng thái đã đọc của người nhận.
13. Kho dữ liệu trả trạng thái mới cho dịch vụ xử lý.
14. Dịch vụ xử lý trả kết quả cập nhật cho bộ điều khiển.
15. Bộ điều khiển trả cập nhật danh sách và số chưa đọc cho giao diện.
16. Giao diện hiển thị nội dung thông báo đã chọn cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện thông báo trên web
    participant C as «control» NotificationController
    participant S as «control» Dịch vụ thông báo
    participant D as Repository / weather_db (Lifeline gộp)
    U->>UI: Mở Thông báo
    UI->>C: NotificationController.list(...)#59; NotificationController.unreadCount(user)
    C->>S: NotificationService.list(...)#59; NotificationService.unreadCount(userId)
    S->>D: UserNotificationRepository.findPage(...)#59; NotificationEventRepository.findAllById(ids)#59; UserNotificationRepository.count(...)
    D-->>S: Danh sách và số chưa đọc
    S-->>C: Kết quả thông báo
    C-->>UI: Dữ liệu hiển thị
    UI-->>U: Danh sách thông báo
    U->>UI: Mở một thông báo chưa đọc
    UI->>C: NotificationController.markRead(id, user)
    C->>S: NotificationService.markRead(userId, id)
    S->>D: UserNotificationRepository.markRead(...)
    D-->>S: Trạng thái mới
    S-->>C: Kết quả cập nhật
    C-->>UI: Cập nhật danh sách và số chưa đọc
    UI-->>U: Hiển thị nội dung thông báo đã chọn
```

**Hình 31a: Biểu đồ tuần tự đọc một thông báo trên web**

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
participant "«boundary»\nGiao diện thông báo trên\nweb" as UI
participant "«control»\nNotificationController" as C
participant "«control»\nDịch vụ thông báo" as S
participant "Repository / weather_db\n(Lifeline gộp)" as D
U -> UI : Mở Thông báo
UI -> C : NotificationController.list(...);\nNotificationController.unreadCount(user)
C -> S : NotificationService.list(...);\nNotificationService.unreadCount(userId)
S -> D : UserNotificationRepository.findPage(...);\nNotificationEventRepository.findAllById(ids);\nUserNotificationRepository.count(...)
activate D
D --> S : Danh sách và số chưa đọc
deactivate D
S --> C : Kết quả thông báo
C --> UI : Dữ liệu hiển thị
UI --> U : Danh sách thông báo
U -> UI : Mở một thông báo chưa đọc
UI -> C : NotificationController.markRead(id, user)
C -> S : NotificationService.markRead(userId, id)
S -> D : UserNotificationRepository.markRead(...)
activate D
D --> S : Trạng thái mới
deactivate D
S --> C : Kết quả cập nhật
C --> UI : Cập nhật danh sách và số chưa đọc
UI --> U : Hiển thị nội dung thông báo đã chọn
@enduml
```

**Kết quả:** Nội dung thông báo được mở, trạng thái đã đọc và số chưa đọc được cập nhật.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Thông báo trên app: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `Trạng thái màn hình / AccountSettingsService`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | API service1 | `NotificationController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Nghiệp vụ service1 | `NotificationService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** | Repository và MongoDB weather_db | `UserNotificationRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Mục tiêu và điều kiện trên app:** Người dùng mở chuông thông báo trên app và đọc một thông báo chưa đọc trong danh sách. Người dùng đã đăng nhập; thông báo được chọn thuộc tài khoản, đang chưa đọc và có đầy đủ nội dung.

**Kịch bản trên app:**

1. Người dùng mở chuông từ Tài khoản trên giao diện.
2. Giao diện gọi hàm "`_AccountNotificationsScreenState.load()`" để tải thông báo.
3. Bộ xử lý trên app gọi hàm "`NotificationController.list(...)`" để lấy thông báo theo trạng thái, loại và trang.
4. Bộ điều khiển gọi hàm "`NotificationService.list(...)`" để lấy thông báo của người dùng từ JWT.
5. Dịch vụ xử lý gọi các hàm "`UserNotificationRepository.findPage(...)`", "`UserNotificationRepository.count(...)`" để đọc thông báo người nhận và số chưa đọc.
6. Dịch vụ xử lý trả kết quả cho bộ điều khiển.
7. Bộ điều khiển trả trang thông báo của tài khoản cho bộ xử lý trên app.
8. Bộ xử lý trên app trả danh sách thông báo và số chưa đọc cho giao diện.
9. Người dùng chạm thông báo trên giao diện.
10. Giao diện gọi hàm "`_AccountNotificationsScreenState.action(...)`" để yêu cầu đánh dấu đã đọc.
11. Bộ xử lý trên app gọi hàm "`NotificationController.markRead(id, user)`" để đánh dấu thông báo đã đọc.
12. Bộ điều khiển gọi hàm "`NotificationService.markRead(userId, id)`" để kiểm tra người nhận và cập nhật.
13. Dịch vụ xử lý gọi hàm "`UserNotificationRepository.markRead(...)`" để lưu trạng thái đã đọc của người nhận.
14. Dịch vụ xử lý trả kết quả cho bộ điều khiển.
15. Bộ điều khiển trả đánh dấu đã đọc thành công cho bộ xử lý trên app.
16. Bộ xử lý trên app gọi hàm "`NotificationController.list(...)`" để tải lại danh sách và số chưa đọc.
17. Bộ điều khiển trả kết quả cho bộ xử lý trên app.
18. Bộ xử lý trên app trả cập nhật danh sách cho giao diện.
19. Giao diện mở hộp thoại nội dung từ mục đã chọn cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Thông báo trên app
    participant M as «control» Trạng thái màn hình / AccountSettingsService
    participant C as «control» NotificationController
    participant S as «control» NotificationService
    participant D as Repository thông báo / weather_db
    U->>UI: Mở chuông từ Tài khoản
    UI->>M: _AccountNotificationsScreenState.load()
    M->>C: NotificationController.list(...)
    C->>S: NotificationService.list(...)
    S->>D: UserNotificationRepository.findPage(...)#59; UserNotificationRepository.count(...)
    S-->>C: Kết quả
    C-->>M: Trang thông báo của tài khoản
    M-->>UI: Danh sách thông báo và số chưa đọc
    U->>UI: Chạm thông báo
    UI->>M: _AccountNotificationsScreenState.action(...)
    M->>C: NotificationController.markRead(id, user)
    C->>S: NotificationService.markRead(userId, id)
    S->>D: UserNotificationRepository.markRead(...)
    S-->>C: Kết quả
    C-->>M: Đánh dấu đã đọc thành công
    M->>C: NotificationController.list(...)
    C-->>M: Kết quả
    M-->>UI: Cập nhật danh sách
    UI-->>U: Mở hộp thoại nội dung từ mục đã chọn
```

**Hình 31b: Biểu đồ tuần tự đọc một thông báo trên ứng dụng di động**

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
participant "«boundary»\nThông báo trên app" as UI
participant "«control»\nTrạng thái màn hình /\nAccountSettingsService" as M
participant "«control»\nNotificationController" as C
participant "«control»\nNotificationService" as S
participant "Repository thông báo /\nweather_db" as D
U -> UI : Mở chuông từ Tài khoản
UI -> M : _AccountNotificationsScreenState.load()
M -> C : NotificationController.list(...)
C -> S : NotificationService.list(...)
S -> D : UserNotificationRepository.findPage(...);\nUserNotificationRepository.count(...)
S --> C : Kết quả
C --> M : Trang thông báo của tài khoản
M --> UI : Danh sách thông báo và số chưa đọc
U -> UI : Chạm thông báo
UI -> M : _AccountNotificationsScreenState.action(...)
M -> C : NotificationController.markRead(id, user)
C -> S : NotificationService.markRead(userId, id)
S -> D : UserNotificationRepository.markRead(...)
S --> C : Kết quả
C --> M : Đánh dấu đã đọc thành công
M -> C : NotificationController.list(...)
activate C
C --> M : Kết quả
deactivate C
M --> UI : Cập nhật danh sách
UI --> U : Mở hộp thoại nội dung từ mục đã chọn
@enduml
```

**Kết quả trên app:** App đánh dấu thông báo đã đọc, tải lại danh sách và số chưa đọc, sau đó mở hộp thoại nội dung.

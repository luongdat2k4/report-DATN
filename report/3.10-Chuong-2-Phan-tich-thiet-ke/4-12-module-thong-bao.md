### 4.12. Module quản lý thông báo

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.12 và biểu đồ hoạt động tại mục 3.12.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.12.

**Phạm vi biểu đồ:** Người dùng mở danh sách và đọc một thông báo chưa đọc thuộc tài khoản trên web.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `NotificationController` | **Control** | API backend — service1 | Đối tượng NotificationController; tiếp nhận `list(...)`, `unreadCount(user)`, `markRead(id, user)`. |
| `NotificationService` | **Control** | Xử lý backend — service1 | Đối tượng NotificationService; tiếp nhận `list(...)`, `syncBroadcasts(uid)`, `unreadCount(userId)`, `markRead(userId, id)`. |
| `UserNotificationRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service1 | Đối tượng UserNotificationRepository; tiếp nhận `findPage(...)`, `count(uid, unreadOnly, type)`, `count(uid, true, null)`, `markRead(...)`. |
| `NotificationEventRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service1 | Đối tượng NotificationEventRepository; tiếp nhận `findAllById(ids)`, `findById(eventId)`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Mục tiêu và điều kiện:** Người dùng mở danh sách và đọc một thông báo chưa đọc thuộc tài khoản trên web. Người dùng có phiên hợp lệ; danh sách có một thông báo chưa đọc thuộc tài khoản và sự kiện thông báo còn tồn tại.

**Kịch bản trên web:**

1. Người dùng thao tác trên Giao diện thông báo trên web: Mở Thông báo.
2. Giao diện thông báo trên web gọi phương thức `list(...)` của NotificationController.
3. NotificationController gọi phương thức `list(...)` của NotificationService.
4. NotificationService gọi phương thức nội bộ `syncBroadcasts(uid)`.
5. NotificationService trả về cho NotificationService: Đã kiểm tra thông báo hệ thống.
6. NotificationService gọi phương thức `findPage(...)` của UserNotificationRepository.
7. UserNotificationRepository trả về cho NotificationService: Các trạng thái thông báo của trang.
8. NotificationService gọi phương thức `count(uid, unreadOnly, type)` của UserNotificationRepository.
9. UserNotificationRepository trả về cho NotificationService: Tổng số thông báo phù hợp.
10. NotificationService gọi phương thức `count(uid, true, null)` của UserNotificationRepository.
11. UserNotificationRepository trả về cho NotificationService: Số thông báo chưa đọc.
12. NotificationService gọi phương thức `findAllById(ids)` của NotificationEventRepository.
13. NotificationEventRepository trả về cho NotificationService: Nội dung các sự kiện thông báo.
14. NotificationService trả về cho NotificationController: Danh sách, tổng số và số chưa đọc.
15. NotificationController trả về cho Giao diện thông báo trên web: Danh sách, tổng số và số chưa đọc.
16. Giao diện thông báo trên web gọi phương thức `unreadCount(user)` của NotificationController.
17. NotificationController gọi phương thức `unreadCount(userId)` của NotificationService.
18. NotificationService gọi phương thức nội bộ `syncBroadcasts(uid)`.
19. NotificationService trả về cho NotificationService: Đã kiểm tra thông báo hệ thống.
20. NotificationService gọi phương thức `count(uid, true, null)` của UserNotificationRepository.
21. UserNotificationRepository trả về cho NotificationService: Số thông báo chưa đọc.
22. NotificationService trả về cho NotificationController: Số thông báo chưa đọc.
23. NotificationController trả về cho Giao diện thông báo trên web: Số thông báo chưa đọc.
24. Giao diện thông báo trên web hiển thị cho người dùng: Danh sách và số thông báo chưa đọc.
25. Người dùng thao tác trên Giao diện thông báo trên web: Mở một thông báo chưa đọc.
26. Giao diện thông báo trên web gọi phương thức `markRead(id, user)` của NotificationController.
27. NotificationController gọi phương thức `markRead(userId, id)` của NotificationService.
28. NotificationService gọi phương thức `markRead(...)` của UserNotificationRepository.
29. UserNotificationRepository trả về cho NotificationService: Trạng thái người nhận đã cập nhật.
30. NotificationService gọi phương thức `findById(eventId)` của NotificationEventRepository.
31. NotificationEventRepository trả về cho NotificationService: Nội dung sự kiện thông báo.
32. NotificationService trả về cho NotificationController: Thông báo đã đọc.
33. NotificationController trả về cho Giao diện thông báo trên web: Thông báo đã đọc.
34. Giao diện thông báo trên web hiển thị cho người dùng: Nội dung thông báo đã chọn.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện thông báo trên web
    participant NotificationController as «control» NotificationController
    participant NotificationService as «control» NotificationService
    participant UserNotificationRepository as «repository» UserNotificationRepository
    participant NotificationEventRepository as «repository» NotificationEventRepository
    U->>UI: Mở Thông báo
    UI->>NotificationController: list(...)
    NotificationController->>NotificationService: list(...)
    NotificationService->>NotificationService: syncBroadcasts(uid)
    NotificationService-->>NotificationService: Đã kiểm tra thông báo hệ thống
    NotificationService->>UserNotificationRepository: findPage(...)
    UserNotificationRepository-->>NotificationService: Các trạng thái thông báo của trang
    NotificationService->>UserNotificationRepository: count(uid, unreadOnly, type)
    UserNotificationRepository-->>NotificationService: Tổng số thông báo phù hợp
    NotificationService->>UserNotificationRepository: count(uid, true, null)
    UserNotificationRepository-->>NotificationService: Số thông báo chưa đọc
    NotificationService->>NotificationEventRepository: findAllById(ids)
    NotificationEventRepository-->>NotificationService: Nội dung các sự kiện thông báo
    NotificationService-->>NotificationController: Danh sách, tổng số và số chưa đọc
    NotificationController-->>UI: Danh sách, tổng số và số chưa đọc
    UI->>NotificationController: unreadCount(user)
    NotificationController->>NotificationService: unreadCount(userId)
    NotificationService->>NotificationService: syncBroadcasts(uid)
    NotificationService-->>NotificationService: Đã kiểm tra thông báo hệ thống
    NotificationService->>UserNotificationRepository: count(uid, true, null)
    UserNotificationRepository-->>NotificationService: Số thông báo chưa đọc
    NotificationService-->>NotificationController: Số thông báo chưa đọc
    NotificationController-->>UI: Số thông báo chưa đọc
    UI-->>U: Danh sách và số thông báo chưa đọc
    U->>UI: Mở một thông báo chưa đọc
    UI->>NotificationController: markRead(id, user)
    NotificationController->>NotificationService: markRead(userId, id)
    NotificationService->>UserNotificationRepository: markRead(...)
    UserNotificationRepository-->>NotificationService: Trạng thái người nhận đã cập nhật
    NotificationService->>NotificationEventRepository: findById(eventId)
    NotificationEventRepository-->>NotificationService: Nội dung sự kiện thông báo
    NotificationService-->>NotificationController: Thông báo đã đọc
    NotificationController-->>UI: Thông báo đã đọc
    UI-->>U: Nội dung thông báo đã chọn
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
actor "Người dùng" as U
participant "«boundary»\nGiao diện thông báo trên web" as UI
participant "«control»\nNotificationController" as NotificationController
participant "«control»\nNotificationService" as NotificationService
participant "«repository»\nUserNotificationRepository" as UserNotificationRepository
participant "«repository»\nNotificationEventRepository" as NotificationEventRepository
U -> UI : Mở Thông báo
UI -> NotificationController : list(...)
NotificationController -> NotificationService : list(...)
NotificationService -> NotificationService : syncBroadcasts(uid)
NotificationService --> NotificationService : Đã kiểm tra thông báo hệ thống
NotificationService -> UserNotificationRepository : findPage(...)
UserNotificationRepository --> NotificationService : Các trạng thái thông báo của trang
NotificationService -> UserNotificationRepository : count(uid, unreadOnly, type)
UserNotificationRepository --> NotificationService : Tổng số thông báo phù hợp
NotificationService -> UserNotificationRepository : count(uid, true, null)
UserNotificationRepository --> NotificationService : Số thông báo chưa đọc
NotificationService -> NotificationEventRepository : findAllById(ids)
NotificationEventRepository --> NotificationService : Nội dung các sự kiện thông báo
NotificationService --> NotificationController : Danh sách, tổng số và số chưa đọc
NotificationController --> UI : Danh sách, tổng số và số chưa đọc
UI -> NotificationController : unreadCount(user)
NotificationController -> NotificationService : unreadCount(userId)
NotificationService -> NotificationService : syncBroadcasts(uid)
NotificationService --> NotificationService : Đã kiểm tra thông báo hệ thống
NotificationService -> UserNotificationRepository : count(uid, true, null)
UserNotificationRepository --> NotificationService : Số thông báo chưa đọc
NotificationService --> NotificationController : Số thông báo chưa đọc
NotificationController --> UI : Số thông báo chưa đọc
UI --> U : Danh sách và số thông báo chưa đọc
U -> UI : Mở một thông báo chưa đọc
UI -> NotificationController : markRead(id, user)
NotificationController -> NotificationService : markRead(userId, id)
NotificationService -> UserNotificationRepository : markRead(...)
UserNotificationRepository --> NotificationService : Trạng thái người nhận đã cập nhật
NotificationService -> NotificationEventRepository : findById(eventId)
NotificationEventRepository --> NotificationService : Nội dung sự kiện thông báo
NotificationService --> NotificationController : Thông báo đã đọc
NotificationController --> UI : Thông báo đã đọc
UI --> U : Nội dung thông báo đã chọn
@enduml
```

**Kết quả:** Nội dung thông báo được mở, trạng thái đã đọc và số chưa đọc được cập nhật.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `NotificationsState` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng _AccountNotificationsScreenState; tiếp nhận `load()`, `action(...)`. |
| `AccountSettingsService` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng AccountSettingsService; tiếp nhận `request('/notifications', query: ...)`, `request('/notifications/{id}/read', method: 'POST')`. |
| `NotificationController` | **Control** | API backend — service1 | Đối tượng NotificationController; tiếp nhận `list(...)`, `markRead(id, user)`. |
| `NotificationService` | **Control** | Xử lý backend — service1 | Đối tượng NotificationService; tiếp nhận `list(...)`, `syncBroadcasts(uid)`, `markRead(userId, id)`. |
| `UserNotificationRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service1 | Đối tượng UserNotificationRepository; tiếp nhận `findPage(...)`, `count(uid, unreadOnly, type)`, `count(uid, true, null)`, `markRead(...)`. |
| `NotificationEventRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — service1 | Đối tượng NotificationEventRepository; tiếp nhận `findAllById(ids)`, `findById(eventId)`. |

**Mục tiêu và điều kiện trên app:** Người dùng mở chuông thông báo trên app và đọc một thông báo chưa đọc trong danh sách. Người dùng đã đăng nhập; thông báo được chọn thuộc tài khoản, đang chưa đọc và có đầy đủ nội dung.

**Kịch bản trên app:**

1. Người dùng thao tác trên Thông báo trên app: Mở Thông báo.
2. Thông báo trên app gọi phương thức `load()` của _AccountNotificationsScreenState.
3. _AccountNotificationsScreenState gọi phương thức `request('/notifications', query: ...)` của AccountSettingsService.
4. AccountSettingsService gọi phương thức `list(...)` của NotificationController.
5. NotificationController gọi phương thức `list(...)` của NotificationService.
6. NotificationService gọi phương thức nội bộ `syncBroadcasts(uid)`.
7. NotificationService trả về cho NotificationService: Đã kiểm tra thông báo hệ thống.
8. NotificationService gọi phương thức `findPage(...)` của UserNotificationRepository.
9. UserNotificationRepository trả về cho NotificationService: Các trạng thái thông báo của trang.
10. NotificationService gọi phương thức `count(uid, unreadOnly, type)` của UserNotificationRepository.
11. UserNotificationRepository trả về cho NotificationService: Tổng số thông báo phù hợp.
12. NotificationService gọi phương thức `count(uid, true, null)` của UserNotificationRepository.
13. UserNotificationRepository trả về cho NotificationService: Số thông báo chưa đọc.
14. NotificationService gọi phương thức `findAllById(ids)` của NotificationEventRepository.
15. NotificationEventRepository trả về cho NotificationService: Nội dung các sự kiện thông báo.
16. NotificationService trả về cho NotificationController: Danh sách, tổng số và số chưa đọc.
17. NotificationController trả về cho AccountSettingsService: Danh sách, tổng số và số chưa đọc.
18. AccountSettingsService trả về cho _AccountNotificationsScreenState: Danh sách, tổng số và số chưa đọc.
19. _AccountNotificationsScreenState trả về cho Thông báo trên app: Danh sách thông báo.
20. Thông báo trên app hiển thị cho người dùng: Danh sách và số thông báo chưa đọc.
21. Người dùng thao tác trên Thông báo trên app: Mở một thông báo chưa đọc.
22. Thông báo trên app gọi phương thức `action(...)` của _AccountNotificationsScreenState.
23. _AccountNotificationsScreenState gọi phương thức `request('/notifications/{id}/read', method: 'POST')` của AccountSettingsService.
24. AccountSettingsService gọi phương thức `markRead(id, user)` của NotificationController.
25. NotificationController gọi phương thức `markRead(userId, id)` của NotificationService.
26. NotificationService gọi phương thức `markRead(...)` của UserNotificationRepository.
27. UserNotificationRepository trả về cho NotificationService: Trạng thái người nhận đã cập nhật.
28. NotificationService gọi phương thức `findById(eventId)` của NotificationEventRepository.
29. NotificationEventRepository trả về cho NotificationService: Nội dung sự kiện thông báo.
30. NotificationService trả về cho NotificationController: Thông báo đã đọc.
31. NotificationController trả về cho AccountSettingsService: Thông báo đã đọc.
32. AccountSettingsService trả về cho _AccountNotificationsScreenState: Thông báo đã đọc.
33. _AccountNotificationsScreenState gọi phương thức `request('/notifications', query: ...)` của AccountSettingsService.
34. AccountSettingsService gọi phương thức `list(...)` của NotificationController.
35. NotificationController gọi phương thức `list(...)` của NotificationService.
36. NotificationService gọi phương thức nội bộ `syncBroadcasts(uid)`.
37. NotificationService trả về cho NotificationService: Đã kiểm tra thông báo hệ thống.
38. NotificationService gọi phương thức `findPage(...)` của UserNotificationRepository.
39. UserNotificationRepository trả về cho NotificationService: Các trạng thái thông báo của trang.
40. NotificationService gọi phương thức `count(uid, unreadOnly, type)` của UserNotificationRepository.
41. UserNotificationRepository trả về cho NotificationService: Tổng số thông báo phù hợp.
42. NotificationService gọi phương thức `count(uid, true, null)` của UserNotificationRepository.
43. UserNotificationRepository trả về cho NotificationService: Số thông báo chưa đọc.
44. NotificationService gọi phương thức `findAllById(ids)` của NotificationEventRepository.
45. NotificationEventRepository trả về cho NotificationService: Nội dung các sự kiện thông báo.
46. NotificationService trả về cho NotificationController: Danh sách, tổng số và số chưa đọc.
47. NotificationController trả về cho AccountSettingsService: Danh sách, tổng số và số chưa đọc.
48. AccountSettingsService trả về cho _AccountNotificationsScreenState: Danh sách, tổng số và số chưa đọc.
49. _AccountNotificationsScreenState trả về cho Thông báo trên app: Danh sách đã cập nhật.
50. Thông báo trên app hiển thị cho người dùng: Nội dung thông báo đã chọn.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Thông báo trên app
    participant NotificationsState as «control» _AccountNotificationsScreenState
    participant AccountSettingsService as «control» AccountSettingsService
    participant NotificationController as «control» NotificationController
    participant NotificationService as «control» NotificationService
    participant UserNotificationRepository as «repository» UserNotificationRepository
    participant NotificationEventRepository as «repository» NotificationEventRepository
    U->>UI: Mở Thông báo
    UI->>NotificationsState: load()
    NotificationsState->>AccountSettingsService: request('/notifications', query: ...)
    AccountSettingsService->>NotificationController: list(...)
    NotificationController->>NotificationService: list(...)
    NotificationService->>NotificationService: syncBroadcasts(uid)
    NotificationService-->>NotificationService: Đã kiểm tra thông báo hệ thống
    NotificationService->>UserNotificationRepository: findPage(...)
    UserNotificationRepository-->>NotificationService: Các trạng thái thông báo của trang
    NotificationService->>UserNotificationRepository: count(uid, unreadOnly, type)
    UserNotificationRepository-->>NotificationService: Tổng số thông báo phù hợp
    NotificationService->>UserNotificationRepository: count(uid, true, null)
    UserNotificationRepository-->>NotificationService: Số thông báo chưa đọc
    NotificationService->>NotificationEventRepository: findAllById(ids)
    NotificationEventRepository-->>NotificationService: Nội dung các sự kiện thông báo
    NotificationService-->>NotificationController: Danh sách, tổng số và số chưa đọc
    NotificationController-->>AccountSettingsService: Danh sách, tổng số và số chưa đọc
    AccountSettingsService-->>NotificationsState: Danh sách, tổng số và số chưa đọc
    NotificationsState-->>UI: Danh sách thông báo
    UI-->>U: Danh sách và số thông báo chưa đọc
    U->>UI: Mở một thông báo chưa đọc
    UI->>NotificationsState: action(...)
    NotificationsState->>AccountSettingsService: request('/notifications/{id}/read', method: 'POST')
    AccountSettingsService->>NotificationController: markRead(id, user)
    NotificationController->>NotificationService: markRead(userId, id)
    NotificationService->>UserNotificationRepository: markRead(...)
    UserNotificationRepository-->>NotificationService: Trạng thái người nhận đã cập nhật
    NotificationService->>NotificationEventRepository: findById(eventId)
    NotificationEventRepository-->>NotificationService: Nội dung sự kiện thông báo
    NotificationService-->>NotificationController: Thông báo đã đọc
    NotificationController-->>AccountSettingsService: Thông báo đã đọc
    AccountSettingsService-->>NotificationsState: Thông báo đã đọc
    NotificationsState->>AccountSettingsService: request('/notifications', query: ...)
    AccountSettingsService->>NotificationController: list(...)
    NotificationController->>NotificationService: list(...)
    NotificationService->>NotificationService: syncBroadcasts(uid)
    NotificationService-->>NotificationService: Đã kiểm tra thông báo hệ thống
    NotificationService->>UserNotificationRepository: findPage(...)
    UserNotificationRepository-->>NotificationService: Các trạng thái thông báo của trang
    NotificationService->>UserNotificationRepository: count(uid, unreadOnly, type)
    UserNotificationRepository-->>NotificationService: Tổng số thông báo phù hợp
    NotificationService->>UserNotificationRepository: count(uid, true, null)
    UserNotificationRepository-->>NotificationService: Số thông báo chưa đọc
    NotificationService->>NotificationEventRepository: findAllById(ids)
    NotificationEventRepository-->>NotificationService: Nội dung các sự kiện thông báo
    NotificationService-->>NotificationController: Danh sách, tổng số và số chưa đọc
    NotificationController-->>AccountSettingsService: Danh sách, tổng số và số chưa đọc
    AccountSettingsService-->>NotificationsState: Danh sách, tổng số và số chưa đọc
    NotificationsState-->>UI: Danh sách đã cập nhật
    UI-->>U: Nội dung thông báo đã chọn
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
actor "Người dùng trên app" as U
participant "«boundary»\nThông báo trên app" as UI
participant "«control»\n_AccountNotificationsScreenState" as NotificationsState
participant "«control»\nAccountSettingsService" as AccountSettingsService
participant "«control»\nNotificationController" as NotificationController
participant "«control»\nNotificationService" as NotificationService
participant "«repository»\nUserNotificationRepository" as UserNotificationRepository
participant "«repository»\nNotificationEventRepository" as NotificationEventRepository
U -> UI : Mở Thông báo
UI -> NotificationsState : load()
NotificationsState -> AccountSettingsService : request('/notifications', query: ...)
AccountSettingsService -> NotificationController : list(...)
NotificationController -> NotificationService : list(...)
NotificationService -> NotificationService : syncBroadcasts(uid)
NotificationService --> NotificationService : Đã kiểm tra thông báo hệ thống
NotificationService -> UserNotificationRepository : findPage(...)
UserNotificationRepository --> NotificationService : Các trạng thái thông báo của trang
NotificationService -> UserNotificationRepository : count(uid, unreadOnly, type)
UserNotificationRepository --> NotificationService : Tổng số thông báo phù hợp
NotificationService -> UserNotificationRepository : count(uid, true, null)
UserNotificationRepository --> NotificationService : Số thông báo chưa đọc
NotificationService -> NotificationEventRepository : findAllById(ids)
NotificationEventRepository --> NotificationService : Nội dung các sự kiện thông báo
NotificationService --> NotificationController : Danh sách, tổng số và số chưa đọc
NotificationController --> AccountSettingsService : Danh sách, tổng số và số chưa đọc
AccountSettingsService --> NotificationsState : Danh sách, tổng số và số chưa đọc
NotificationsState --> UI : Danh sách thông báo
UI --> U : Danh sách và số thông báo chưa đọc
U -> UI : Mở một thông báo chưa đọc
UI -> NotificationsState : action(...)
NotificationsState -> AccountSettingsService : request('/notifications/{id}/read', method: 'POST')
AccountSettingsService -> NotificationController : markRead(id, user)
NotificationController -> NotificationService : markRead(userId, id)
NotificationService -> UserNotificationRepository : markRead(...)
UserNotificationRepository --> NotificationService : Trạng thái người nhận đã cập nhật
NotificationService -> NotificationEventRepository : findById(eventId)
NotificationEventRepository --> NotificationService : Nội dung sự kiện thông báo
NotificationService --> NotificationController : Thông báo đã đọc
NotificationController --> AccountSettingsService : Thông báo đã đọc
AccountSettingsService --> NotificationsState : Thông báo đã đọc
NotificationsState -> AccountSettingsService : request('/notifications', query: ...)
AccountSettingsService -> NotificationController : list(...)
NotificationController -> NotificationService : list(...)
NotificationService -> NotificationService : syncBroadcasts(uid)
NotificationService --> NotificationService : Đã kiểm tra thông báo hệ thống
NotificationService -> UserNotificationRepository : findPage(...)
UserNotificationRepository --> NotificationService : Các trạng thái thông báo của trang
NotificationService -> UserNotificationRepository : count(uid, unreadOnly, type)
UserNotificationRepository --> NotificationService : Tổng số thông báo phù hợp
NotificationService -> UserNotificationRepository : count(uid, true, null)
UserNotificationRepository --> NotificationService : Số thông báo chưa đọc
NotificationService -> NotificationEventRepository : findAllById(ids)
NotificationEventRepository --> NotificationService : Nội dung các sự kiện thông báo
NotificationService --> NotificationController : Danh sách, tổng số và số chưa đọc
NotificationController --> AccountSettingsService : Danh sách, tổng số và số chưa đọc
AccountSettingsService --> NotificationsState : Danh sách, tổng số và số chưa đọc
NotificationsState --> UI : Danh sách đã cập nhật
UI --> U : Nội dung thông báo đã chọn
@enduml
```

**Kết quả trên app:** App đánh dấu thông báo đã đọc, tải lại danh sách và số chưa đọc, sau đó mở hộp thoại nội dung.

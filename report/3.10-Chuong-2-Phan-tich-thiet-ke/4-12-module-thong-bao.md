### 4.12. Module quản lý thông báo

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Các hình chọn kịch bản chuẩn thành công theo activity tại mục 3.12. Mỗi kịch bản giữ lời gọi phương thức và kết quả trả về, lược các xử lý nội bộ không cần thiết.

**Luồng trên web**

**Kịch bản chuẩn: Đọc một thông báo.**

**Điều kiện:** Người dùng đã đăng nhập; danh sách đã tải và thông báo chưa đọc thuộc tài khoản hiện tại.

**Các đối tượng chính:** Đọc một thông báo (web); NotificationController; NotificationService; UserNotificationRepository.

**Kịch bản:**

1. Người dùng chọn một thông báo chưa đọc.
2. Giao diện gọi `NotificationController.markRead(id, user)`.
3. NotificationController gọi `NotificationService.markRead(userId, id)` để cập nhật đã đọc và lấy nội dung.
4. Kết quả trả về giao diện để hiển thị nội dung và cập nhật trạng thái đã đọc.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Đọc một thông báo (web)
    participant NotificationController as «control» NotificationController
    participant NotificationService as «control» NotificationService
    participant UserNotificationRepository as «repository» UserNotificationRepository
    U->>UI: Mở một thông báo chưa đọc
    activate UI
    UI->>NotificationController: markRead(id, user)
    activate NotificationController
    NotificationController->>NotificationService: markRead(userId, id)
    activate NotificationService
    NotificationService->>UserNotificationRepository: markRead(...)
    activate UserNotificationRepository
    UserNotificationRepository-->>NotificationService: Thông báo sau cập nhật
    deactivate UserNotificationRepository
    NotificationService-->>NotificationController: Nội dung và trạng thái đã đọc
    deactivate NotificationService
    NotificationController-->>UI: Thông báo đã đọc
    deactivate NotificationController
    UI-->>U: Hiển thị nội dung và cập nhật số chưa đọc
    deactivate UI
```

**Hình 2.52: Biểu đồ tuần tự đọc một thông báo trên web**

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
boundary "Đọc một thông báo (web)" as UI
control "NotificationController" as NotificationController
control "NotificationService" as NotificationService
participant "«repository»\nUserNotificationRepository" as UserNotificationRepository
U -> UI : Mở một thông báo chưa đọc
activate UI
UI -> NotificationController : markRead(id, user)
activate NotificationController
NotificationController -> NotificationService : markRead(userId, id)
activate NotificationService
NotificationService -> UserNotificationRepository : markRead(...)
activate UserNotificationRepository
UserNotificationRepository --> NotificationService : Thông báo sau cập nhật
deactivate UserNotificationRepository
NotificationService --> NotificationController : Nội dung và trạng thái đã đọc
deactivate NotificationService
NotificationController --> UI : Thông báo đã đọc
deactivate NotificationController
UI --> U : Hiển thị nội dung và cập nhật số chưa đọc
deactivate UI
@enduml
```

**Kết quả:** Thông báo được mở; trạng thái đã đọc và số chưa đọc được cập nhật.

**Luồng trên ứng dụng di động**

**Kịch bản chuẩn: Đọc một thông báo.**

**Điều kiện:** Người dùng đã đăng nhập; danh sách đã tải và thông báo chưa đọc thuộc tài khoản hiện tại.

**Các đối tượng chính:** Đọc một thông báo (app); _AccountNotificationsScreenState; AccountSettingsService; NotificationController; NotificationService.

**Kịch bản:**

1. Người dùng chọn một thông báo chưa đọc.
2. Giao diện gọi _AccountNotificationsScreenState.action(...), gửi yêu cầu qua AccountSettingsService.
3. NotificationController gọi `NotificationService.markRead(userId, id)` để cập nhật đã đọc và lấy nội dung.
4. App tải lại danh sách và số chưa đọc, sau đó hiển thị nội dung thông báo.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Đọc một thông báo (app)
    participant NotificationsState as «control» _AccountNotificationsScreenState
    participant AccountSettingsService as «control» AccountSettingsService
    participant NotificationController as «control» NotificationController
    participant NotificationService as «control» NotificationService
    U->>UI: Mở một thông báo chưa đọc
    activate UI
    UI->>NotificationsState: action(...)
    activate NotificationsState
    NotificationsState->>AccountSettingsService: request('/notifications/{id}/read', method: 'POST')
    activate AccountSettingsService
    AccountSettingsService->>NotificationController: markRead(id, user)
    activate NotificationController
    NotificationController->>NotificationService: markRead(userId, id)
    activate NotificationService
    NotificationService-->>NotificationController: Nội dung và trạng thái đã đọc
    deactivate NotificationService
    NotificationController-->>AccountSettingsService: Thông báo đã đọc
    deactivate NotificationController
    AccountSettingsService-->>NotificationsState: Thông báo đã đọc
    deactivate AccountSettingsService
    NotificationsState->>AccountSettingsService: request('/notifications', query: ...)
    activate AccountSettingsService
    AccountSettingsService-->>NotificationsState: Danh sách và số chưa đọc mới
    deactivate AccountSettingsService
    NotificationsState-->>UI: Hoàn tất
    deactivate NotificationsState
    UI-->>U: Hiển thị nội dung và cập nhật số chưa đọc
    deactivate UI
```

**Hình 2.53: Biểu đồ tuần tự đọc một thông báo trên ứng dụng di động**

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
boundary "Đọc một thông báo (app)" as UI
control "_AccountNotificationsScreenState" as NotificationsState
control "AccountSettingsService" as AccountSettingsService
control "NotificationController" as NotificationController
control "NotificationService" as NotificationService
U -> UI : Mở một thông báo chưa đọc
activate UI
UI -> NotificationsState : action(...)
activate NotificationsState
NotificationsState -> AccountSettingsService : request('/notifications/{id}/read', method: 'POST')
activate AccountSettingsService
AccountSettingsService -> NotificationController : markRead(id, user)
activate NotificationController
NotificationController -> NotificationService : markRead(userId, id)
activate NotificationService
NotificationService --> NotificationController : Nội dung và trạng thái đã đọc
deactivate NotificationService
NotificationController --> AccountSettingsService : Thông báo đã đọc
deactivate NotificationController
AccountSettingsService --> NotificationsState : Thông báo đã đọc
deactivate AccountSettingsService
NotificationsState -> AccountSettingsService : request('/notifications', query: ...)
activate AccountSettingsService
AccountSettingsService --> NotificationsState : Danh sách và số chưa đọc mới
deactivate AccountSettingsService
NotificationsState --> UI : Hoàn tất
deactivate NotificationsState
UI --> U : Hiển thị nội dung và cập nhật số chưa đọc
deactivate UI
@enduml
```

**Kết quả:** Thông báo được mở; trạng thái đã đọc và số chưa đọc được cập nhật.

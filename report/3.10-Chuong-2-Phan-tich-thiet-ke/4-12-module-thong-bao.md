### 4.12. Module quản lý thông báo

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.12 cùng biểu đồ hoạt động tại mục 3.12. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.12.

**Phạm vi đối chiếu với use case:** Hình mô tả luồng web xem danh sách và thay đổi trạng thái thông báo của mục 2.12. Cài đặt và gửi thông báo hệ thống là các tương tác khác của web; không gộp nhánh thiết bị mobile vào hình này.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện danh sách thông báo, số chưa đọc và các thao tác đọc/ẩn trên web. |
| C | **Control** | Tầng API của `service1` | `NotificationController`: danh sách, trạng thái, cài đặt thông báo và đăng ký thiết bị. |
| S | **Control** | Nghiệp vụ service1 | NotificationService, phối hợp các dịch vụ thông báo theo thao tác web. |
| D | **Lifeline thường** | Repository và MongoDB weather_db | NotificationEventRepository, UserNotificationRepository và các repository liên quan đến thông báo. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng đã đăng nhập đọc và cập nhật thông báo của chính mình trên web; các thao tác kiểm tra tài khoản từ JWT.

**Kịch bản trên web:**

1. Người dùng mở chức năng Thông báo trên giao diện thông báo.
2. Giao diện thông báo gọi các hàm "`NotificationController.list(...)`", "`NotificationController.unreadCount(user)`" để lấy danh sách và số chưa đọc kèm JWT.
3. Bộ điều khiển gọi các hàm "`NotificationService.list(...)`", "`NotificationService.unreadCount(userId)`" để tra cứu thông báo theo người dùng.
4. Dịch vụ xử lý gọi các hàm "`UserNotificationRepository.findPage(...)`", "`NotificationEventRepository.findAllById(ids)`", "`UserNotificationRepository.count(...)`" để đọc thông báo và trạng thái người nhận.
5. Kho dữ liệu trả danh sách thông báo và số chưa đọc cho dịch vụ xử lý.
6. Dịch vụ xử lý trả kết quả thông báo cho NotificationController.
7. NotificationController trả dữ liệu hiển thị về giao diện thông báo.
8. Giao diện thông báo hiển thị danh sách thông báo cho người dùng.
9. Người dùng chọn đọc, đánh dấu hoặc ẩn thông báo trên giao diện thông báo.
10. Giao diện thông báo gọi các hàm "`NotificationController.markRead(id, user)`" hoặc "`NotificationController.markAllRead(user)`" hoặc "`NotificationController.delete(id, user)`" để cập nhật trạng thái thông báo.
11. Bộ điều khiển gọi các hàm "`NotificationService.markRead(userId, id)`" hoặc "`NotificationService.markAllRead(userId)`" hoặc "`NotificationService.delete(userId, id)`" để kiểm tra quyền và xử lý cập nhật.
12. Nếu thông báo không thuộc tài khoản hoặc không tồn tại, dịch vụ xử lý thông báo từ chối cập nhật cho NotificationController.
13. NotificationController trả thông báo lỗi về giao diện thông báo.
14. Nếu thông báo hợp lệ, dịch vụ xử lý gọi các hàm "`UserNotificationRepository.markRead(...)`" hoặc "`UserNotificationRepository.markAllRead(...)`" hoặc "`UserNotificationRepository.softDelete(...)`" để cập nhật bản ghi người nhận.
15. Kho dữ liệu trả trạng thái mới cho dịch vụ xử lý.
16. Dịch vụ xử lý trả kết quả cập nhật cho NotificationController.
17. NotificationController trả danh sách và số chưa đọc đã cập nhật về giao diện thông báo.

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
    U->>UI: Đọc, đánh dấu hoặc ẩn thông báo
    UI->>C: NotificationController.markRead(id, user) / NotificationController.markAllRead(user) / NotificationController.delete(id, user)
    C->>S: NotificationService.markRead(userId, id) / NotificationService.markAllRead(userId) / NotificationService.delete(userId, id)
    alt Không thuộc tài khoản hoặc không tồn tại
        S-->>C: Từ chối cập nhật
        C-->>UI: Thông báo lỗi
    else Thông báo hợp lệ
        S->>D: UserNotificationRepository.markRead(...) / UserNotificationRepository.markAllRead(...) / UserNotificationRepository.softDelete(...)
        D-->>S: Trạng thái mới
        S-->>C: Kết quả cập nhật
        C-->>UI: Cập nhật danh sách và số chưa đọc
    end
```

**Hình 31a: Biểu đồ tuần tự module quản lý thông báo trên web**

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
U -> UI : Đọc, đánh dấu hoặc ẩn thông báo
UI -> C : NotificationController.markRead(id, user) /\nNotificationController.markAllRead(user) /\nNotificationController.delete(id, user)
C -> S : NotificationService.markRead(userId, id) /\nNotificationService.markAllRead(userId) /\nNotificationService.delete(userId, id)
alt Không thuộc tài khoản hoặc không tồn tại
    S --> C : Từ chối cập nhật
    C --> UI : Thông báo lỗi
else Thông báo hợp lệ
    S -> D : UserNotificationRepository.markRead(...) /\nUserNotificationRepository.markAllRead(...) /\nUserNotificationRepository.softDelete(...)
    activate D
    D --> S : Trạng thái mới
    deactivate D
    S --> C : Kết quả cập nhật
    C --> UI : Cập nhật danh sách và số chưa đọc
end
@enduml
```

**Kết quả:** Trạng thái đọc và ẩn được lưu theo người nhận; biểu đồ này mô tả tương tác trên web.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `AccountNotificationsScreen`, `AccountSettingsScreen`: Thông báo và cài đặt thông báo trên app. |
| M | **Control** | Xử lý và giao tiếp API phía app | Trạng thái màn hình và `AccountSettingsService`. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | API service1 | NotificationController: danh sách, trạng thái và cài đặt. |
| S | **Control** | Nghiệp vụ service1 | NotificationService và NotificationSettingsService: kiểm tra người nhận và lưu cài đặt. |
| D | **Lifeline thường** | Repository và MongoDB weather_db | NotificationEventRepository, UserNotificationRepository và NotificationSettingRepository. |

**Mục tiêu và điều kiện trên app:** Người dùng đã đăng nhập vào app xem thông báo của tài khoản và thay đổi cài đặt. Kịch bản không bao gồm đăng ký thiết bị hoặc nhận FCM vì mã app hiện chưa tích hợp các luồng đó.

**Kịch bản trên app:**

1. Người dùng mở chuông từ Tài khoản trên giao diện thông báo và cài đặt trên app.
2. Giao diện thông báo trên app gọi hàm "`_AccountNotificationsScreenState.load()`" để tải thông báo.
3. Bộ xử lý thông báo trên app gọi hàm "`NotificationController.list(...)`" để lấy thông báo theo trạng thái, loại và trang.
4. Bộ điều khiển gọi hàm "`NotificationService.list(...)`" để lấy thông báo của người dùng từ JWT.
5. Dịch vụ xử lý gọi các hàm "`UserNotificationRepository.findPage(...)`", "`UserNotificationRepository.count(...)`" để đọc thông báo người nhận và số chưa đọc.
6. Dịch vụ thông báo và cài đặt thông báo trả kết quả cho bộ điều khiển "`NotificationController`".
7. Bộ điều khiển "`NotificationController`" trả trang thông báo hoặc lỗi cho bộ xử lý thông báo trên app.
8. Bộ xử lý thông báo trên app trả danh sách, số chưa đọc, trạng thái trống hoặc lỗi cho giao diện thông báo và cài đặt trên app.
9. Nếu lọc, làm mới hoặc tải thêm, người dùng đổi bộ lọc / kéo làm mới / tải thêm trên giao diện thông báo và cài đặt trên app.
10. Giao diện thông báo trên app gọi hàm "`_AccountNotificationsScreenState.load(more: more)`" để tải trang theo lựa chọn.
11. Bộ xử lý thông báo trên app gọi hàm "`NotificationController.list(...)`" để lấy trang thông báo theo lựa chọn.
12. Bộ điều khiển "`NotificationController`" trả kết quả mới cho bộ xử lý thông báo trên app.
13. Bộ xử lý thông báo trên app trả phản hồi để giao diện thông báo và cài đặt trên app thay hoặc nối danh sách khi tải thành công.
14. Nếu mở một thông báo, người dùng chạm thông báo trên giao diện thông báo và cài đặt trên app.
15. Nếu thông báo chưa đọc, giao diện thông báo trên app gọi hàm "`_AccountNotificationsScreenState.action(...)`" để yêu cầu đánh dấu đã đọc.
16. Bộ xử lý thông báo trên app gọi hàm "`NotificationController.markRead(id, user)`" để đánh dấu thông báo đã đọc.
17. Bộ điều khiển gọi hàm "`NotificationService.markRead(userId, id)`" để kiểm tra người nhận và cập nhật.
18. Dịch vụ xử lý gọi hàm "`UserNotificationRepository.markRead(...)`" để ghi trạng thái nếu hợp lệ.
19. Dịch vụ thông báo và cài đặt thông báo trả kết quả cho bộ điều khiển "`NotificationController`".
20. Bộ điều khiển "`NotificationController`" thông báo thành công hoặc lỗi cho bộ xử lý thông báo trên app.
21. Nếu cập nhật thành công, bộ xử lý thông báo trên app gọi hàm "`NotificationController.list(...)`" để tải lại danh sách và số chưa đọc.
22. Bộ điều khiển "`NotificationController`" trả kết quả cho bộ xử lý thông báo trên app.
23. Bộ xử lý thông báo trên app trả phản hồi để giao diện thông báo và cài đặt trên app cập nhật danh sách.
24. Nếu mở một thông báo, giao diện thông báo và cài đặt trên app mở hộp thoại nội dung từ mục đã chọn.
25. Nếu đọc tất cả hoặc xóa mục khỏi danh sách cá nhân, người dùng chọn thao tác trên giao diện thông báo và cài đặt trên app.
26. Giao diện thông báo trên app gọi hàm "`_AccountNotificationsScreenState.action(...)`" để yêu cầu cập nhật.
27. Bộ xử lý thông báo trên app gọi các hàm "`NotificationController.markAllRead(user)`" hoặc "`NotificationController.delete(id, user)`" để đánh dấu tất cả đã đọc hoặc xóa thông báo khỏi danh sách cá nhân.
28. Bộ điều khiển gọi các hàm "`NotificationService.markAllRead(userId)`" hoặc "`NotificationService.delete(userId, id)`" để kiểm tra và cập nhật theo tài khoản.
29. Dịch vụ xử lý gọi các hàm "`UserNotificationRepository.markAllRead(...)`" hoặc "`UserNotificationRepository.softDelete(...)`" để lưu trạng thái người nhận nếu hợp lệ.
30. Dịch vụ thông báo và cài đặt thông báo trả kết quả cho bộ điều khiển "`NotificationController`".
31. Bộ điều khiển "`NotificationController`" thông báo thành công hoặc lỗi cho bộ xử lý thông báo trên app.
32. Bộ xử lý thông báo trên app trả phản hồi để giao diện thông báo và cài đặt trên app thành công thì tải lại, lỗi thì báo thao tác thất bại.
33. Nếu chỉnh cài đặt, người dùng mở Cài đặt thông báo trên giao diện thông báo và cài đặt trên app.
34. Giao diện thông báo trên app gọi hàm "`_AccountSettingsScreenState.load()`" để tải cài đặt đang có.
35. Bộ xử lý thông báo trên app gọi hàm "`NotificationController.settings(user)`" để lấy cài đặt thông báo.
36. Bộ điều khiển "`NotificationController`" trả cài đặt hoặc lỗi cho bộ xử lý thông báo trên app.
37. Bộ xử lý thông báo trên app trả phản hồi để giao diện thông báo và cài đặt trên app hiển thị cài đặt.
38. Người dùng thay lựa chọn và Lưu trên giao diện thông báo và cài đặt trên app.
39. Giao diện thông báo trên app gọi hàm "`_AccountSettingsScreenState.save()`" để kiểm tra cài đặt phía app.
40. Nếu giờ yên lặng không hợp lệ, bộ xử lý thông báo trên app trả phản hồi để giao diện thông báo và cài đặt trên app báo lỗi, không gửi cập nhật.
41. Nếu đủ điều kiện gửi, bộ xử lý thông báo trên app gọi hàm "`NotificationController.saveSettings(request, user)`" để lưu cài đặt thông báo.
42. Bộ điều khiển gọi hàm "`NotificationSettingsService.save(userId, request)`" để kiểm tra và lưu cài đặt.
43. Dịch vụ xử lý gọi các hàm "`UserPreferenceRepository.setNotifications(...)`", "`NotificationSettingRepository.upsertGeneral(...)`" để cập nhật notification_settings nếu hợp lệ.
44. Dịch vụ thông báo và cài đặt thông báo thông báo thành công hoặc lỗi cho bộ điều khiển "`NotificationController`".
45. Bộ điều khiển "`NotificationController`" trả kết quả cho bộ xử lý thông báo trên app.
46. Bộ xử lý thông báo trên app trả phản hồi để giao diện thông báo và cài đặt trên app thành công thì quay lại, lỗi thì giữ cài đặt để sửa.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Thông báo / cài đặt trên app
    participant M as «control» Trạng thái màn hình / AccountSettingsService
    participant C as «control» NotificationController
    participant S as «control» NotificationService / NotificationSettingsService
    participant D as Repository thông báo / weather_db
    U->>UI: Mở chuông từ Tài khoản
    UI->>M: _AccountNotificationsScreenState.load()
    M->>C: NotificationController.list(...)
    C->>S: NotificationService.list(...)
    S->>D: UserNotificationRepository.findPage(...)#59; UserNotificationRepository.count(...)
    S-->>C: Kết quả
    C-->>M: Trang thông báo hoặc lỗi
    M-->>UI: Danh sách, số chưa đọc, trạng thái trống hoặc lỗi
    opt Lọc, làm mới hoặc tải thêm
        U->>UI: Đổi bộ lọc / kéo làm mới / tải thêm
        UI->>M: _AccountNotificationsScreenState.load(more: more)
        M->>C: NotificationController.list(...)
        C-->>M: Kết quả mới
        M-->>UI: Thay hoặc nối danh sách khi tải thành công
    end
    opt Mở một thông báo
        U->>UI: Chạm thông báo
        opt Thông báo chưa đọc
            UI->>M: _AccountNotificationsScreenState.action(...)
            M->>C: NotificationController.markRead(id, user)
            C->>S: NotificationService.markRead(userId, id)
            S->>D: UserNotificationRepository.markRead(...)
            S-->>C: Kết quả
            C-->>M: Thành công hoặc lỗi
            opt Cập nhật thành công
                M->>C: NotificationController.list(...)
                C-->>M: Kết quả
                M-->>UI: Cập nhật danh sách
            end
        end
        UI-->>U: Mở hộp thoại nội dung từ mục đã chọn
    end
    opt Đọc tất cả hoặc xóa mục khỏi danh sách cá nhân
        U->>UI: Chọn thao tác
        UI->>M: _AccountNotificationsScreenState.action(...)
        M->>C: NotificationController.markAllRead(user) / NotificationController.delete(id, user)
        C->>S: NotificationService.markAllRead(userId) / NotificationService.delete(userId, id)
        S->>D: UserNotificationRepository.markAllRead(...) / UserNotificationRepository.softDelete(...)
        S-->>C: Kết quả
        C-->>M: Thành công hoặc lỗi
        M-->>UI: Thành công thì tải lại, lỗi thì báo thao tác thất bại
    end
    opt Chỉnh cài đặt
        U->>UI: Mở Cài đặt thông báo
        UI->>M: _AccountSettingsScreenState.load()
        M->>C: NotificationController.settings(user)
        C-->>M: Cài đặt hoặc lỗi
        M-->>UI: Hiển thị cài đặt
        U->>UI: Thay lựa chọn và Lưu
        UI->>M: _AccountSettingsScreenState.save()
        alt Giờ yên lặng không hợp lệ
            M-->>UI: Báo lỗi, không gửi cập nhật
        else Đủ điều kiện gửi
            M->>C: NotificationController.saveSettings(request, user)
            C->>S: NotificationSettingsService.save(userId, request)
            S->>D: UserPreferenceRepository.setNotifications(...)#59; NotificationSettingRepository.upsertGeneral(...)
            S-->>C: Thành công hoặc lỗi
            C-->>M: Kết quả
            M-->>UI: Thành công thì quay lại, lỗi thì giữ cài đặt để sửa
        end
    end
```

**Hình 31b: Biểu đồ tuần tự quản lý thông báo trên ứng dụng di động**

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
participant "«boundary»\nThông báo / cài đặt trên\napp" as UI
participant "«control»\nTrạng thái màn hình /\nAccountSettingsService" as M
participant "«control»\nNotificationController" as C
participant "«control»\nNotificationService /\nNotificationSettingsService" as S
participant "Repository thông báo /\nweather_db" as D
U -> UI : Mở chuông từ Tài khoản
UI -> M : _AccountNotificationsScreenState.load()
M -> C : NotificationController.list(...)
C -> S : NotificationService.list(...)
S -> D : UserNotificationRepository.findPage(...);\nUserNotificationRepository.count(...)
S --> C : Kết quả
C --> M : Trang thông báo hoặc lỗi
M --> UI : Danh sách, số chưa đọc, trạng thái trống\nhoặc lỗi
opt Lọc, làm mới hoặc tải thêm
    U -> UI : Đổi bộ lọc / kéo làm mới / tải thêm
    UI -> M : _AccountNotificationsScreenState.load(more: more)
    M -> C : NotificationController.list(...)
    activate C
    C --> M : Kết quả mới
    deactivate C
    M --> UI : Thay hoặc nối danh sách khi tải thành công
end
opt Mở một thông báo
    U -> UI : Chạm thông báo
    opt Thông báo chưa đọc
        UI -> M : _AccountNotificationsScreenState.action(...)
        M -> C : NotificationController.markRead(id, user)
        C -> S : NotificationService.markRead(userId, id)
        S -> D : UserNotificationRepository.markRead(...)
        S --> C : Kết quả
        C --> M : Thành công hoặc lỗi
        opt Cập nhật thành công
            M -> C : NotificationController.list(...)
            activate C
            C --> M : Kết quả
            deactivate C
            M --> UI : Cập nhật danh sách
        end
    end
    UI --> U : Mở hộp thoại nội dung từ mục đã chọn
end
opt Đọc tất cả hoặc xóa mục khỏi danh sách cá nhân
    U -> UI : Chọn thao tác
    UI -> M : _AccountNotificationsScreenState.action(...)
    M -> C : NotificationController.markAllRead(user) /\nNotificationController.delete(id, user)
    C -> S : NotificationService.markAllRead(userId) /\nNotificationService.delete(userId, id)
    S -> D : UserNotificationRepository.markAllRead(...) /\nUserNotificationRepository.softDelete(...)
    S --> C : Kết quả
    C --> M : Thành công hoặc lỗi
    M --> UI : Thành công thì tải lại, lỗi thì báo thao\ntác thất bại
end
opt Chỉnh cài đặt
    U -> UI : Mở Cài đặt thông báo
    UI -> M : _AccountSettingsScreenState.load()
    M -> C : NotificationController.settings(user)
    activate C
    C --> M : Cài đặt hoặc lỗi
    deactivate C
    M --> UI : Hiển thị cài đặt
    U -> UI : Thay lựa chọn và Lưu
    UI -> M : _AccountSettingsScreenState.save()
    alt Giờ yên lặng không hợp lệ
        M --> UI : Báo lỗi, không gửi cập nhật
    else Đủ điều kiện gửi
        M -> C : NotificationController.saveSettings(request, user)
        C -> S : NotificationSettingsService.save(userId, request)
        S -> D : UserPreferenceRepository.setNotifications(...);\nNotificationSettingRepository.upsertGeneral(...)
        S --> C : Thành công hoặc lỗi
        C --> M : Kết quả
        M --> UI : Thành công thì quay lại, lỗi thì giữ cài\nđặt để sửa
    end
end
@enduml
```

**Kết quả trên app:** App quản lý thông báo qua API danh sách và cài đặt. Việc Firebase đã được khởi tạo không đồng nghĩa app đã có đường nhận FCM.

### 4.12. Module quản lý thông báo

Kịch bản này làm rõ tương tác của chức năng tại mục 2.12.

**Phạm vi đối chiếu với use case:** Hình mô tả xem, thay đổi trạng thái thông báo và luồng đăng ký thiết bị/gửi đẩy tại mục 2.12. Cài đặt nhận thông báo và thao tác quản trị gửi thông báo hệ thống vẫn tuân theo mục 2.12, không được vẽ thành chuỗi gọi API riêng. Không coi đăng ký thiết bị là điều kiện để xem danh sách thông báo.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Giao diện thông báo: danh sách, số chưa đọc và thao tác đọc, đánh dấu hoặc ẩn thông báo. Ở các nhánh đăng ký thiết bị, nhận thông báo đẩy và hủy đăng ký trước khi đăng xuất, UI đại diện cho ứng dụng di động. |
| C | **Control** | Tầng API của `service1` | `NotificationController`: danh sách, trạng thái, cài đặt thông báo và đăng ký thiết bị. |
| S | **Control** | Tầng nghiệp vụ của `service1` | Nhóm `NotificationService`, `NotificationSettingsService`, `DeviceService`, `NotificationDispatchService`, `NotificationBroadcastService`, `PushNotificationService`; `FcmClient` đảm nhiệm HTTP tới FCM. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `service1` và MongoDB `weather_db` | `NotificationEventRepository` → `notification_events`; `UserNotificationRepository` → `user_notifications`; `NotificationSettingRepository` → `notification_settings`; `UserDeviceRepository` → `user_devices`; `UserPreferenceRepository` → `user_preferences`. |
| J | **Control** — đối tượng nghiệp vụ gộp | Nghiệp vụ hoặc tác vụ phát sinh thông báo bên trong backend | Tên gộp cho bên tạo sự kiện/cảnh báo hoặc yêu cầu gửi thông báo hệ thống, chuyển tới dịch vụ phân phối. Không có lớp bắt buộc tên “J”. |
| FCM | **Lifeline thường**, ghi `«service»` | Dịch vụ ngoài hệ thống: Firebase Cloud Messaging | Nhận nội dung gửi qua `FcmClient` và chuyển tới SDK/ứng dụng trên thiết bị. Kho thiết bị trong MongoDB không phải chính dịch vụ FCM. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Đọc và cập nhật trạng thái thông báo, đồng thời hỗ trợ đăng ký thiết bị nhận thông báo đẩy. JWT hợp lệ; chỉ thao tác thông báo của mình. Nhận đẩy cần thiết bị đã đăng ký, quyền nhận thông báo và FCM được cấu hình.

**Kịch bản:**

1. Người dùng mở chức năng Thông báo trên giao diện thông báo.
2. Giao diện thông báo gửi yêu cầu lấy danh sách thông báo và số chưa đọc kèm JWT đến NotificationController.
3. NotificationController yêu cầu dịch vụ xử lý tra cứu thông báo theo người dùng.
4. Dịch vụ xử lý yêu cầu kho dữ liệu đọc thông báo và trạng thái người nhận.
5. Kho dữ liệu trả danh sách thông báo và số chưa đọc cho dịch vụ xử lý.
6. Dịch vụ xử lý trả kết quả thông báo cho NotificationController.
7. NotificationController trả dữ liệu hiển thị về giao diện thông báo.
8. Giao diện thông báo hiển thị danh sách thông báo cho người dùng.
9. Người dùng chọn đọc, đánh dấu hoặc ẩn thông báo trên giao diện thông báo.
10. Giao diện thông báo gửi yêu cầu cập nhật trạng thái thông báo đến NotificationController.
11. NotificationController yêu cầu dịch vụ xử lý kiểm tra quyền và xử lý cập nhật.
12. Nếu thông báo không thuộc tài khoản hoặc không tồn tại, dịch vụ xử lý thông báo từ chối cập nhật cho NotificationController.
13. NotificationController trả thông báo lỗi về giao diện thông báo.
14. Nếu thông báo hợp lệ, dịch vụ xử lý yêu cầu kho dữ liệu cập nhật bản ghi người nhận.
15. Kho dữ liệu trả trạng thái mới cho dịch vụ xử lý.
16. Dịch vụ xử lý trả kết quả cập nhật cho NotificationController.
17. NotificationController trả danh sách và số chưa đọc đã cập nhật về giao diện thông báo.
18. Khi đăng ký thiết bị nhận thông báo đẩy, ứng dụng di động gửi token thiết bị, nền tảng và ngôn ngữ đến NotificationController.
19. NotificationController yêu cầu dịch vụ xử lý gắn thiết bị với tài khoản trong JWT.
20. Dịch vụ xử lý yêu cầu kho dữ liệu lưu hoặc cập nhật UserDevice.
21. Dịch vụ xử lý trả kết quả đăng ký cho NotificationController.
22. NotificationController thông báo thiết bị đã đăng ký về ứng dụng di động.
23. Khi có thông báo mới từ nghiệp vụ, thành phần nghiệp vụ yêu cầu dịch vụ xử lý phân phối thông báo.
24. Dịch vụ xử lý yêu cầu kho dữ liệu lưu sự kiện và thông báo của người nhận.
25. Nếu FCM khả dụng và có thiết bị phù hợp, dịch vụ xử lý gửi yêu cầu đẩy đến Firebase Cloud Messaging qua tác vụ nền.
26. Firebase Cloud Messaging chuyển thông báo đến ứng dụng trên thiết bị khi gửi thành công.
27. Ứng dụng hiển thị thông báo cho người dùng theo quyền thông báo của thiết bị.
28. Khi chuẩn bị đăng xuất, ứng dụng di động gửi yêu cầu hủy đăng ký token thiết bị đến NotificationController.
29. NotificationController yêu cầu dịch vụ xử lý xóa đăng ký thuộc tài khoản.
30. Dịch vụ xử lý yêu cầu kho dữ liệu bỏ liên kết thiết bị nhận thông báo đẩy.
31. Dịch vụ xử lý trả kết quả hủy cho NotificationController.
32. NotificationController trả phản hồi cho phép ứng dụng di động tiếp tục quá trình đăng xuất.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện thông báo / ứng dụng di động
    participant C as «control» NotificationController
    participant S as «control» Dịch vụ thông báo / thiết bị / gửi đẩy
    participant D as Repository / weather_db (Lifeline gộp)
    participant J as «control» Nghiệp vụ phát sinh thông báo
    participant FCM as «service» Firebase Cloud Messaging
    U->>UI: Mở Thông báo
    UI->>C: Lấy danh sách và số chưa đọc kèm JWT
    C->>S: Tra cứu thông báo theo người dùng
    S->>D: Đọc thông báo và trạng thái người nhận
    D-->>S: Danh sách và số chưa đọc
    S-->>C: Kết quả thông báo
    C-->>UI: Dữ liệu hiển thị
    UI-->>U: Danh sách thông báo
    U->>UI: Đọc, đánh dấu hoặc ẩn thông báo
    UI->>C: Cập nhật trạng thái thông báo
    C->>S: Kiểm tra quyền và xử lý cập nhật
    alt Không thuộc tài khoản hoặc không tồn tại
        S-->>C: Từ chối cập nhật
        C-->>UI: Thông báo lỗi
    else Thông báo hợp lệ
        S->>D: Cập nhật bản ghi người nhận
        D-->>S: Trạng thái mới
        S-->>C: Kết quả cập nhật
        C-->>UI: Cập nhật danh sách và số chưa đọc
    end
    opt Ứng dụng đăng ký thiết bị nhận đẩy
        UI->>C: Đăng ký token, nền tảng và ngôn ngữ
        C->>S: Gắn thiết bị với tài khoản trong JWT
        S->>D: Lưu hoặc cập nhật UserDevice
        S-->>C: Kết quả đăng ký
        C-->>UI: Thiết bị đã đăng ký
    end
    opt Có thông báo mới từ nghiệp vụ
        J->>S: Phân phối thông báo mới
        S->>D: Lưu sự kiện và thông báo người nhận
        opt FCM khả dụng và có thiết bị phù hợp
            S-)FCM: Gửi đẩy qua tác vụ nền
            FCM-->>UI: Chuyển thông báo tới thiết bị khi gửi thành công
            UI-->>U: Hiển thị thông báo theo quyền thiết bị
        end
    end
    opt Ứng dụng chuẩn bị đăng xuất
        UI->>C: Hủy đăng ký token thiết bị
        C->>S: Xóa đăng ký thuộc tài khoản
        S->>D: Bỏ liên kết thiết bị nhận đẩy
        S-->>C: Kết quả hủy
        C-->>UI: Cho tiếp tục luồng đăng xuất
    end
```

**Hình 31: Biểu đồ tuần tự module quản lý thông báo**

**Kết quả:** Trạng thái đọc/ẩn theo người nhận; đăng ký thiết bị và gửi đẩy được tách khỏi thao tác đọc danh sách.

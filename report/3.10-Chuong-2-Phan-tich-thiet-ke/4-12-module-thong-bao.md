### 4.12. Module quản lý thông báo

Kịch bản này làm rõ tương tác của chức năng tại mục 2.12.

**Phạm vi đối chiếu với use case:** Hình mô tả xem, thay đổi trạng thái thông báo và luồng đăng ký thiết bị/gửi đẩy tại mục 2.12. Cài đặt nhận thông báo và thao tác quản trị gửi thông báo hệ thống vẫn tuân theo mục 2.12, không được vẽ thành chuỗi gọi API riêng. Không coi đăng ký thiết bị là điều kiện để xem danh sách thông báo.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. Với nhánh thiết bị/FCM, UI còn biểu diễn ứng dụng di động. |
| C | **Control** | Tầng API của `service1` | `NotificationController`: danh sách, trạng thái, cài đặt thông báo và đăng ký thiết bị. |
| S | **Control** | Tầng nghiệp vụ của `service1` | Nhóm `NotificationService`, `NotificationSettingsService`, `DeviceService`, `NotificationDispatchService`, `NotificationBroadcastService`, `PushNotificationService`; `FcmClient` đảm nhiệm HTTP tới FCM. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `service1` và MongoDB `weather_db` | `NotificationEventRepository` → `notification_events`; `UserNotificationRepository` → `user_notifications`; `NotificationSettingRepository` → `notification_settings`; `UserDeviceRepository` → `user_devices`; `UserPreferenceRepository` → `user_preferences`. |
| J | **Control** — đối tượng nghiệp vụ gộp | Nghiệp vụ hoặc tác vụ phát sinh thông báo bên trong backend | Tên gộp cho bên tạo sự kiện/cảnh báo hoặc yêu cầu gửi thông báo hệ thống, chuyển tới dịch vụ phân phối. Không có lớp bắt buộc tên “J”. |
| FCM | **Lifeline thường**, ghi `«service»` | Dịch vụ ngoài hệ thống: Firebase Cloud Messaging | Nhận nội dung gửi qua `FcmClient` và chuyển tới SDK/ứng dụng trên thiết bị. Kho thiết bị trong MongoDB không phải chính dịch vụ FCM. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Đọc và cập nhật trạng thái thông báo, đồng thời hỗ trợ đăng ký thiết bị nhận thông báo đẩy. JWT hợp lệ; chỉ thao tác thông báo của mình. Nhận đẩy cần thiết bị đã đăng ký, quyền nhận thông báo và FCM được cấu hình.

**Kịch bản tương tác chính:**

1. Người dùng đã đăng nhập chọn biểu tượng chuông hoặc mở chức năng **Thông báo**.
2. Hệ thống hiển thị số thông báo chưa đọc và danh sách thông báo của tài khoản.
3. Người dùng chọn bộ lọc và mở một thông báo cần xem.
4. Hệ thống trả về nội dung thông báo và cập nhật trạng thái đã đọc theo thao tác của người dùng.
5. Người dùng chọn đánh dấu tất cả đã đọc hoặc ẩn một thông báo khỏi danh sách cá nhân.
6. Hệ thống kiểm tra quyền, cập nhật trạng thái và trả về danh sách cùng số chưa đọc mới.
7. Người dùng mở **Cài đặt thông báo**, thay đổi lựa chọn và chọn **Lưu**.
8. Hệ thống kiểm tra cài đặt, lưu giá trị hợp lệ và thông báo cập nhật thành công.

**Luồng thay thế và ngoại lệ:**

1. Người dùng truy cập thông báo không thuộc tài khoản hoặc không còn tồn tại. Hệ thống từ chối xem hoặc cập nhật và thông báo lý do.
2. Người dùng cấp quyền nhận thông báo trên ứng dụng di động. Hệ thống tiếp nhận đăng ký thiết bị; khi có thông báo mới và dịch vụ gửi đẩy khả dụng, hệ thống gửi thông báo tới thiết bị đã đăng ký.
3. Người dùng đăng xuất khỏi ứng dụng di động. Ứng dụng yêu cầu hệ thống hủy đăng ký thiết bị trước khi hoàn tất đăng xuất.
4. Quản trị viên mở phần gửi thông báo hệ thống, nhập nội dung và xác nhận. Hệ thống kiểm tra quyền, ghi nhận thông báo hợp lệ và thực hiện phân phối.
5. Hệ thống không gửi được thông báo đẩy hoặc thiết bị chưa cho phép nhận. Hệ thống không coi việc gửi đẩy thất bại là xóa thông báo; người dùng vẫn có thể xem danh sách khi truy cập hợp lệ.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện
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

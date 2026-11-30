### 3.12. Module quản lý thông báo

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Thông báo trên web"]
      U2["Lọc và mở thông báo"]
      U3["Đánh dấu đã đọc hoặc ẩn thông báo"]
      U4["Mở Cài đặt thông báo và chọn Lưu"]
      U5["Sửa cài đặt được báo lỗi"]
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
      direction TB
      S1["Hiển thị số chưa đọc và danh sách thông báo"]
      S2["Hiển thị nội dung và cập nhật trạng thái đã đọc"]
      S3["Cập nhật danh sách cá nhân"]
      S4{"Cài đặt hợp lệ?"}
      S5["Thông báo lỗi và giữ cài đặt cũ"]
      S6["Lưu cài đặt và thông báo thành công"]
    end
    U0 --> U1 --> S1 --> U2 --> S2 --> U3 --> S3 --> U4 --> S4
    S4 -- Không --> S5 --> U5 --> U4
    S4 -- Có --> S6 --> UZ
```

**Hình 18: Biểu đồ hoạt động module quản lý thông báo**

Người dùng đã đăng nhập xem, lọc và quản lý thông báo của mình trên web. Hệ thống cập nhật số chưa đọc, trạng thái đã đọc và danh sách sau mỗi thao tác. Khi lưu cài đặt, hệ thống kiểm tra lựa chọn; nếu sai, giao diện chỉ rõ phần cần sửa và giữ cài đặt cũ. Quản trị viên có thể dùng phần Thông báo hệ thống trong mục Quản trị để gửi thông báo chung.

Luồng nhận thông báo đẩy trên ứng dụng di động bổ sung cho thao tác xem danh sách: ứng dụng đăng ký hoặc làm mới token thiết bị sau khi đăng nhập và mỗi lần mở; backend lưu thiết bị theo tài khoản, sau đó gửi thông báo mới qua FCM nếu đã được cấu hình. Ứng dụng hủy đăng ký thiết bị trước khi đăng xuất. Nếu chưa cấp quyền nhận thông báo hoặc gửi đẩy thất bại, người dùng vẫn có thể truy cập danh sách thông báo bằng API khi có phiên hợp lệ.

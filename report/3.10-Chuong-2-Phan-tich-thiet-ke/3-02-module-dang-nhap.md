### 3.2. Module đăng nhập và cấp lại phiên đăng nhập

Luồng đăng nhập trên web được mô tả tại Hình 8a; luồng khởi động, kiểm tra phiên và đăng nhập trên app được mô tả tại Hình 8b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở màn hình Đăng nhập"]
      U2["Chọn phương thức và nhập thông tin"]
      U3["Nhập lại hoặc chọn phương thức khác"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị các phương thức khả dụng"]
      S2{"Xác thực thành công?"}
      S3["Thông báo lỗi và giữ màn hình đăng nhập"]
      S4["Thông báo thành công và mở màn hình chính"]
    end
    U0 --> U1 --> S1 --> U2 --> S2
    S2 -- Không --> S3 --> U3 --> U2
    S2 -- Có --> S4 --> UZ
```

**Hình 8a: Biểu đồ hoạt động module đăng nhập và cấp lại phiên đăng nhập trên web**

Người dùng chọn mật khẩu, mã xác thực hoặc nhà cung cấp bên thứ ba trong các phương thức đang hiển thị. Hệ thống kiểm tra kết quả xác thực và trạng thái tài khoản. Khi thất bại, giao diện thông báo để người dùng nhập lại hoặc đổi phương thức; khi thành công, giao diện chuyển tới màn hình chính.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở ứng dụng"]
      U2["Chọn Thử lại"]
      U3{"Chọn phương thức đăng nhập?"}
      U4["Nhập định danh, mật khẩu và chọn ghi nhớ"]
      U5["Chọn tài khoản Google"]
      U6["Sửa thông tin hoặc thử lại"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S0{"Có phiên đã lưu?"}
      S1["Kiểm tra phiên; tự làm mới mã khi có thể"]
      S2{"Kết quả kiểm tra phiên?"}
      S3["Hiển thị lỗi kết nối tại màn hình khởi động"]
      S4["Kết thúc phiên không hợp lệ"]
      S5["Hiển thị màn hình Đăng nhập"]
      S6{"Định danh và mật khẩu hợp lệ?"}
      S7["Hiển thị lỗi đăng nhập"]
      S8["Lấy Google ID token từ giao diện Google"]
      S9{"Kết quả lấy ID token?"}
      S10["Gửi yêu cầu xác thực tới backend"]
      S11{"Xác thực thành công?"}
      S12["Lưu cặp mã theo lựa chọn ghi nhớ"]
      S13["Mở Dự báo; xóa các màn hình xác thực"]
    end
    U0 --> U1
    U1 --> S0
    S0 -- Có --> S1
    S0 -- Không --> S5
    S1 --> S2
    S2 -- Hợp lệ --> S13
    S2 -- Lỗi mạng / máy chủ --> S3
    S3 --> U2
    U2 --> S1
    S2 -- Phiên không hợp lệ --> S4
    S4 --> S5
    S5 --> U3
    U3 -- Mật khẩu --> U4
    U4 --> S6
    S6 -- Không --> S7
    S6 -- Có --> S10
    U3 -- Google --> U5
    U5 --> S8
    S8 --> S9
    S9 -- Người dùng hủy --> S5
    S9 -- Lỗi --> S7
    S9 -- Có ID token --> S10
    S10 --> S11
    S11 -- Không --> S7
    S7 --> U6
    U6 --> U3
    S11 -- Có --> S12
    S12 --> S13
    S13 --> UZ
```

**Hình 8b: Biểu đồ hoạt động đăng nhập và cấp lại phiên đăng nhập trên ứng dụng di động**

App bắt đầu bằng kiểm tra phiên đã lưu. Phiên được xác minh thành công thì vào Dự báo; lỗi mạng ở bước kiểm tra được giữ tại màn hình khởi động để thử lại, còn phiên không còn hợp lệ dẫn về Đăng nhập. Khi đăng nhập mới, app cung cấp mật khẩu hoặc Google và lưu phiên theo lựa chọn ghi nhớ. Trong lúc sử dụng, bộ xử lý xác thực tự làm mới mã truy cập và gọi lại yêu cầu khi có thể; nếu phiên không thể làm mới do không còn hợp lệ thì kết thúc phiên và mở lại Đăng nhập. App không dùng giao diện chọn OTP hoặc Microsoft của web.

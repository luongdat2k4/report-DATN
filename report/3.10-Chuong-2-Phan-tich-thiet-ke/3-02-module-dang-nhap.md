### 3.2. Module đăng nhập và cấp lại phiên đăng nhập

Luồng xử lý của module đăng nhập và cấp lại phiên đăng nhập với ba phương thức xác thực được mô tả tại Hình 8.

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Mở màn hình Đăng nhập"]
      U2["Chọn phương thức và nhập thông tin"]
      U3["Nhập lại hoặc chọn phương thức khác"]
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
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

**Hình 8: Biểu đồ hoạt động module đăng nhập và cấp lại phiên đăng nhập**

Người dùng chọn mật khẩu, mã xác thực hoặc nhà cung cấp bên thứ ba trong các phương thức đang hiển thị. Hệ thống kiểm tra kết quả xác thực và trạng thái tài khoản. Khi thất bại, giao diện thông báo để người dùng nhập lại hoặc đổi phương thức; khi thành công, giao diện chuyển tới màn hình chính.

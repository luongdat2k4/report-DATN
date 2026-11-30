### 3.1. Module đăng ký tài khoản

Luồng xử lý của module đăng ký tài khoản được mô tả tại Hình 7.

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Mở màn hình Đăng ký"]
      U2["Nhập thông tin và chọn Đăng ký"]
      U3["Sửa thông tin được báo lỗi"]
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
      direction TB
      S1["Hiển thị biểu mẫu đăng ký"]
      S2{"Thông tin hợp lệ và chưa trùng?"}
      S3["Đánh dấu trường lỗi và giữ dữ liệu đã nhập"]
      S4["Tạo tài khoản, thông báo thành công và mở màn hình chính"]
    end
    U0 --> U1 --> S1 --> U2 --> S2
    S2 -- Không --> S3 --> U3 --> U2
    S2 -- Có --> S4 --> UZ
```

**Hình 7: Biểu đồ hoạt động module đăng ký tài khoản**

Người dùng thao tác trên màn hình đăng ký của web hoặc ứng dụng di động. Hệ thống hiển thị biểu mẫu và kiểm tra thông tin sau khi người dùng gửi. Nếu có lỗi hoặc định danh đã được sử dụng, giao diện chỉ rõ trường cần sửa và cho nhập lại. Khi hợp lệ, hệ thống tạo tài khoản, thông báo thành công và mở màn hình chính.

### 3.1. Module đăng ký tài khoản

Luồng đăng ký trên web được mô tả tại Hình 7a; luồng đăng ký trên ứng dụng di động được mô tả riêng tại Hình 7b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở màn hình Đăng ký"]
      U2["Nhập thông tin và chọn Đăng ký"]
      U3["Sửa thông tin được báo lỗi"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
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

**Hình 7a: Biểu đồ hoạt động module đăng ký tài khoản trên web**

Người dùng thao tác trên màn hình đăng ký của web. Hệ thống hiển thị biểu mẫu và kiểm tra thông tin sau khi người dùng gửi. Nếu có lỗi hoặc định danh đã được sử dụng, giao diện chỉ rõ trường cần sửa và cho nhập lại. Khi hợp lệ, hệ thống tạo tài khoản, thông báo thành công và mở màn hình chính.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Chọn Đăng ký ngay từ Đăng nhập"]
      U2["Nhập thông tin, đồng ý điều khoản và chọn Đăng ký"]
      U3["Sửa thông tin hoặc thử lại"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Mở biểu mẫu Đăng ký trên app"]
      S2{"Dữ liệu và đồng ý điều khoản hợp lệ?"}
      S3["Hiển thị lỗi; giữ thông tin đã nhập"]
      S4["Gửi yêu cầu tạo tài khoản"]
      S5{"Backend tạo tài khoản thành công?"}
      S6["Lưu mã truy cập và mã làm mới"]
      S7["Đóng Đăng ký; mở Dự báo và xóa màn hình xác thực"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> U2
    U2 --> S2
    S2 -- Không --> S3
    S2 -- Có --> S4
    S4 --> S5
    S5 -- Không / lỗi kết nối --> S3
    S3 --> U3
    U3 --> U2
    S5 -- Có --> S6
    S6 --> S7
    S7 --> UZ
```

**Hình 7b: Biểu đồ hoạt động đăng ký tài khoản trên ứng dụng di động**

Trên app, khách mở Đăng ký từ màn hình Đăng nhập, nhập họ tên, thư điện tử và hai trường mật khẩu, đồng thời đồng ý điều khoản. App kiểm tra trước khi gửi; backend tiếp tục kiểm tra trùng định danh và tạo tài khoản. Khi thành công, app lưu phiên, đóng màn hình Đăng ký và mở Dự báo bằng cách thay thế các màn hình xác thực. Biểu mẫu này khác web ở các trường nhập và cách điều hướng; đăng nhập Google được xử lý ở mục 3.2.

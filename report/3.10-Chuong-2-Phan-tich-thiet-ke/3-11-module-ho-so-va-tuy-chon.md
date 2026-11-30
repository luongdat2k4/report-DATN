### 3.11. Module quản lý hồ sơ và tùy chọn cá nhân

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Tài khoản hoặc màn hình hồ sơ"]
      U2["Chọn Hồ sơ, Mật khẩu, Tùy chọn hoặc Lịch sử"]
      U3["Chỉnh sửa thông tin và chọn Lưu"]
      U4["Sửa trường được báo lỗi"]
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
      direction TB
      S1["Hiển thị thông tin tài khoản và các phần chức năng"]
      S2{"Người dùng chọn lịch sử?"}
      S3["Hiển thị hoạt động của tài khoản hiện tại"]
      S4{"Dữ liệu chỉnh sửa hợp lệ?"}
      S5["Đánh dấu lỗi và giữ thông tin đã lưu"]
      S6["Lưu thay đổi và hiển thị giá trị mới"]
    end
    U0 --> U1 --> S1 --> U2 --> S2
    S2 -- Có --> S3 --> UZ
    S2 -- Không --> U3 --> S4
    S4 -- Không --> S5 --> U4 --> U3
    S4 -- Có --> S6 --> UZ
```

**Hình 17: Biểu đồ hoạt động module quản lý hồ sơ và tùy chọn cá nhân**

Người dùng quản lý hồ sơ và tùy chọn trên web hoặc ứng dụng di động. Giao diện hiển thị các phần hồ sơ, mật khẩu, tùy chọn và lịch sử hoạt động. Các thay đổi chỉ được lưu khi hợp lệ; trường sai được đánh dấu để sửa, còn lịch sử chỉ hiển thị thao tác của tài khoản hiện tại.

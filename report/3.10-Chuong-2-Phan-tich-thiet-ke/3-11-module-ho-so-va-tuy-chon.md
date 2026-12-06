### 3.11. Module quản lý hồ sơ và tùy chọn cá nhân

Luồng cập nhật tài khoản trên web được mô tả tại Hình 17a; các nhánh hồ sơ, mật khẩu và tự lưu tùy chọn trên app được mô tả tại Hình 17b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Tài khoản trên web"]
      U2["Chọn Hồ sơ, Mật khẩu, Tùy chọn hoặc Lịch sử"]
      U3["Chỉnh sửa thông tin và chọn Lưu"]
      U4["Sửa trường được báo lỗi"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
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

**Hình 17a: Biểu đồ hoạt động module quản lý hồ sơ và tùy chọn cá nhân trên web**

Người dùng quản lý hồ sơ và tùy chọn trên web. Giao diện hiển thị các phần hồ sơ, mật khẩu, tùy chọn và lịch sử hoạt động. Các thay đổi chỉ được lưu khi hợp lệ; trường sai được đánh dấu để sửa, còn lịch sử chỉ hiển thị thao tác của tài khoản hiện tại.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Tài khoản"]
      U2{"Chọn phần chức năng?"}
      U3["Sửa hồ sơ hoặc nhập thông tin đổi / đặt mật khẩu"]
      U4["Chọn đơn vị nhiệt độ, gió hoặc ngôn ngữ"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Tải và hiển thị tài khoản"]
      S2{"Thông tin gửi lưu hợp lệ?"}
      S3["Hiển thị lỗi; giữ màn hình chỉnh sửa"]
      S4["Gửi cập nhật hồ sơ hoặc mật khẩu"]
      S5{"Cập nhật thành công?"}
      S6{"Thao tác đổi / đặt mật khẩu?"}
      S7["Lưu cặp mã truy cập và làm mới vừa được cấp"]
      S8["Trả hồ sơ mới về màn hình Tài khoản"]
      S9["Quay lại Tài khoản"]
      S10["Tự lưu tùy chọn theo tài khoản trên thiết bị"]
      S11{"Lưu cục bộ thành công?"}
      S12["Áp dụng đơn vị và ngôn ngữ mới"]
      S13["Báo lỗi; giữ tùy chọn trước khi lưu"]
      S14["Mở lịch sử cá nhân theo mục 3.10"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> U2
    U2 -- Hồ sơ / mật khẩu --> U3
    U3 --> S2
    S2 -- Không --> S3
    S3 --> U3
    S2 -- Có --> S4
    S4 --> S5
    S5 -- Không --> S3
    S5 -- Có --> S6
    S6 -- Có --> S7
    S7 --> S9
    S6 -- Không --> S8
    S8 --> S9
    S9 --> U2
    U2 -- Tùy chọn --> U4
    U4 --> S10
    S10 --> S11
    S11 -- Có --> S12
    S11 -- Không --> S13
    S12 --> U2
    S13 --> U4
    U2 -- Lịch sử --> S14
    S14 --> U2
    U2 -- Quay lại --> UZ
```

**Hình 17b: Biểu đồ hoạt động quản lý hồ sơ và tùy chọn cá nhân trên ứng dụng di động**

App tách hồ sơ, mật khẩu, lịch sử và tùy chọn thành các màn hình con từ Tài khoản. Hồ sơ được gửi tới backend và trả về màn hình cha sau khi lưu; đổi hoặc đặt mật khẩu còn cập nhật cặp mã phiên. Riêng tùy chọn nhiệt độ, gió và ngôn ngữ được tự lưu theo tài khoản trên thiết bị mỗi khi thay đổi, không dùng nút Lưu chung và không đồng bộ qua dịch vụ tùy chọn như web. Lịch sử cá nhân đi theo luồng ở mục 3.10.

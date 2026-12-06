### 3.10. Module quản lý người dùng và nhật ký thao tác

Luồng quản trị người dùng trên web được mô tả tại Hình 16a. Trên app, phần tương ứng được triển khai là lịch sử hoạt động cá nhân, được mô tả tại Hình 16b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Quản trị với vai trò quản trị"]
      U2{"Chọn chức năng?"}
      U3["Nhập thông tin tài khoản mới"]
      U4["Tìm và chọn tài khoản; đổi vai trò hoặc trạng thái"]
      U5["Đặt bộ lọc nhật ký"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị chức năng quản lý người dùng và nhật ký"]
      S2{"Thông tin và thao tác được chấp nhận?"}
      S3["Thông báo lỗi; giữ dữ liệu hiện tại"]
      S4["Tạo hoặc cập nhật tài khoản; ghi nhật ký"]
      S5{"Bộ lọc nhật ký hợp lệ?"}
      S6["Yêu cầu chỉnh bộ lọc"]
      S7["Hiển thị nhật ký và dữ liệu trước / sau"]
    end
    U0 --> U1 --> S1 --> U2
    U2 -- Tạo tài khoản --> U3 --> S2
    U2 -- Sửa quyền / trạng thái --> U4 --> S2
    S2 -- Không --> S3 --> U2
    S2 -- Có --> S4 --> U2
    U2 -- Xem nhật ký --> U5 --> S5
    S5 -- Không --> S6 --> U5
    S5 -- Có --> S7 --> U2
    U2 -- Kết thúc --> UZ
```

**Hình 16a: Biểu đồ hoạt động module quản lý người dùng và nhật ký thao tác trên web**

Người dùng có vai trò quản trị chọn tạo tài khoản, cập nhật quyền hoặc trạng thái, hoặc xem nhật ký độc lập. Hệ thống chặn tự khóa, tự gỡ quyền quản trị và thay đổi làm mất tài khoản quản trị hoạt động cuối cùng.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Tài khoản → Lịch sử hoạt động"]
      U2{"Chọn thao tác với lịch sử?"}
      U3["Đổi hành động hoặc khoảng thời gian"]
      U4["Cuộn tới cuối danh sách"]
      U5["Chạm một hoạt động"]
      U6["Chọn Thử lại"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Tải nhật ký của tài khoản hiện tại"]
      S2{"Kết quả tải?"}
      S3["Hiển thị lỗi và nút Thử lại"]
      S4["Hiển thị danh sách theo ngày hoặc trạng thái trống"]
      S5{"Còn dữ liệu và chưa tải thêm?"}
      S6["Lấy trang tiếp; giữ danh sách cũ nếu tải lỗi"]
      S7["Mở bảng chi tiết hoạt động và dữ liệu thay đổi"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> S2
    S2 -- Lỗi --> S3
    S3 --> U6
    U6 --> S1
    S2 -- Thành công --> S4
    S4 --> U2
    U2 -- Lọc --> U3
    U3 --> S1
    U2 -- Tải thêm --> U4
    U4 --> S5
    S5 -- Có --> S6
    S6 --> U2
    S5 -- Không --> U2
    U2 -- Xem chi tiết --> U5
    U5 --> S7
    S7 --> U2
    U2 -- Quay lại --> UZ
```

**Hình 16b: Biểu đồ hoạt động xem lịch sử hoạt động cá nhân trên ứng dụng di động**

Người dùng xem lịch sử của tài khoản hiện tại, đổi bộ lọc, tải thêm và mở chi tiết hoạt động. App chưa có luồng quản trị tài khoản khác hoặc xem nhật ký toàn hệ thống.

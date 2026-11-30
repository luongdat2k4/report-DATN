### 3.10. Module quản lý người dùng và nhật ký thao tác

Luồng xử lý của module quản lý người dùng và nhật ký thao tác được mô tả tại Hình 16.

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Quản trị viên mở mục Quản trị trên web"]
      U2["Tìm kiếm, lọc và chọn tài khoản"]
      U3["Đổi vai trò hoặc trạng thái tài khoản"]
      U4["Chỉnh lại thao tác"]
      U5["Mở phần Nhật ký và chọn bộ lọc"]
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
      direction TB
      S1["Hiển thị danh sách người dùng"]
      S2["Hiển thị chi tiết và vai trò hiện tại"]
      S3{"Thay đổi được phép?"}
      S4["Thông báo vi phạm quy tắc và giữ trạng thái cũ"]
      S5["Cập nhật tài khoản và thông báo thành công"]
      S6["Hiển thị nhật ký cùng dữ liệu trước và sau"]
    end
    U0 --> U1 --> S1 --> U2 --> S2 --> U3 --> S3
    S3 -- Không --> S4 --> U4 --> U3
    S3 -- Có --> S5 --> U5 --> S6 --> UZ
```

**Hình 16: Biểu đồ hoạt động module quản lý người dùng và nhật ký thao tác**

Trên web, quản trị viên lọc và mở tài khoản để đổi vai trò hoặc trạng thái. Hệ thống chặn thao tác tự gỡ quyền, tự khóa hoặc làm mất quản trị viên cuối cùng và giữ dữ liệu cũ. Sau khi cập nhật hợp lệ, quản trị viên có thể chuyển sang Nhật ký để xem các thay đổi kèm trạng thái trước và sau.

### 3.10. Module quản lý người dùng và nhật ký thao tác

Luồng quản trị người dùng trên web được mô tả tại Hình 16a. Trên app, phần tương ứng được triển khai là lịch sử hoạt động cá nhân, được mô tả tại Hình 16b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Quản trị viên mở mục Quản trị trên web"]
      U2["Tìm kiếm, lọc và chọn tài khoản"]
      U3["Đổi vai trò hoặc trạng thái tài khoản"]
      U4["Chỉnh lại thao tác"]
      U5["Mở phần Nhật ký và chọn bộ lọc"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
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

**Hình 16a: Biểu đồ hoạt động module quản lý người dùng và nhật ký thao tác trên web**

Trên web, quản trị viên lọc và mở tài khoản để đổi vai trò hoặc trạng thái. Hệ thống chặn thao tác tự gỡ quyền, tự khóa hoặc làm mất quản trị viên cuối cùng và giữ dữ liệu cũ. Sau khi cập nhật hợp lệ, quản trị viên có thể chuyển sang Nhật ký để xem các thay đổi kèm trạng thái trước và sau.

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

App chỉ lấy nhật ký của tài khoản đang đăng nhập. Người dùng lọc theo hành động và khoảng thời gian, cuộn để tải thêm, sau đó chạm một mục để mở bảng chi tiết. Luồng quản trị tài khoản khác, gán vai trò, khóa/mở khóa và nhật ký toàn hệ thống vẫn thuộc biểu đồ web. Phần lịch sử cá nhân này cũng được gọi từ module hồ sơ tại mục 3.11.

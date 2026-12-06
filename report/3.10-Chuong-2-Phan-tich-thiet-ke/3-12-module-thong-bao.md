### 3.12. Module quản lý thông báo

Luồng thông báo trên web được mô tả tại Hình 18a; luồng danh sách và cài đặt thông báo trên app được mô tả tại Hình 18b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Thông báo trên web"]
      U2["Lọc và mở thông báo"]
      U3["Đánh dấu đã đọc hoặc ẩn thông báo"]
      U4["Mở Cài đặt thông báo và chọn Lưu"]
      U5["Sửa cài đặt được báo lỗi"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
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

**Hình 18a: Biểu đồ hoạt động module quản lý thông báo trên web**

Người dùng đã đăng nhập xem, lọc và quản lý thông báo của mình trên web. Hệ thống cập nhật số chưa đọc, trạng thái đã đọc và danh sách sau mỗi thao tác. Khi lưu cài đặt, hệ thống kiểm tra lựa chọn; nếu sai, giao diện chỉ rõ phần cần sửa và giữ cài đặt cũ. Quản trị viên có thể dùng phần Thông báo hệ thống trong mục Quản trị để gửi thông báo chung.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Tài khoản và chọn biểu tượng chuông"]
      U2{"Chọn thao tác với thông báo?"}
      U3["Lọc trạng thái / loại, làm mới hoặc tải thêm"]
      U4["Chạm một thông báo"]
      U5["Chọn Đọc tất cả hoặc xóa một thông báo"]
      U6["Mở cài đặt; chỉnh lựa chọn và chọn Lưu"]
      U7["Chọn Thử lại"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Tải danh sách, tổng số và số chưa đọc"]
      S2{"Tải thành công?"}
      S3["Hiển thị lỗi và thao tác thử lại"]
      S4["Hiển thị danh sách hoặc trạng thái trống"]
      S5["Nếu chưa đọc, yêu cầu đánh dấu; mở hộp thoại nội dung"]
      S6["Gửi cập nhật danh sách cá nhân"]
      S7{"Cập nhật thành công?"}
      S8["Hiển thị lỗi thao tác"]
      S9{"Cài đặt và giờ yên lặng hợp lệ?"}
      S10["Báo lỗi; giữ màn hình cài đặt"]
      S11["Gửi yêu cầu lưu cài đặt"]
      S12{"Lưu thành công?"}
      S13["Thông báo đã lưu và quay lại"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> S2
    S2 -- Không --> S3
    S3 --> U7
    U7 --> S1
    S2 -- Có --> S4
    S4 --> U2
    U2 -- Lọc / tải --> U3
    U3 --> S1
    U2 -- Xem nội dung --> U4
    U4 --> S5
    S5 --> U2
    U2 -- Đổi trạng thái / xóa --> U5
    U5 --> S6
    S6 --> S7
    S7 -- Có --> S1
    S7 -- Không --> S8
    S8 --> U2
    U2 -- Cài đặt --> U6
    U6 --> S9
    S9 -- Không --> S10
    S10 --> U6
    S9 -- Có --> S11
    S11 --> S12
    S12 -- Không --> S10
    S12 -- Có --> S13
    S13 --> U2
    U2 -- Quay lại --> UZ
```

**Hình 18b: Biểu đồ hoạt động quản lý thông báo trên ứng dụng di động**

Người dùng mở biểu tượng chuông tại Tài khoản để xem Thông báo trên app. Danh sách có lọc trạng thái, lọc loại, kéo để làm mới và nút tải thêm; nội dung chi tiết mở trong hộp thoại. Người dùng có thể đánh dấu tất cả đã đọc, xóa khỏi danh sách cá nhân hoặc vào màn hình cài đặt để lưu cách nhận thông báo. Biểu đồ app mô tả việc gọi API danh sách và cài đặt đã có trong mã; không gộp luồng tích hợp FCM hoặc chức năng gửi thông báo hệ thống của web vào luồng này.

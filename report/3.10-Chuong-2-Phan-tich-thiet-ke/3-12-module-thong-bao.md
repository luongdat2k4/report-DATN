### 3.12. Module quản lý thông báo

Luồng thông báo trên web được mô tả tại Hình 18a; luồng danh sách và cài đặt thông báo trên app được mô tả tại Hình 18b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Thông báo trên website"]
      U2{"Chọn thao tác?"}
      U3["Lọc danh sách"]
      U4["Mở một thông báo"]
      U5["Chọn đọc tất cả hoặc ẩn một thông báo"]
      U6["Chỉnh cài đặt và chọn Lưu"]
      U7["Mở Thông báo hệ thống; nhập nội dung và gửi"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị danh sách và số chưa đọc"]
      S2["Hiển thị nội dung; cập nhật đã đọc"]
      S3{"Cập nhật thông báo thành công?"}
      S4["Thông báo lỗi thao tác"]
      S5{"Cài đặt hợp lệ và lưu thành công?"}
      S6["Báo lỗi; giữ cài đặt cũ"]
      S7["Áp dụng cài đặt; thông báo đã lưu"]
      S8{"Có vai trò quản trị?"}
      S9["Từ chối thao tác gửi thông báo"]
      S10{"Thông báo hợp lệ và gửi thành công?"}
      S11["Hiển thị thông báo trong danh sách đã gửi"]
    end
    U0 --> U1 --> S1 --> U2
    U2 -- Lọc --> U3 --> S1
    U2 -- Xem nội dung --> U4 --> S2 --> U2
    U2 -- Đọc tất cả / ẩn --> U5 --> S3
    S3 -- Có --> S1
    S3 -- Không --> S4 --> U2
    U2 -- Cài đặt --> U6 --> S5
    S5 -- Không --> S6 --> U6
    S5 -- Có --> S7 --> U2
    U2 -- Gửi thông báo hệ thống --> S8
    S8 -- Không --> S9 --> U2
    S8 -- Có --> U7 --> S10
    S10 -- Không --> S4
    S10 -- Có --> S11 --> U2
    U2 -- Kết thúc --> UZ
```

**Hình 18a: Biểu đồ hoạt động module quản lý thông báo trên web**

Người dùng đã đăng nhập chọn xem, lọc, cập nhật trạng thái hoặc cài đặt thông báo độc lập. Nhánh gửi thông báo hệ thống chỉ dành cho người dùng có vai trò quản trị và hiển thị kết quả trong danh sách đã gửi.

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

Người dùng xem, lọc, đánh dấu đã đọc, xóa khỏi danh sách cá nhân hoặc lưu cài đặt thông báo. Biểu đồ app thể hiện danh sách và cài đặt, chưa bao gồm tích hợp FCM hoặc gửi thông báo hệ thống.

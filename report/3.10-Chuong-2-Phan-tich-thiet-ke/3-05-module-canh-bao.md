### 3.5. Module xem cảnh báo thời tiết và quản lý địa điểm yêu thích

Luồng cảnh báo và lưu địa điểm trên web được mô tả tại Hình 11a; luồng xem cảnh báo và chỉnh giờ đi làm trên app được mô tả tại Hình 11b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở phần Cảnh báo trên website"]
      U2{"Chọn thao tác?"}
      U3["Chọn tỉnh để xem chi tiết"]
      U4["Chọn lưu địa điểm hoặc khung giờ"]
      U5["Đăng nhập hoặc sửa thông tin"]
      U6["Nhập khung giờ chỉ cho lần tra cứu"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị cảnh báo hoặc trạng thái trống"]
      S2["Hiển thị chi tiết cảnh báo và mưa giờ đi làm"]
      S3{"Đã đăng nhập và dữ liệu lưu hợp lệ?"}
      S4["Mời đăng nhập hoặc báo lỗi dữ liệu"]
      S5["Lưu lựa chọn theo tài khoản; cập nhật danh sách"]
      S6["Cập nhật kết luận; không lưu vào tài khoản"]
    end
    U0 --> U1 --> S1 --> U2
    U2 -- Xem chi tiết --> U3 --> S2 --> U2
    U2 -- Lưu lựa chọn --> U4 --> S3
    S3 -- Không --> S4 --> U5 --> U4
    S3 -- Có --> S5 --> U2
    U2 -- Tra cứu khung giờ tạm thời --> U6 --> S6 --> U2
    U2 -- Kết thúc xem --> UZ
```

**Hình 11a: Biểu đồ hoạt động module xem cảnh báo thời tiết và quản lý địa điểm yêu thích trên web**

Người dùng có thể chỉ xem cảnh báo rồi kết thúc. Lưu địa điểm hoặc khung giờ là thao tác riêng, yêu cầu đăng nhập và dữ liệu hợp lệ; khung giờ tra cứu tạm thời không được lưu vào tài khoản.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1{"Chọn thao tác trên app?"}
      U2["Mở Cảnh báo trên Bản đồ"]
      U3["Lọc hôm nay / nguy hiểm; mở rộng nhóm tỉnh"]
      U4["Chọn khu vực rồi mở Mưa giờ đi làm"]
      U5["Mở Tài khoản → Giờ đi làm / tan làm"]
      U6["Thêm, xóa hoặc chỉnh khung giờ; chọn Lưu"]
      U7["Chọn Thử lại"]
      UZ(((Kết thúc)))
      U8["Chọn Thử lại kết luận mưa"]
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Tải danh sách cảnh báo"]
      S2{"Tải thành công?"}
      S3["Hiển thị lỗi và thao tác thử lại"]
      S4["Hiển thị nhóm tỉnh có cảnh báo hoặc trạng thái trống"]
      S5["Cập nhật bộ lọc, ký hiệu và chi tiết cảnh báo"]
      S6["Đọc khung giờ đã lưu; khởi tạo mặc định nếu rỗng"]
      S7{"Có 1–3 khung và giờ bắt đầu trước kết thúc?"}
      S8["Báo lỗi; giữ màn hình chỉnh sửa"]
      S9["Gửi yêu cầu lưu khung giờ theo tài khoản"]
      S10{"Lưu thành công?"}
      S11["Thông báo đã lưu và quay lại"]
      S12["Tải kết luận mưa giờ đi làm của tỉnh"]
      S13{"Có phản hồi thành công?"}
      S14["Hiển thị kết luận theo khung giờ hoặc trạng thái trống"]
      S15["Hiển thị lỗi và nút thử lại"]
    end
    U0 --> U1
    U1 -- Xem cảnh báo --> U2
    U1 -- Mưa giờ đi làm --> U4
    U2 --> S1
    S1 --> S2
    S2 -- Không --> S3
    S3 --> U7
    U7 --> S1
    S2 -- Có --> S4
    S4 --> U3
    U3 --> S5
    S5 --> UZ
    U1 -- Chỉnh giờ --> U5
    U5 --> S6
    S6 --> U6
    U6 --> S7
    S7 -- Không --> S8
    S8 --> U6
    S7 -- Có --> S9
    S9 --> S10
    S10 -- Không --> S8
    S10 -- Có --> S11
    S11 --> UZ
    U4 --> S12
    S12 --> S13
    S13 -- Có --> S14
    S14 --> UZ
    S13 -- Không --> S15
    S15 --> U8
    U8 --> S12
```

**Hình 11b: Biểu đồ hoạt động xem cảnh báo và quản lý giờ đi làm trên ứng dụng di động**

Người dùng xem cảnh báo và kết luận mưa từ bản đồ, hoặc chỉnh khung giờ tại Tài khoản. App kiểm tra khung giờ trước khi lưu; lỗi tải hoặc lưu được hiển thị để thử lại.

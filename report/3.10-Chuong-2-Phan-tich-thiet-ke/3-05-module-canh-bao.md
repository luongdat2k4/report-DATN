### 3.5. Module xem cảnh báo thời tiết và quản lý địa điểm yêu thích

Luồng cảnh báo và lưu địa điểm trên web được mô tả tại Hình 11a; luồng xem cảnh báo và chỉnh giờ đi làm trên app được mô tả tại Hình 11b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở phần Cảnh báo trên web"]
      U2["Chọn tỉnh để xem chi tiết"]
      U3["Chọn Lưu địa điểm hoặc nhập khung giờ đi làm"]
      U4["Đăng nhập hoặc chỉnh lại thông tin"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị danh sách cảnh báo và mức độ"]
      S2["Hiển thị cảnh báo của tỉnh và thời gian hiệu lực"]
      S3{"Đủ điều kiện lưu?"}
      S4["Mời đăng nhập hoặc báo dữ liệu không hợp lệ"]
      S5["Cập nhật địa điểm, khung giờ và thông báo thành công"]
    end
    U0 --> U1 --> S1 --> U2 --> S2 --> U3 --> S3
    S3 -- Không --> S4 --> U4 --> U3
    S3 -- Có --> S5 --> UZ
```

**Hình 11a: Biểu đồ hoạt động module xem cảnh báo thời tiết và quản lý địa điểm yêu thích trên web**

Trên web, người dùng xem cảnh báo theo tỉnh rồi có thể lưu địa điểm và khung giờ đi làm. Hệ thống hiển thị mức độ, thời gian hiệu lực và kết luận theo khu vực. Việc lưu yêu cầu đăng nhập và dữ liệu hợp lệ; nếu chưa đạt, giao diện hướng dẫn xử lý và giữ danh sách đã lưu.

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

App cho xem cảnh báo theo nhóm tỉnh trong bảng phía dưới bản đồ; các bộ lọc hôm nay và nguy hiểm cập nhật cả danh sách lẫn ký hiệu cảnh báo. Người dùng xem kết luận mưa giờ đi làm từ bảng thông tin khu vực, còn thay đổi khung giờ tại Tài khoản → Giờ đi làm / tan làm. App kiểm tra danh sách khung giờ trước khi lưu theo tài khoản. Nhánh thêm hoặc xóa địa điểm yêu thích của web không được đưa vào biểu đồ app.

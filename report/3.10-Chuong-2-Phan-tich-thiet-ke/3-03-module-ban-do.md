### 3.3. Module xem bản đồ thời tiết thời gian thực

Luồng xem bản đồ trên web được mô tả tại Hình 9a; thao tác bản đồ bằng cảm ứng trên app được mô tả tại Hình 9b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở mục Bản đồ"]
      U2["Chọn lớp thời tiết, địa điểm và thời điểm"]
      U3["Chọn lại lớp hoặc thời điểm"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị bản đồ, chú giải và mốc khả dụng"]
      S2{"Có dữ liệu cho lựa chọn?"}
      S3["Thông báo chưa có dữ liệu hoặc mốc không hợp lệ"]
      S4["Cập nhật bản đồ, chú giải và thời điểm"]
      S5{"Dữ liệu đã cũ?"}
      S6["Hiển thị cảnh báo độ mới"]
    end
    U0 --> U1 --> S1 --> U2 --> S2
    S2 -- Không --> S3 --> U3 --> U2
    S2 -- Có --> S4 --> S5
    S5 -- Có --> S6 --> UZ
    S5 -- Không --> UZ
```

**Hình 9a: Biểu đồ hoạt động module xem bản đồ thời tiết thời gian thực trên web**

Trên web, người dùng xem bản đồ rồi chọn lớp dữ liệu, khu vực và thời điểm. Hệ thống chỉ hiển thị dữ liệu có sẵn, đồng thời cập nhật chú giải theo lớp đang xem. Nếu thiếu dữ liệu, giao diện mời chọn lại; nếu dữ liệu cũ, giao diện vẫn hiển thị bản đồ nhưng kèm cảnh báo.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Chọn Bản đồ trên thanh điều hướng dưới"]
      U2["Chọn Thử lại"]
      U3{"Chọn thao tác trên bản đồ?"}
      U4["Chọn lớp, giờ hoặc phát / dừng thời gian"]
      U5["Tìm địa danh hoặc chạm tỉnh / xã"]
      U6["Chọn định vị thiết bị"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Tải cấu hình, ranh giới và dữ liệu bản đồ"]
      S2{"Tải được ranh giới để hiển thị?"}
      S3["Hiển thị lỗi / không có dữ liệu và nút Thử lại"]
      S4["Hiển thị bản đồ; tải thêm cảnh báo"]
      S5["Cập nhật màu, chú giải và mốc giờ"]
      S6["Mở bảng thông tin khu vực; báo nếu thiếu số liệu"]
      S7{"Lấy được vị trí thiết bị?"}
      S8["Thông báo lỗi quyền hoặc vị trí"]
      S9["Mở danh sách cảnh báo theo mục 3.5"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> S2
    S2 -- Không --> S3
    S3 --> U2
    U2 --> S1
    S2 -- Có --> S4
    S4 --> U3
    U3 -- Lớp / thời gian --> U4
    U4 --> S5
    S5 --> U3
    U3 -- Chọn khu vực --> U5
    U5 --> S6
    S6 --> U3
    U3 -- Định vị --> U6
    U6 --> S7
    S7 -- Có --> S6
    S7 -- Không --> S8
    S8 --> U3
    U3 -- Cảnh báo --> S9
    S9 --> U3
    U3 -- Quay lại --> UZ
```

**Hình 9b: Biểu đồ hoạt động xem bản đồ thời tiết thời gian thực trên ứng dụng di động**

Sau khi vào app, người dùng mở Bản đồ từ thanh điều hướng dưới. App tải cấu hình, ranh giới và dữ liệu, sau đó hỗ trợ chọn lớp, tìm địa danh, định vị, chạm tỉnh/xã và thay đổi thời điểm bằng thanh thời gian. Thông tin khu vực được mở trong bảng phía dưới. Nếu định vị thất bại, người dùng vẫn có thể chọn thủ công trên bản đồ hoặc qua tìm kiếm. Cảnh báo được tải riêng; lỗi cảnh báo không buộc đóng bản đồ. Từ bảng thông tin, người dùng có quyền phù hợp có thể chuyển sang luồng mô phỏng tại mục 3.6.

### 3.3. Module xem bản đồ thời tiết thời gian thực

Luồng xử lý của module xem bản đồ thời tiết thời gian thực được mô tả tại Hình 9.

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Mở mục Bản đồ"]
      U2["Chọn lớp thời tiết, địa điểm và thời điểm"]
      U3["Chọn lại lớp hoặc thời điểm"]
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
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

**Hình 9: Biểu đồ hoạt động module xem bản đồ thời tiết thời gian thực**

Người dùng xem bản đồ trên web hoặc ứng dụng di động rồi chọn lớp dữ liệu, khu vực và thời điểm. Hệ thống chỉ hiển thị dữ liệu có sẵn, đồng thời cập nhật chú giải theo lớp đang xem. Nếu thiếu dữ liệu, giao diện mời chọn lại; nếu dữ liệu cũ, giao diện vẫn hiển thị bản đồ nhưng kèm cảnh báo.

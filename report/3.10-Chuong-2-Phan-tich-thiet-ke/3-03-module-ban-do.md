### 3.3. Module xem bản đồ thời tiết thời gian thực

Luồng xem bản đồ trên web được mô tả tại Hình 9a; thao tác bản đồ bằng cảm ứng trên app được mô tả tại Hình 9b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở trang Bản đồ"]
      U2{"Chọn thao tác?"}
      U3["Chọn lớp, khu vực và thời điểm"]
      U4["Chọn lớp phủ biển, bão hoặc lũ"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Tải bản đồ, chú giải và các mốc khả dụng"]
      S2{"Mốc thời gian hợp lệ?"}
      S3["Chuyển về mốc khả dụng gần nhất"]
      S4{"Có dữ liệu cho lựa chọn?"}
      S5["Thông báo chưa có dữ liệu"]
      S6["Cập nhật bản đồ và chú giải"]
      S7{"Dữ liệu đã cũ?"}
      S8["Hiển thị cảnh báo độ mới"]
      S9["Tải lớp phủ được chọn"]
      S10{"Tải lớp phủ thành công?"}
      S11["Hiển thị lớp phủ"]
      S12["Thông báo lỗi lớp phủ; giữ bản đồ chính"]
    end
    U0 --> U1 --> S1 --> U2
    U2 -- Lớp / khu vực / thời gian --> U3 --> S2
    S2 -- Không --> S3 --> S4
    S2 -- Có --> S4
    S4 -- Không --> S5 --> U2
    S4 -- Có --> S6 --> S7
    S7 -- Có --> S8 --> U2
    S7 -- Không --> U2
    U2 -- Lớp phủ --> U4 --> S9 --> S10
    S10 -- Có --> S11 --> U2
    S10 -- Không --> S12 --> U2
    U2 -- Kết thúc xem --> UZ
```

**Hình 9a: Biểu đồ hoạt động module xem bản đồ thời tiết thời gian thực trên web**

Người dùng chọn lớp dữ liệu, khu vực, thời điểm hoặc lớp phủ trên website. Website điều chỉnh mốc không hợp lệ, thông báo khi thiếu dữ liệu và giữ bản đồ chính nếu lớp phủ tải lỗi.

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
      S9["Mở danh sách cảnh báo"]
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

Người dùng chọn lớp, khu vực, thời điểm hoặc định vị trên bản đồ app. Lỗi định vị vẫn cho phép chọn địa điểm thủ công; lỗi tải cảnh báo không làm mất bản đồ chính. Mô phỏng được mở từ bảng thông tin khu vực khi người dùng có quyền phù hợp.

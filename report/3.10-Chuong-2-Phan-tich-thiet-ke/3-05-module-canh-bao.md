### 3.5. Module xem cảnh báo thời tiết và quản lý địa điểm yêu thích

Luồng xử lý của module xem cảnh báo thời tiết và quản lý địa điểm yêu thích được mô tả tại Hình 11.

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Mở phần Cảnh báo trên web"]
      U2["Chọn tỉnh để xem chi tiết"]
      U3["Chọn Lưu địa điểm hoặc nhập khung giờ đi làm"]
      U4["Đăng nhập hoặc chỉnh lại thông tin"]
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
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

**Hình 11: Biểu đồ hoạt động module xem cảnh báo thời tiết và quản lý địa điểm yêu thích**

Trên web, người dùng xem cảnh báo theo tỉnh rồi có thể lưu địa điểm và khung giờ đi làm. Hệ thống hiển thị mức độ, thời gian hiệu lực và kết luận theo khu vực. Việc lưu yêu cầu đăng nhập và dữ liệu hợp lệ; nếu chưa đạt, giao diện hướng dẫn xử lý và giữ danh sách đã lưu.

### 3.4. Module xem dự báo thời tiết theo vị trí

Luồng chọn vị trí và chế độ dự báo trên web được mô tả tại Hình 10a; luồng dự báo theo vị trí thiết bị trên app được mô tả tại Hình 10b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở trang Dự báo"]
      U2["Chọn vị trí và chế độ xem"]
      U3["Nhập khoảng ngày và độ chi tiết lịch sử"]
      U4{"Tiếp tục xem?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị vị trí và thời tiết hiện tại"]
      S2{"Chọn tra cứu lịch sử?"}
      S3{"Vị trí và thời gian hợp lệ?"}
      S4["Thông báo lỗi vị trí, định vị hoặc khoảng ngày"]
      S5["Tải dữ liệu theo chế độ đã chọn"]
      S6{"Có dữ liệu?"}
      S7["Thông báo chưa có dữ liệu"]
      S8["Hiển thị số liệu và ghi chú phần còn thiếu"]
    end
    U0 --> U1 --> S1 --> U2 --> S2
    S2 -- Có --> U3 --> S3
    S2 -- Không --> S3
    S3 -- Không --> S4 --> U2
    S3 -- Có --> S5 --> S6
    S6 -- Không --> S7 --> U4
    S6 -- Có --> S8 --> U4
    U4 -- Có --> U2
    U4 -- Không --> UZ
```

**Hình 10a: Biểu đồ hoạt động module xem dự báo thời tiết theo vị trí trên web**

Người dùng chọn vị trí và chế độ trước khi website kiểm tra và tải dữ liệu. Tra cứu lịch sử cần thêm khoảng ngày và độ chi tiết; nếu thiếu dữ liệu hoặc định vị thất bại, website thông báo để người dùng chọn lại.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở hoặc trở về Dự báo"]
      U2["Khắc phục quyền / kết nối và chọn Thử lại"]
      U3{"Chọn cách xem dự báo?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Lấy tọa độ thiết bị và xác định địa điểm"]
      S2{"Xác định được vị trí?"}
      S3["Hiển thị lỗi và nút Thử lại"]
      S4["Tải đồng thời dự báo giờ và ngày"]
      S5{"Kết quả tải dự báo?"}
      S6["Hiển thị trạng thái chưa có dữ liệu"]
      S7["Hiển thị thời tiết, danh sách giờ / ngày và biểu đồ"]
      S8["Tải bổ sung số liệu so sánh hôm qua / hôm nay"]
      S9{"Có dữ liệu so sánh?"}
      S10["Hiển thị thêm thẻ so sánh"]
      S11["Giữ dự báo; không hiển thị thẻ so sánh"]
      S12["Mở chi tiết theo giờ từ dữ liệu đã tải"]
      S13["Mở chi tiết theo ngày từ dữ liệu đã tải"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> S2
    S2 -- Không --> S3
    S3 --> U2
    U2 --> S1
    S2 -- Có --> S4
    S4 --> S5
    S5 -- Lỗi --> S3
    S5 -- Không có dữ liệu --> S6
    S6 --> UZ
    S5 -- Có dữ liệu --> S7
    S7 --> S8
    S8 --> S9
    S9 -- Có --> S10
    S9 -- Không / lỗi --> S11
    S10 --> U3
    S11 --> U3
    U3 -- Theo giờ --> S12
    S12 --> U3
    U3 -- Theo ngày --> S13
    S13 --> U3
    U3 -- Kết thúc xem --> UZ
```

**Hình 10b: Biểu đồ hoạt động xem dự báo thời tiết theo vị trí trên ứng dụng di động**

App lấy vị trí thiết bị để tải dự báo giờ và ngày; các màn hình chi tiết sử dụng dữ liệu đã tải. Thẻ so sánh hôm qua/hôm nay chỉ hiển thị khi có số liệu; lỗi phần so sánh không làm mất dự báo.

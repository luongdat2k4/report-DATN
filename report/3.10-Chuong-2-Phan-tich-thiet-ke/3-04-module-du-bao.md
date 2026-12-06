### 3.4. Module xem dự báo thời tiết theo vị trí

Luồng chọn vị trí và chế độ dự báo trên web được mô tả tại Hình 10a; luồng dự báo theo vị trí thiết bị trên app được mô tả tại Hình 10b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở mục Dự báo"]
      U2["Chọn vị trí bằng tìm kiếm, bản đồ hoặc định vị"]
      U3["Chọn vị trí khác"]
      U4["Chọn dự báo, đối chiếu trên web hoặc tra cứu lịch sử"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị vị trí và thời tiết hiện tại"]
      S2{"Vị trí, thời gian và dữ liệu phù hợp chế độ?"}
      S3["Thông báo không tìm thấy hoặc chưa có dữ liệu"]
      S4["Hiển thị dự báo hoặc lịch sử theo chế độ đã chọn"]
      S5["Ghi chú các chỉ số hoặc giờ còn thiếu"]
    end
    U0 --> U1 --> S1 --> U2 --> S2
    S2 -- Không --> S3 --> U3 --> U2
    S2 -- Có --> U4 --> S4 --> S5 --> UZ
```

**Hình 10a: Biểu đồ hoạt động module xem dự báo thời tiết theo vị trí trên web**

Trên web, người dùng xác định địa điểm bằng các cách được cung cấp và chuyển giữa dự báo theo giờ, theo ngày hoặc đối chiếu chi tiết. Hệ thống trình bày biểu đồ, chỉ số và thời điểm phát hành; nếu vị trí chưa có dự báo hoặc một phần chỉ số còn thiếu, giao diện thông báo rõ thay vì hiển thị số liệu sai.

Khi tra cứu thời tiết đã qua, người dùng chọn thêm khoảng ngày và độ chi tiết theo giờ hoặc theo ngày; hệ thống kiểm tra khoảng thời gian và trả dữ liệu lịch sử, kèm trạng thái thiếu dữ liệu nếu có. Tra cứu này không yêu cầu vai trò nghiên cứu hoặc quản trị.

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

App mở Dự báo sau khi đăng nhập hoặc khi người dùng quay lại mục Dự báo. Vị trí được lấy từ thiết bị rồi ánh xạ sang địa điểm của hệ thống; dự báo giờ và ngày được tải đồng thời. Người dùng mở các màn hình chi tiết từ dữ liệu đã tải. Số liệu so sánh hôm qua/hôm nay được tải bổ sung và chỉ hiển thị khi có; lỗi phần này không làm mất dự báo. Khác web, màn hình Dự báo của app hiện không thay bước định vị bằng bộ chọn địa điểm hoặc bộ lọc lịch sử.

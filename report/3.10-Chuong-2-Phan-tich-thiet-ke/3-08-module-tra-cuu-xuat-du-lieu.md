### 3.8. Module tra cứu và xuất dữ liệu khí tượng

Luồng xử lý của module tra cứu và xuất dữ liệu khí tượng được mô tả tại Hình 14.

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Mở mục Dữ liệu trên web"]
      U2["Chọn bộ lọc và Áp dụng"]
      U3["Điều chỉnh bộ lọc"]
      U4["Chọn Xuất Excel"]
      U5["Chọn Tải xuống khi tệp sẵn sàng"]
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
      direction TB
      S1["Hiển thị bộ lọc tra cứu"]
      S2{"Bộ lọc hợp lệ?"}
      S3["Yêu cầu sửa khoảng thời gian"]
      S4["Hiển thị bảng số liệu hoặc trạng thái không có dữ liệu"]
      S5["Hiển thị yêu cầu xuất và tiến độ tạo tệp"]
      S6{"Tệp còn hiệu lực và đã hoàn tất?"}
      S7["Thông báo chưa thể tải tệp"]
    end
    U0 --> U1 --> S1 --> U2 --> S2
    S2 -- Không --> S3 --> U3 --> U2
    S2 -- Có --> S4 --> U4 --> S5 --> S6
    S6 -- Không --> S7 --> UZ
    S6 -- Có --> U5 --> UZ
```

**Hình 14: Biểu đồ hoạt động module tra cứu và xuất dữ liệu khí tượng**

Người dùng có quyền nghiên cứu hoặc quản trị tra cứu dữ liệu trên web bằng bộ lọc và xem bảng kết quả. Khi xuất Excel, hệ thống hiển thị tiến độ tạo tệp trong danh sách yêu cầu xuất. Nút tải chỉ khả dụng khi tệp hoàn tất; giao diện ghi rõ trường hợp không có dữ liệu, bộ lọc không hợp lệ hoặc tệp hết hạn.

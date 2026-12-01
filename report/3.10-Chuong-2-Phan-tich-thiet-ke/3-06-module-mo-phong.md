### 3.6. Module tạo và chạy kịch bản mô phỏng thời tiết

Luồng xử lý của module tạo và chạy kịch bản mô phỏng thời tiết được mô tả tại Hình 12.

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Mô phỏng và tạo kịch bản trên web"]
      U2["Chọn vùng, thời gian và điều chỉnh tham số"]
      U3["Xem dữ liệu nền và chọn Lưu kịch bản"]
      U4["Sửa kịch bản"]
      U5{"Chạy mô phỏng ngay?"}
      U6["Chọn Chạy mô phỏng"]
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
      direction TB
      S1["Hiển thị biểu mẫu và giới hạn tham số"]
      S2{"Kịch bản hợp lệ?"}
      S3["Đánh dấu vùng hoặc tham số cần sửa"]
      S4["Lưu kịch bản vào danh sách"]
      S5["Hiển thị tiến độ phiên chạy"]
      S6{"Kết quả phiên chạy?"}
      S7["Thông báo lỗi và cho phép thử lại"]
      S8["Thông báo hoàn tất và mở kết quả"]
    end
    U0 --> U1 --> S1 --> U2 --> U3 --> S2
    S2 -- Không --> S3 --> U4 --> U2
    S2 -- Có --> S4 --> U5
    U5 -- Không --> UZ
    U5 -- Có --> U6 --> S5 --> S6
    S6 -- Thất bại --> S7 --> U6
    S6 -- Hoàn tất --> S8 --> UZ
```

**Hình 12: Biểu đồ hoạt động module tạo và chạy kịch bản mô phỏng thời tiết**

Nhà nghiên cứu tạo kịch bản trên web bằng cách chọn vùng, thời gian và tham số, rồi xem dữ liệu nền trước khi lưu. Nếu biểu mẫu chưa hợp lệ, hệ thống chỉ rõ phần cần sửa. Kịch bản có thể được lưu để chạy sau; khi chạy, hệ thống hiển thị tiến độ và chuyển tới kết quả khi hoàn tất.

Luồng thay thế qua trợ lý thời tiết được mô tả ở mục 3.13: người dùng có quyền nghiên cứu hoặc quản trị nhập yêu cầu mô phỏng theo tỉnh, xem thẻ thông số rồi xác nhận hoặc hủy. Nhánh xác nhận chuyển sang cùng nghiệp vụ tạo kịch bản và chạy mô phỏng; không bỏ qua kiểm tra giới hạn hay điều kiện mô hình sẵn sàng.

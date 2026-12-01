### 3.4. Module xem dự báo thời tiết theo vị trí

Luồng xử lý của module xem dự báo thời tiết theo vị trí được mô tả tại Hình 10.

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Mở mục Dự báo"]
      U2["Chọn vị trí bằng tìm kiếm, bản đồ hoặc định vị"]
      U3["Chọn vị trí khác"]
      U4["Chọn dự báo, đối chiếu trên web hoặc tra cứu lịch sử"]
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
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

**Hình 10: Biểu đồ hoạt động module xem dự báo thời tiết theo vị trí**

Người dùng xác định địa điểm trên web hoặc ứng dụng di động và chuyển giữa dự báo theo giờ, theo ngày. Chế độ đối chiếu chi tiết thuộc web. Hệ thống trình bày biểu đồ, chỉ số và thời điểm phát hành; nếu vị trí chưa có dự báo hoặc một phần chỉ số còn thiếu, giao diện thông báo rõ thay vì hiển thị số liệu sai.

Khi tra cứu thời tiết đã qua, người dùng chọn thêm khoảng ngày và độ chi tiết theo giờ hoặc theo ngày; hệ thống kiểm tra khoảng thời gian và trả dữ liệu lịch sử, kèm trạng thái thiếu dữ liệu nếu có. Tra cứu này không yêu cầu vai trò nghiên cứu hoặc quản trị.

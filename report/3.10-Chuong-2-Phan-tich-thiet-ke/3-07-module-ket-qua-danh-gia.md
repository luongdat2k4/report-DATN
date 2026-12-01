### 3.7. Module xem kết quả và đánh giá sai số của mô phỏng

Luồng xử lý của module xem kết quả và đánh giá sai số của mô phỏng được mô tả tại Hình 13.

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Mở danh sách phiên mô phỏng trên web"]
      U2["Chọn một phiên"]
      U3["Chọn giờ, tỉnh và xem biểu đồ"]
      U4{"Chọn Đánh giá?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
      direction TB
      S1["Hiển thị phiên, trạng thái và tiến độ"]
      S2{"Phiên hoàn tất và được phép xem?"}
      S3["Hiển thị trạng thái hoặc thông báo không đủ quyền"]
      S4["Hiển thị bản đồ so sánh, bảng và đường nền"]
      S5{"Có dữ liệu quan trắc để đánh giá?"}
      S6["Thông báo chưa thể đánh giá"]
      S7["Hiển thị sai số và mức độ phủ dữ liệu"]
    end
    U0 --> U1 --> S1 --> U2 --> S2
    S2 -- Không --> S3 --> UZ
    S2 -- Có --> S4 --> U3 --> U4
    U4 -- Không --> UZ
    U4 -- Có --> S5
    S5 -- Không --> S6 --> UZ
    S5 -- Có --> S7 --> UZ
```

**Hình 13: Biểu đồ hoạt động module xem kết quả và đánh giá sai số của mô phỏng**

Nhà nghiên cứu chọn phiên đã hoàn tất để xem bản đồ so sánh, bảng số liệu và biểu đồ theo tỉnh, theo giờ. Giao diện chỉ cho xem phiên được phép truy cập. Khi yêu cầu đánh giá, hệ thống hiển thị các chỉ số sai số nếu đã có số liệu quan trắc; nếu chưa, giao diện nêu lý do và vẫn giữ kết quả mô phỏng.

Ngoài màn hình kết quả, người dùng có thể yêu cầu trợ lý giải thích phiên được phép truy cập. Phần giải thích sử dụng số liệu kết quả và đường nền của phiên; không thay thế thao tác tính đánh giá sai số từ dữ liệu quan trắc.

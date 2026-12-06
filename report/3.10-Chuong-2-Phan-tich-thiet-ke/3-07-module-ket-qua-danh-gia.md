### 3.7. Module xem kết quả và đánh giá sai số của mô phỏng

Luồng xem lại phiên và yêu cầu đánh giá trên web được mô tả tại Hình 13a; luồng xem kết quả ngay trên bản đồ app được mô tả tại Hình 13b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở danh sách phiên mô phỏng trên web"]
      U2["Chọn một phiên"]
      U3["Chọn giờ, tỉnh và xem biểu đồ"]
      U4{"Chọn Đánh giá?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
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

**Hình 13a: Biểu đồ hoạt động module xem kết quả và đánh giá sai số của mô phỏng trên web**

Nhà nghiên cứu chọn phiên đã hoàn tất để xem bản đồ so sánh, bảng số liệu và biểu đồ theo tỉnh, theo giờ. Giao diện chỉ cho xem phiên được phép truy cập. Khi yêu cầu đánh giá, hệ thống hiển thị các chỉ số sai số nếu đã có số liệu quan trắc; nếu chưa, giao diện nêu lý do và vẫn giữ kết quả mô phỏng.

Ngoài màn hình kết quả, người dùng có thể yêu cầu trợ lý giải thích phiên được phép truy cập. Phần giải thích sử dụng số liệu kết quả và đường nền của phiên; không thay thế thao tác tính đánh giá sai số từ dữ liệu quan trắc.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1{"Chọn thao tác khi xem kết quả?"}
      U2["Đổi mốc giờ hoặc phát / dừng chuỗi giờ"]
      U3["Đổi lớp bản đồ"]
      U4["Chọn Dừng mô phỏng"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Nhận trạng thái hoàn tất của phiên đang theo dõi"]
      S2["Tải chuỗi kết quả cho tỉnh mô phỏng"]
      S3{"Có chuỗi kết quả?"}
      S4["Hiển thị lỗi chưa lấy được kết quả"]
      S5["Mở giờ đầu; hiển thị chỉ số và so với nền"]
      S6["Cập nhật kết quả theo giờ và lớp đang chọn"]
      S7{"Lớp có trong kết quả mô phỏng?"}
      S8["Cập nhật màu tỉnh theo kết quả"]
      S9["Ghi chú lớp không có số liệu mô phỏng"]
      S10["Dừng phát, bỏ lớp kết quả và về bản đồ thời tiết"]
    end
    U0 --> S1
    S1 --> S2
    S2 --> S3
    S3 -- Không / lỗi tải --> S4
    S4 --> UZ
    S3 -- Có --> S5
    S5 --> U1
    U1 -- Thời gian --> U2
    U2 --> S6
    S6 --> S7
    U1 -- Lớp dữ liệu --> U3
    U3 --> S7
    S7 -- Có --> S8
    S7 -- Không --> S9
    S8 --> U1
    S9 --> U1
    U1 -- Thoát kết quả --> U4
    U4 --> S10
    S10 --> UZ
```

**Hình 13b: Biểu đồ hoạt động xem kết quả và đánh giá sai số của mô phỏng trên ứng dụng di động**

App tiếp nối phiên mô phỏng đang theo dõi ở mục 3.6, tự tải chuỗi kết quả của tỉnh và mở mốc giờ đầu tiên. Người dùng thay giờ, phát/dừng chuỗi kết quả và đổi lớp bản đồ. Các ô chỉ số đối chiếu kết quả với dữ liệu nền của cùng giờ. Đây là luồng xem kết quả, không có bước tính sai số với quan trắc, lưu ghi chú hoặc mở lại phiên từ danh sách như web. Người dùng có thể hỏi trợ lý về một phiên được phép truy cập theo mục 3.13.

### 3.7. Module xem kết quả và đánh giá sai số của mô phỏng

Luồng xem lại phiên và yêu cầu đánh giá trên web được mô tả tại Hình 13a; luồng xem kết quả ngay trên bản đồ app được mô tả tại Hình 13b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở danh sách và chọn phiên mô phỏng"]
      U2{"Chọn thao tác với kết quả?"}
      U3["Chọn giờ, tỉnh hoặc biểu đồ"]
      U4["Nhập ghi chú và chọn Lưu"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1{"Phiên hoàn tất và được phép xem?"}
      S2["Hiển thị trạng thái hoặc lỗi truy cập"]
      S3["Hiển thị bản đồ, bảng và dữ liệu nền"]
      S4["Cập nhật kết quả theo lựa chọn"]
      S5{"Lưu ghi chú thành công?"}
      S6["Hiển thị ghi chú đã lưu"]
      S7["Thông báo lỗi; giữ nội dung để sửa"]
      S8{"Đã có đánh giá được lưu?"}
      S9["Hiển thị đánh giá đã lưu"]
      S10{"Có quan trắc phù hợp?"}
      S11["Tính, lưu và hiển thị sai số cùng mức phủ dữ liệu"]
      S12["Thông báo chưa thể đánh giá; giữ kết quả"]
    end
    U0 --> U1 --> S1
    S1 -- Không --> S2 --> UZ
    S1 -- Có --> S3 --> U2
    U2 -- Xem theo giờ / tỉnh --> U3 --> S4 --> U2
    U2 -- Lưu ghi chú --> U4 --> S5
    S5 -- Có --> S6 --> U2
    S5 -- Không --> S7 --> U4
    U2 -- Xem đánh giá --> S8
    S8 -- Có --> S9 --> U2
    S8 -- Không --> S10
    S10 -- Có --> S11 --> U2
    S10 -- Không --> S12 --> U2
    U2 -- Kết thúc xem --> UZ
```

**Hình 13a: Biểu đồ hoạt động module xem kết quả và đánh giá sai số của mô phỏng trên web**

Người dùng có vai trò nghiên cứu hoặc quản trị xem phiên được phép truy cập, đổi giờ hoặc tỉnh và lưu ghi chú khi cần. Hệ thống hiển thị đánh giá đã lưu hoặc tính sai số khi có quan trắc phù hợp; thiếu quan trắc không ngăn xem kết quả. Trợ lý có thể giải thích kết quả nhưng không thay thế phép tính sai số.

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

**Hình 13b: Biểu đồ hoạt động xem kết quả mô phỏng trên bản đồ ứng dụng di động**

App tải kết quả phiên đang theo dõi và hiển thị trên bản đồ theo giờ, lớp dữ liệu. Người dùng có thể đổi giờ, phát/dừng chuỗi kết quả và đối chiếu với dữ liệu nền; app chưa có thao tác tính sai số với quan trắc.

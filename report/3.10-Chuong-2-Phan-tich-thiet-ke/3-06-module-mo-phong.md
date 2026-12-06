### 3.6. Module tạo và chạy kịch bản mô phỏng thời tiết

Luồng lưu kịch bản rồi chạy trên web được mô tả tại Hình 12a; luồng khởi chạy trực tiếp từ bản đồ trên app được mô tả tại Hình 12b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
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
    subgraph S["Giao diện web và hệ thống"]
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

**Hình 12a: Biểu đồ hoạt động module tạo và chạy kịch bản mô phỏng thời tiết trên web**

Nhà nghiên cứu tạo kịch bản trên web bằng cách chọn vùng, thời gian và tham số, rồi xem dữ liệu nền trước khi lưu. Nếu biểu mẫu chưa hợp lệ, hệ thống chỉ rõ phần cần sửa. Kịch bản có thể được lưu để chạy sau; khi chạy, hệ thống hiển thị tiến độ và chuyển tới kết quả khi hoàn tất.

Luồng thay thế qua trợ lý thời tiết được mô tả ở mục 3.13: người dùng có quyền nghiên cứu hoặc quản trị nhập yêu cầu mô phỏng theo tỉnh, xem thẻ thông số rồi xác nhận hoặc hủy. Nhánh xác nhận chuyển sang cùng nghiệp vụ tạo kịch bản và chạy mô phỏng; không bỏ qua kiểm tra giới hạn hay điều kiện mô hình sẵn sàng.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Chọn tỉnh / xã và mở bảng thông tin trên Bản đồ"]
      U2["Chọn Mô phỏng"]
      U3["Chạm chỉ số để chỉnh tham số"]
      U4{"Chọn thao tác với bản nháp?"}
      U5{"Thao tác khi đang chờ?"}
      U6{"Thử lại hay chỉnh tham số?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1{"Đủ quyền và khu vực có dữ liệu?"}
      S2["Không cung cấp thao tác mô phỏng khả dụng"]
      S3["Tạm dừng dự báo; lấy gốc chỉnh sửa và tải giới hạn"]
      S4{"Có điều chỉnh và mô hình sẵn sàng?"}
      S5["Giữ bản nháp; hiển thị lý do chưa chạy được"]
      S6["Tạo kịch bản tỉnh trong 24 giờ từ giờ hiện tại; yêu cầu chạy"]
      S7{"Yêu cầu được tiếp nhận?"}
      S8["Hiển thị tiến độ và định kỳ lấy trạng thái"]
      S9{"Trạng thái phiên?"}
      S10["Hiển thị lỗi"]
      S11["Tải kết quả; chuyển sang luồng 3.7"]
      S12["Dừng theo dõi và bỏ chế độ mô phỏng trên app"]
    end
    U0 --> U1
    U1 --> S1
    S1 -- Không --> S2
    S2 --> UZ
    S1 -- Có --> U2
    U2 --> S3
    S3 --> U3
    U3 --> U4
    U4 -- Hủy --> S12
    U4 -- Bắt đầu --> S4
    S4 -- Không --> S5
    S5 --> UZ
    S4 -- Có --> S6
    S6 --> S7
    S7 -- Không --> S10
    S7 -- Có --> S8
    S8 --> S9
    S9 -- Thất bại --> S10
    S9 -- Hoàn tất --> S11
    S9 -- Đang chờ / đang chạy / lỗi mạng tạm thời --> U5
    U5 -- Tiếp tục chờ --> S8
    U5 -- Dừng mô phỏng --> S12
    S10 --> U6
    S11 --> UZ
    S12 --> UZ
    U6 -- Thử lại --> S4
    U6 -- Chỉnh tham số --> U3
```

**Hình 12b: Biểu đồ hoạt động tạo và chạy kịch bản mô phỏng thời tiết trên ứng dụng di động**

Trên app, người dùng có quyền nghiên cứu hoặc quản trị mở mô phỏng từ bảng thông tin bản đồ. Nếu đang chọn xã, phạm vi thực thi là toàn tỉnh chứa xã đó. Người dùng chỉnh sáu tham số; app kiểm tra trạng thái mô hình, tự tạo kịch bản bắt đầu từ giờ hiện tại trong 24 giờ rồi gửi yêu cầu chạy. Không có bước Lưu kịch bản riêng như web. App theo dõi trạng thái cho đến hoàn tất hoặc thất bại. Dừng mô phỏng chỉ bỏ bản nháp, dừng theo dõi và thoát chế độ hiển thị trên app; không gửi lệnh hủy tác vụ tại backend.

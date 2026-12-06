### 3.6. Module tạo và chạy kịch bản mô phỏng thời tiết

Luồng lưu kịch bản rồi chạy trên web được mô tả tại Hình 12a; luồng khởi chạy trực tiếp từ bản đồ trên app được mô tả tại Hình 12b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Mô phỏng; tạo hoặc sửa kịch bản"]
      U2["Chọn vùng, thời gian và tham số"]
      U3["Xem dữ liệu nền; chọn Lưu"]
      U4{"Chạy mô phỏng ngay?"}
      U5["Chọn Chạy mô phỏng"]
      U6{"Thử lại hay chỉnh kịch bản?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị biểu mẫu và giới hạn"]
      S2{"Kịch bản hợp lệ?"}
      S3["Báo lỗi vùng hoặc tham số"]
      S4["Lưu kịch bản vào danh sách"]
      S5["Kiểm tra quyền, mô hình và tiếp nhận yêu cầu"]
      S6{"Yêu cầu chạy được tiếp nhận?"}
      S7["Thông báo chưa có mô hình hoặc hàng đợi đầy; giữ kịch bản"]
      S8["Hiển thị tiến độ; cập nhật trạng thái phiên"]
      S9{"Trạng thái phiên?"}
      S10["Lưu và hiển thị lý do phiên thất bại"]
      S11["Thông báo hoàn tất; cho mở kết quả"]
    end
    U0 --> U1 --> S1 --> U2 --> U3 --> S2
    S2 -- Không --> S3 --> U2
    S2 -- Có --> S4 --> U4
    U4 -- Không --> UZ
    U4 -- Có --> U5 --> S5 --> S6
    S6 -- Không --> S7 --> U6
    S6 -- Có --> S8 --> S9
    S9 -- Đang chờ / đang chạy --> S8
    S9 -- Thất bại --> S10 --> U6
    S9 -- Hoàn tất --> S11 --> UZ
    U6 -- Thử lại --> U5
    U6 -- Chỉnh kịch bản --> U2
    U6 -- Kết thúc --> UZ
```

**Hình 12a: Biểu đồ hoạt động module tạo và chạy kịch bản mô phỏng thời tiết trên web**

Người dùng có vai trò nghiên cứu hoặc quản trị lưu kịch bản trước khi chạy. Yêu cầu bị từ chối được phân biệt với phiên đã tiếp nhận nhưng thất bại; kịch bản đã lưu được giữ để sửa hoặc chạy lại. Mô phỏng qua trợ lý vẫn cần xác nhận thông số và mô hình sẵn sàng.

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
      U7{"Xử lý bản nháp chưa chạy được?"}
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
      S11["Tải kết quả; mở chế độ xem trên bản đồ"]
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
    S5 --> U7
    U7 -- Chỉnh tham số --> U3
    U7 -- Thử lại --> S4
    U7 -- Hủy --> S12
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

Người dùng có vai trò nghiên cứu hoặc quản trị chỉnh tham số trên bản đồ; app tạo kịch bản cho toàn tỉnh trong 24 giờ từ giờ hiện tại. Bản nháp chưa chạy được vẫn cho chỉnh hoặc thử lại. Dừng mô phỏng trên app chỉ dừng theo dõi và thoát chế độ hiển thị, không hủy tác vụ backend.

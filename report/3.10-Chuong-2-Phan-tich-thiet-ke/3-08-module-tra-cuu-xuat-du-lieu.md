### 3.8. Module tra cứu và xuất dữ liệu khí tượng

Luồng tra cứu và tải tệp trên web được mô tả tại Hình 14a; luồng Dữ liệu & AI và chia sẻ tệp trên app được mô tả tại Hình 14b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở mục Dữ liệu trên web"]
      U2["Chọn bộ lọc và Áp dụng"]
      U3["Điều chỉnh bộ lọc"]
      U4["Chọn Xuất Excel"]
      U5["Chọn Tải xuống khi tệp sẵn sàng"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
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

**Hình 14a: Biểu đồ hoạt động module tra cứu và xuất dữ liệu khí tượng trên web**

Người dùng có quyền nghiên cứu hoặc quản trị tra cứu dữ liệu trên web bằng bộ lọc và xem bảng kết quả. Khi xuất Excel, hệ thống hiển thị tiến độ tạo tệp trong danh sách yêu cầu xuất. Nút tải chỉ khả dụng khi tệp hoàn tất; giao diện ghi rõ trường hợp không có dữ liệu, bộ lọc không hợp lệ hoặc tệp hết hạn.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Chọn Dữ liệu trên thanh điều hướng dưới"]
      U2["Chọn Đầu vào / Thực đo và đặt bộ lọc"]
      U3{"Chọn thao tác sau tra cứu?"}
      U4["Chọn Xuất Excel"]
      U5["Chọn tải khi tệp sẵn sàng"]
      U6["Chọn nơi lưu / ứng dụng nhận tệp hoặc đóng bảng chia sẻ"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1{"Có quyền nghiên cứu hoặc quản trị?"}
      S2["Thông báo không có quyền truy cập"]
      S3["Tra cứu; hiển thị bản ghi, biểu đồ hoặc lỗi để chỉnh / thử lại"]
      S4["Gửi yêu cầu xuất theo bộ lọc"]
      S5{"Tạo yêu cầu thành công?"}
      S6["Hiển thị lỗi tạo yêu cầu"]
      S7["Chuyển sang Xuất file; tải danh sách công việc"]
      S8{"Trạng thái tệp?"}
      S9["Đợi và cập nhật lại trạng thái"]
      S10["Hiển thị lý do thất bại / hết hạn / chưa thể tải"]
      S11["Tải tệp Excel vào thư mục tạm"]
      S12{"Tải thành công?"}
      S13["Hiển thị lỗi và tải lại danh sách"]
      S14["Mở bảng chia sẻ của thiết bị"]
    end
    U0 --> U1
    U1 --> S1
    S1 -- Không --> S2
    S2 --> UZ
    S1 -- Có --> U2
    U2 --> S3
    S3 --> U3
    U3 -- Đổi bộ lọc / thử lại --> U2
    U3 -- Dừng tra cứu --> UZ
    U3 -- Xuất khi có bản ghi --> U4
    U4 --> S4
    S4 --> S5
    S5 -- Không --> S6
    S6 --> U3
    S5 -- Có --> S7
    S7 --> S8
    S8 -- Chờ / đang chạy --> S9
    S9 --> S7
    S8 -- Thất bại / không còn hiệu lực --> S10
    S10 --> UZ
    S8 -- Hoàn tất và còn hiệu lực --> U5
    U5 --> S11
    S11 --> S12
    S12 -- Không --> S13
    S13 --> S7
    S12 -- Có --> S14
    S14 --> U6
    U6 --> UZ
```

**Hình 14b: Biểu đồ hoạt động tra cứu và xuất dữ liệu khí tượng trên ứng dụng di động**

App mở Dữ liệu & AI từ thanh điều hướng dưới sau khi kiểm tra quyền nghiên cứu hoặc quản trị. Người dùng lọc Lượt thu thập ở thẻ Đầu vào hoặc xem quan trắc theo tỉnh, khoảng ngày và độ chi tiết ở Thực đo. Yêu cầu xuất được theo dõi tại Xuất file; khi còn công việc chờ hoặc đang chạy, app định kỳ tải lại danh sách. Khác thao tác lưu tệp của trình duyệt, app tải Excel vào thư mục tạm rồi mở bảng chia sẻ hệ điều hành để người dùng chọn nơi lưu hoặc ứng dụng nhận tệp. App cũng cho tạo yêu cầu trực tiếp từ thẻ Xuất file cho dữ liệu thực đo hoặc lượt thu thập.

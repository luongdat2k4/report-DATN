### 3.9. Module quản lý nguồn dữ liệu và phiên bản mô hình AI

Luồng quản lý tài nguyên trên web được mô tả tại Hình 15a; luồng quản lý tại các thẻ của Dữ liệu & AI trên app được mô tả tại Hình 15b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Quản trị viên mở mục Dữ liệu trên web"]
      U2["Chọn Nguồn dữ liệu hoặc Mô hình AI"]
      U3["Thêm, sửa, đổi trạng thái hoặc đồng bộ nguồn"]
      U4["Thêm phiên bản hoặc chọn trạng thái mô hình"]
      U5["Sửa thông tin theo hướng dẫn"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị danh sách và trạng thái hiện tại"]
      S2{"Nhóm được chọn?"}
      S3{"Kết quả kiểm tra thao tác?"}
      S4["Thông báo lỗi và giữ dữ liệu hiện tại"]
      S5["Cập nhật nguồn và hiển thị kết quả"]
      S6["Cập nhật phiên bản và trạng thái mô hình đã nạp"]
    end
    U0 --> U1 --> S1 --> U2 --> S2
    S2 -- Nguồn dữ liệu --> U3 --> S3
    S2 -- Mô hình AI --> U4 --> S3
    S3 -- Không --> S4 --> U5 --> U2
    S3 -- Nguồn hợp lệ --> S5 --> UZ
    S3 -- Mô hình hợp lệ --> S6 --> UZ
```

**Hình 15a: Biểu đồ hoạt động module quản lý nguồn dữ liệu và phiên bản mô hình AI trên web**

Quản trị viên thao tác ở hai phần của mục Dữ liệu trên web. Với nguồn dữ liệu, giao diện hỗ trợ thêm, sửa, đổi trạng thái và đồng bộ khi khả dụng. Với mô hình AI, giao diện hỗ trợ đăng ký phiên bản và chuyển trạng thái. Hệ thống thông báo lỗi tại thao tác không hợp lệ và hiển thị trạng thái mô hình đã nạp để quản trị viên đối chiếu.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Dữ liệu & AI; chọn Nguồn hoặc Model AI"]
      U2["Xem danh sách hoặc mở chi tiết"]
      U3{"Chọn thao tác quản trị?"}
      U4["Nhập biểu mẫu nguồn hoặc xác nhận thao tác nguồn"]
      U5["Nhập biểu mẫu model hoặc xác nhận đổi trạng thái / xóa"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1{"Có quyền mở Dữ liệu & AI?"}
      S2["Thông báo không có quyền"]
      S3["Tải tài nguyên; tải thêm trạng thái engine ở Model AI"]
      S4{"Có quyền quản trị?"}
      S5["Chỉ hiển thị chức năng xem"]
      S6["Gửi yêu cầu theo thao tác đã chọn"]
      S7{"Backend chấp nhận?"}
      S8["Hiển thị lỗi; giữ dữ liệu hiện tại"]
      S9["Thông báo kết quả và tải lại danh sách"]
      S10{"Đang ở Model AI?"}
      S11["Tải lại trạng thái engine; hiển thị riêng nếu lỗi"]
    end
    U0 --> U1
    U1 --> S1
    S1 -- Không --> S2
    S2 --> UZ
    S1 -- Có --> S3
    S3 --> U2
    U2 --> S4
    S4 -- Không --> S5
    S5 --> UZ
    S4 -- Có --> U3
    U3 -- Nguồn --> U4
    U3 -- Model AI --> U5
    U3 -- Kết thúc xem --> UZ
    U4 --> S6
    U5 --> S6
    S6 --> S7
    S7 -- Không --> S8
    S8 --> U3
    S7 -- Có --> S9
    S9 --> S10
    S10 -- Có --> S11
    S11 --> U2
    S10 -- Không --> U2
```

**Hình 15b: Biểu đồ hoạt động quản lý nguồn dữ liệu và phiên bản mô hình AI trên ứng dụng di động**

Trên app, tài khoản nghiên cứu hoặc quản trị mở Nguồn và Model AI trong Dữ liệu & AI. Tài khoản nghiên cứu xem danh sách và chi tiết; các nút thay đổi chỉ dành cho quản trị viên. Biểu mẫu thêm/sửa mở dưới dạng bảng trượt, thao tác cần xác nhận được xác nhận trước khi gửi. Sau khi lưu, app tải lại danh sách; ở Model AI còn lấy trạng thái engine riêng để đối chiếu mô hình đã nạp. Nhãn triển khai trong danh mục không thay thế kết quả kiểm tra engine.

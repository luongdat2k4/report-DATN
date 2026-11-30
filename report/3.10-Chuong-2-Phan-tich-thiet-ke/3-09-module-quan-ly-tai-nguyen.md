### 3.9. Module quản lý nguồn dữ liệu và phiên bản mô hình AI

Luồng xử lý của module quản lý nguồn dữ liệu và phiên bản mô hình AI được mô tả tại Hình 15.

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Quản trị viên mở mục Dữ liệu trên web"]
      U2["Chọn Nguồn dữ liệu hoặc Mô hình AI"]
      U3["Thêm, sửa, đổi trạng thái hoặc đồng bộ nguồn"]
      U4["Thêm phiên bản hoặc chọn trạng thái mô hình"]
      U5["Sửa thông tin theo hướng dẫn"]
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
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

**Hình 15: Biểu đồ hoạt động module quản lý nguồn dữ liệu và phiên bản mô hình AI**

Quản trị viên thao tác ở hai phần của mục Dữ liệu trên web. Với nguồn dữ liệu, giao diện hỗ trợ thêm, sửa, đổi trạng thái và đồng bộ khi khả dụng. Với mô hình AI, giao diện hỗ trợ đăng ký phiên bản và chuyển trạng thái. Hệ thống thông báo lỗi tại thao tác không hợp lệ và hiển thị trạng thái mô hình đã nạp để quản trị viên đối chiếu.

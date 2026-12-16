### 1.2. Biểu đồ use case tổng quát

Hình 2.1 khái quát các mục tiêu chính của Người dùng khi tương tác với hệ thống. Các chức năng có cùng mục đích được gộp trên biểu đồ để người đọc dễ theo dõi; mười bốn mục đặc tả ở phần sau trình bày từng chức năng và luồng xử lý cụ thể. Trạng thái đăng nhập và vai trò quyết định chức năng mà người dùng được phép sử dụng.

```mermaid
flowchart LR
    ND["Người dùng"]

    subgraph SYS["Hệ thống Bản sao số thời tiết Việt Nam"]
        direction TB
        UC01(["Đăng ký tài khoản"])
        UC02(["Đăng nhập"])
        UC03(["Xem bản đồ, dự báo và cảnh báo thời tiết"])
        UC04(["Quản lý hồ sơ, địa điểm yêu thích và thông báo"])
        UC05(["Tạo mô phỏng và xem kết quả đánh giá"])
        UC06(["Tra cứu và xuất dữ liệu khí tượng"])
        UC07(["Quản trị người dùng, nguồn dữ liệu và mô hình AI"])
        UC08(["Trao đổi với trợ lý thời tiết"])
        UC09(["Mô phỏng trên đợt thời tiết có thật"])
    end

    ND --- UC01
    ND --- UC02
    ND --- UC03
    ND --- UC04
    ND --- UC05
    ND --- UC06
    ND --- UC07
    ND --- UC08
    ND --- UC09
    UC04 -.->|«include»| UC02
    UC05 -.->|«include»| UC02
    UC06 -.->|«include»| UC02
    UC07 -.->|«include»| UC02
    UC08 -.->|«include»| UC02
    UC09 -.->|«include»| UC02
```

**Hình 2.1: Biểu đồ use case tổng quát của hệ thống**

Đăng ký và xem bản đồ, dự báo, cảnh báo thời tiết có thể thực hiện khi chưa đăng nhập. Quản lý địa điểm yêu thích được đặt trong nhóm chức năng cá nhân vì thao tác này yêu cầu đăng nhập, dù được đặc tả cùng chức năng xem cảnh báo tại mục 2.5. Nhóm chức năng cá nhân còn bao gồm cập nhật hồ sơ, tùy chọn và quản lý thông báo của chính người dùng (mục 2.11–2.12). Tạo mô phỏng và xem kết quả (mục 2.6–2.7), tra cứu và xuất dữ liệu (mục 2.8), cùng các chức năng quản trị (mục 2.9–2.10) cũng yêu cầu đăng nhập. Hệ thống kiểm tra thêm vai trò nghiên cứu hoặc quản trị cho mô phỏng và tra cứu dữ liệu; quản lý người dùng, nguồn dữ liệu, mô hình AI và gửi thông báo hệ thống chỉ dành cho quản trị viên.

Quan hệ `«include»` ở đây biểu thị điều kiện phải có phiên đăng nhập hợp lệ trước khi sử dụng chức năng, không có nghĩa người dùng phải nhập lại thông tin đăng nhập trong mỗi lần thao tác. Chi tiết các bước xử lý và trường hợp ngoại lệ được trình bày trong đặc tả của từng use case.

Tra cứu thời tiết đã qua theo giờ hoặc theo ngày thuộc nhóm xem thông tin thời tiết công khai tại mục 2.4; chức năng này khác với tra cứu dữ liệu nghiệp vụ và xuất Excel có phân quyền tại mục 2.8. Trợ lý thời tiết tại mục 2.13 yêu cầu đăng nhập để lưu hội thoại theo tài khoản. Người dùng có thể hỏi thời tiết, chất lượng không khí và các hiện tượng nguy hiểm; thao tác chạy mô phỏng qua hội thoại vẫn yêu cầu vai trò nghiên cứu hoặc quản trị và phải được người dùng xác nhận trước khi thực hiện.

## 1. Sơ đồ tổng quan use case của hệ thống

### 1.1. Tác nhân của hệ thống

Tác nhân là đối tượng ở bên ngoài ranh giới hệ thống, trực tiếp tương tác với hệ thống để thực hiện một mục tiêu. Trong phạm vi các use case của đồ án, tác nhân được xác định là **Người dùng**. Người dùng có thể chưa đăng nhập hoặc đã đăng nhập với quyền sử dụng tương ứng; sự khác nhau về trạng thái và quyền không làm phát sinh thêm tác nhân.

**Bảng 2.1: Tác nhân của hệ thống**

| STT | Tác nhân | Mô tả |
|---|---|---|
| 1 | Người dùng | Người tương tác với ứng dụng web hoặc di động để đăng ký, đăng nhập, xem bản đồ, tra cứu dự báo và sử dụng các chức năng được cấp quyền như quản lý tài khoản, nhận thông báo, mô phỏng, quản lý dữ liệu hoặc quản trị. |

Các tên gọi **khách**, **người dùng có tài khoản**, **nhà nghiên cứu** và **quản trị viên** chỉ trạng thái hoặc vai trò của cùng tác nhân Người dùng. Khách có thể truy cập các chức năng công khai; các chức năng còn lại yêu cầu đăng nhập và được giới hạn theo quyền của tài khoản. Điều kiện này được nêu trong phần đặc tả từng use case.

Cơ sở dữ liệu, các dịch vụ phía máy chủ, máy chủ suy luận AI và những nguồn cung cấp dữ liệu phục vụ quá trình xử lý của hệ thống. Chúng không được đưa vào danh sách tác nhân của biểu đồ use case trong phạm vi phân tích này.

Người dùng đã đăng nhập còn có thể trao đổi với trợ lý thời tiết, quản lý hội thoại của mình và yêu cầu giải thích kết quả mô phỏng. Quyền chạy mô phỏng qua hội thoại được kiểm tra như khi thao tác trực tiếp. Trợ lý là một chức năng bên trong hệ thống, không làm phát sinh tác nhân mới trên biểu đồ tổng quát.

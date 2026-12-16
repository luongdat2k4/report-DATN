### 1.3. Biểu đồ lớp
Biểu đồ lớp tại Hình 2.2 mô tả các lớp dữ liệu chính của hệ thống và mối quan hệ giữa chúng. Biểu đồ bao quát tài khoản, thông báo, dữ liệu khí tượng, mô phỏng và hội thoại trợ lý thời tiết.

![Biểu đồ lớp tổng thể của hệ thống](../imgs/final.jpg)

**Hình 2.2: Biểu đồ lớp tổng thể của hệ thống**

Trong biểu đồ, `User` liên kết với thông tin tài khoản, tùy chọn, thông báo và hội thoại. `AdministrativeBoundary` gắn dữ liệu với khu vực địa lý; các lớp kịch bản, phiên chạy, kết quả và đánh giá thể hiện quy trình mô phỏng. `EventForcing` lưu thông tin đợt thời tiết, còn `ChatConversation`, `ChatMessage` và `PendingSimulationAction` phục vụ hội thoại và đề xuất mô phỏng chờ xác nhận. Các quan hệ được thể hiện bằng đường nối và bội số tương ứng. mô phỏng. Hội thoại liên kết với `User` qua `userId`; mọi thao tác đọc, gửi tin, xác nhận và xóa đều kiểm tra chủ sở hữu. Lịch sử áp dụng thời hạn bảy ngày: tin nhắn tính từ `createdAt`, hội thoại tính từ `updatedAt`. TTL của MongoDB dọn dữ liệu nền, không bảo đảm xóa đúng tức thời tại mốc hết hạn. Người dùng có thể chủ động xóa hội thoại và các tin nhắn thuộc hội thoại đó.

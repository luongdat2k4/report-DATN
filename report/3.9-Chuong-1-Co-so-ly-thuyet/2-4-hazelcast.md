### 4.4. Hazelcast

#### 4.4.1. Giới thiệu

Hazelcast là nền tảng quản lý dữ liệu trong bộ nhớ, hỗ trợ chia sẻ dữ liệu giữa các tiến trình ứng dụng [10]. Trong đồ án, Hazelcast đóng vai trò bộ nhớ đệm cho một số dữ liệu thời tiết thường được tra cứu. MongoDB lưu dữ liệu cần quản lý lâu dài, còn bộ nhớ đệm cung cấp các kết quả có thể sử dụng lại trong thời hạn phù hợp.

#### 4.4.2. Đặc điểm của Hazelcast

- **Truy cập trong bộ nhớ:** phục vụ lại kết quả đã có, giảm các lần truy vấn cơ sở dữ liệu hoặc gọi nguồn bên ngoài với cùng điều kiện.
- **Chia sẻ dữ liệu:** hỗ trợ các tiến trình truy cập bộ dữ liệu dùng chung, phù hợp với hệ thống được tổ chức thành nhiều dịch vụ.
- **Quản lý thời hạn:** dữ liệu đệm có thể được đặt thời gian tồn tại, cập nhật hoặc loại bỏ để phù hợp với chu kỳ thay đổi của thông tin thời tiết.

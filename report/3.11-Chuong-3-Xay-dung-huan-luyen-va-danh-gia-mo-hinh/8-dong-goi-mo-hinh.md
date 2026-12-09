## 3.8. Đóng gói mô hình phục vụ tích hợp

### 3.8.1. Thành phần gói mô hình

Một mô hình phục vụ suy luận cần có đủ thông tin để tái tạo cách xử lý lúc huấn luyện. Chỉ lưu trọng số mạng không bảo đảm sử dụng đúng thứ tự biến, thang chuẩn hóa và miền tính toán. Bảng 36 tổng hợp các thành phần của gói xuất hiện tại.

**Bảng 36: Các thành phần của gói mô hình phục vụ suy luận**

| Thành phần | Nội dung | Vai trò |
|---|---|---|
| Trọng số và thông tin kiến trúc | Tham số đã học, loại mạng và tham số dựng mạng | Khôi phục đúng mô hình |
| Thông tin mô hình | Phiên bản, mục đích mô phỏng, bước thời gian, đầu vào và đầu ra | Xác định hợp đồng sử dụng |
| Thống kê chuẩn hóa | Trung bình, độ lệch chuẩn, thang phần dư, biến đổi và đơn vị | Đồng nhất tiền xử lý, hoàn nguyên |
| Dữ liệu tĩnh và tọa độ | Lưới, mặt nạ đất–biển, địa hình nếu có | Khôi phục bối cảnh không gian |
| Trường khí hậu | Trung bình từ train theo tháng và khung giờ | Dựng nền trạng thái và đối chứng |
| Thông tin huấn luyện và đánh giá | Phạm vi dữ liệu, checkpoint, chỉ số có sẵn và điều kiện chạy | Truy vết phiên bản và căn cứ sử dụng |

Định dạng xuất mặc định lưu trọng số thuần kèm thông tin dựng kiến trúc; quy trình cũng hỗ trợ dạng mô hình đã chuyển đổi khi môi trường phù hợp. Các tệp mô tả và mảng dữ liệu đi kèm thuộc cùng một gói phiên bản. Không trộn thống kê hoặc dữ liệu tĩnh giữa các lần chạy khác nhau.

### 3.8.2. Tính nhất quán giữa huấn luyện và suy luận

Dịch vụ suy luận phải sử dụng cùng danh sách biến, thứ tự kênh, phép logarit cho mưa, cách mã hóa thời gian và thang phần dư với huấn luyện. Khi thay đổi kiến trúc hoặc bổ sung tầng cao, thông tin gói phải thay đổi tương ứng. Sai khác ở các bước này có thể tạo kết quả sai ngay cả khi trọng số được nạp thành công.

Gói còn chứa tham số dựng điều kiện đầu từ trường khí hậu và dữ liệu tại các địa điểm, cùng tham số phân bố điều chỉnh theo vùng. Các tham số này phục vụ cơ chế what-if và cần được phân biệt với trọng số học của mạng. Việc hiệu chỉnh chúng có phạm vi đánh giá riêng; chương này không suy ra độ chính xác từ sự hiện diện của các giá trị cấu hình.

### 3.8.3. Kiểm tra gói và chuyển sang tích hợp

Quy trình xuất có bước nạp lại gói và thực hiện một yêu cầu mô phỏng kiểm tra. Nội dung kiểm tra nhằm phát hiện gói thiếu thành phần, mạng không tương thích hoặc đầu ra thiếu đại lượng cần thiết. Chỉ khi bước kiểm tra đã được thực thi và lưu kết quả mới có thể ghi nhận gói cụ thể đã vượt qua.

Kiểm tra đóng gói là kiểm tra tính tương thích vận hành, khác với đánh giá chất lượng khí tượng. Sau khi hoàn tất đánh giá và xuất gói, phiên bản được đăng ký để hệ thống quản lý và lựa chọn phục vụ. Cách nạp phiên bản vào máy chủ AI, gọi suy luận từ dịch vụ mô phỏng, lưu kết quả và hiển thị cho người dùng được trình bày ở Chương 4.

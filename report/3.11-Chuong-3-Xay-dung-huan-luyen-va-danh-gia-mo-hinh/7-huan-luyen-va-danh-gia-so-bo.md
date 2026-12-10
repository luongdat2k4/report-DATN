## 3.7. Huấn luyện và đánh giá sơ bộ

### 3.7.1. Quy trình huấn luyện dùng chung

Các mô hình được huấn luyện bằng Python và PyTorch, hỗ trợ GPU, lưu checkpoint và tiếp tục lần chạy trước. Hàm mất mát MSE đo sai lệch giữa phần thay đổi dự đoán và mục tiêu đã chuẩn hóa. AdamW cập nhật trọng số, kết hợp giảm learning rate theo lịch cosine và giới hạn gradient.

Quá trình học gồm hai giai đoạn: học một bước sáu giờ, sau đó tinh chỉnh ba bước bằng cách đưa kết quả dự đoán trở lại đầu vào. Thiết lập dùng chung được tổng hợp tại Bảng 32.

**Bảng 32: Thiết lập huấn luyện trong cấu hình dùng chung**

| **Thông số** | **Học một bước** | **Tinh chỉnh ba bước** |
|---|---|---|
| Số epoch tối đa | 40 | 10 |
| Batch size | 16 | 8 |
| Learning rate ban đầu | 0,001 | 0,0003 |
| Optimizer | AdamW | AdamW |
| Weight decay | 0,0001 | 0,0001 |
| Số epoch chờ dừng sớm | 6 | 4 |

Checkpoint được chọn theo sai số chuẩn hóa trên validation khi chạy chuỗi 12 bước, tổng hợp các hạn 24–72 giờ. Cách chọn này xem xét chất lượng chuỗi dài bên cạnh loss một hoặc ba bước. Các thông số thực chạy và số epoch hoàn thành được lấy từ hồ sơ của từng lần huấn luyện.

> **Ảnh cần chèn — Đồ thị huấn luyện:** Với lần chạy có log đầy đủ, vẽ train loss và validation loss theo epoch; đánh dấu giai đoạn học một bước và tinh chỉnh ba bước. Đặt điểm chọn checkpoint ở ô riêng nếu thể hiện thêm chỉ số đánh giá chuỗi dài. Ghi tên mô hình và seed; lấy đường cong từ history.json thực tế.
>
> **Tên hình:** Diễn biến hàm mất mát trên tập huấn luyện và validation theo epoch

### 3.7.2. Cách đánh giá và trình bày kết quả

Mô hình được khởi tạo từ các trạng thái lịch sử, chạy nhiều bước và đối chiếu với ERA5 cùng thời điểm. Đầu ra được hoàn nguyên về đơn vị vật lý, tổng hợp riêng theo biến, hạn và vùng Việt Nam. Persistence giữ nguyên trạng thái ban đầu và khí hậu trung bình từ tập train là hai phương án tham chiếu trong quy trình đánh giá.

Các chỉ số được trình bày tại Bảng 33. Hình đầu ra ở từng mô hình bổ sung thông tin về vị trí sai lệch và mức giữ cấu trúc trường khí tượng.

**Bảng 33: Chỉ số phục vụ đánh giá sơ bộ mô hình**

| **Chỉ số** | **Ý nghĩa** | **Cách đọc** |
|---|---|---|
| MAE | Sai số tuyệt đối trung bình | Thấp hơn là tốt hơn; cùng đơn vị đại lượng |
| RMSE | Sai số nhạy hơn với các sai lệch lớn | Thấp hơn là tốt hơn; đọc riêng từng biến, từng hạn |
| ACC | Tương quan dị thường so với khí hậu | Cao hơn thể hiện mức tương đồng tốt hơn |

Hồ sơ bàn giao ghi nhận cả bốn mô hình đã được huấn luyện và chạy thử. Bản sao biên soạn chưa kèm đầy đủ ảnh và tệp đánh giá gốc, nên chưa công bố bảng sai số hoặc kết luận mô hình tốt nhất.

### 3.7.3. Phạm vi nhận xét và hạn chế

Đánh giá trên ERA5 phản ánh khả năng tái hiện diễn biến lịch sử. Với what-if, các phép kiểm tra không điều chỉnh, thay đổi mức can thiệp và đối chiếu SHOCK–SUSTAINED giúp xem xét tính nhất quán của phản ứng. Việc SUSTAINED giữ đúng mức thay đổi còn phụ thuộc quy tắc duy trì, chưa chứng minh độ chính xác khí tượng.

Sai số có thể tích lũy khi chạy nhiều bước. Độ phân giải lưới và cách điền thiếu giới hạn mức chi tiết; nội suy theo giờ không tạo thêm thông tin khí tượng. Sau huấn luyện, trọng số, thứ tự biến và thống kê chuẩn hóa được đóng gói cùng nhau để bảo đảm suy luận sử dụng đúng cấu hình đã học.

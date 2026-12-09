## 3.5. Thiết lập và quá trình huấn luyện

### 3.5.1. Môi trường và cấu hình khởi điểm

Quy trình huấn luyện được tổ chức bằng Python và PyTorch, tách khỏi dịch vụ suy luận. Môi trường có GPU được ưu tiên cho các phép tính tensor; khi không có GPU, quy trình có thể dùng CPU theo cấu hình thiết bị. Các notebook phục vụ chạy trên môi trường máy cá nhân hoặc nền tảng có GPU, nhưng sự tồn tại của notebook chưa xác nhận phần cứng đã dùng cho một kết quả cụ thể.

Cấu hình khởi điểm gồm hai giai đoạn như Bảng 33. Các giá trị này mô tả thiết lập hiện có, không thay thế cấu hình đã hợp nhất và log của một lần chạy.

**Bảng 33: Thiết lập huấn luyện hai giai đoạn**

| Thành phần | Giai đoạn học một bước | Giai đoạn tinh chỉnh nhiều bước |
|---|---|---|
| Số bước rollout khi tính loss | 1 bước, tương ứng 6 giờ | 3 bước, tương ứng 18 giờ |
| Số epoch tối đa | 40 | 10 |
| Batch size | 16 | 8 |
| Learning rate ban đầu | 0,001 | 0,0003 |
| Optimizer | AdamW | AdamW |
| Weight decay kế thừa | 0,0001 | 0,0001 |
| Warmup | 1 epoch | Không warmup |
| Ngưỡng cắt chuẩn gradient | 1,0 | 1,0 |
| Số epoch chờ cải thiện trước dừng sớm | 6 | 4 |
| Khởi tạo | Trọng số ban đầu của kiến trúc | Checkpoint được chọn từ giai đoạn một |

Số epoch thực chạy có thể thấp hơn giới hạn do dừng sớm. Batch size cần phù hợp số biến, kích thước lưới, kiến trúc và bộ nhớ thiết bị. Nếu phải giảm batch hoặc đổi cấu hình vì thiếu bộ nhớ, thay đổi đó cần đi cùng kết quả được báo cáo.

### 3.5.2. Hàm mục tiêu

Mục tiêu học là phần chênh lệch trạng thái đã chuẩn hóa theo từng biến. Với \(R\) bước cuộn, hàm mất mát có dạng:

\[
\mathcal{L}=\frac{1}{RBCHW}\sum_{r=1}^{R}\sum_{b,c,i,j}
w_c\left[
\widehat{r}_{b,c,i,j}^{(r)}
-\frac{z_{b,c,i,j}^{\mathrm{ref},(r)}-\widehat{z}_{b,c,i,j}^{(r-1)}}{d_c}
\right]^2.
\]

Trong đó, \(B\) là số mẫu trong batch; \(C,H,W\) mô tả trạng thái; \(w_c\) là trọng số biến; \(\widehat{r}^{(r)}\) là phần dư mạng dự đoán; \(z^{\mathrm{ref},(r)}\) là trạng thái tham chiếu ở bước \(r\). Ở bước đầu, trạng thái hiện tại là dữ liệu thật; từ bước sau, trạng thái hiện tại được lấy từ chuỗi do mô hình đã tạo. Công thức tương ứng trung bình bình phương sai số phần dư có trọng số trên các bước, mẫu, biến và ô lưới.

Cấu hình mặc định dùng trọng số một cho các biến; khóa trọng số mưa cũng đang có giá trị một. Loss được tính trên toàn miền tính toán theo cách lấy trung bình các ô trong cài đặt hiện tại. Đây là đại lượng dùng tối ưu mô hình, khác với sai số theo đơn vị vật lý được báo cáo khi đánh giá.

### 3.5.3. Tối ưu và chọn checkpoint

AdamW được kết hợp với lịch learning rate dạng cosine sau giai đoạn warmup. Quy trình hỗ trợ tính toán độ chính xác hỗn hợp khi thiết bị phù hợp và cắt gradient nhằm hạn chế bước cập nhật quá lớn. Những cơ chế này hỗ trợ quá trình tối ưu; tác động cụ thể phải được xem xét qua log và độ ổn định của từng lần chạy.

Checkpoint tốt nhất được lựa chọn theo sai số rollout trên validation khi sử dụng cấu hình hiện tại. Mô hình cuộn 12 bước; phép chọn xét các hạn trong khoảng 24–72 giờ trên tối đa 64 mốc khởi tạo hợp lệ được lấy cách đều. Cách chọn này hướng đến khả năng sử dụng chuỗi dự đoán nhiều bước thay vì chỉ tối ưu kết quả ở sáu giờ.

Tiêu chí validation được chuẩn hóa theo các chỉ số và đối chứng để phục vụ lựa chọn; các chỉ số chi tiết theo biến vẫn phải được giữ để diễn giải kết quả. Tập test không tham gia cập nhật trọng số hoặc chọn checkpoint. Để tiếp tục một lần chạy bị ngắt, cần giữ đồng bộ checkpoint, cấu hình và thống kê dữ liệu của chính lần chạy đó.

### 3.5.4. Ý nghĩa của hai giai đoạn huấn luyện

Giai đoạn một giúp mô hình học biến thiên gần giữa hai trạng thái khí tượng liên tiếp. Giai đoạn hai khởi tạo từ trọng số đã chọn và tối ưu qua ba bước, trong đó sai số của trạng thái dự đoán có thể tác động đến bước tiếp theo. Batch giảm nhằm phù hợp khối lượng tính toán của chuỗi dài hơn.

Mục tiêu của tinh chỉnh nhiều bước là cải thiện hành vi khi mô hình tự sử dụng đầu ra làm đầu vào. Đây là định hướng thiết kế, chưa phải kết luận rằng mọi kiến trúc đều cải thiện sau tinh chỉnh. Khi có kết quả, cần so sánh checkpoint trước và sau giai đoạn hai trên validation theo cùng điều kiện.

### 3.5.5. Dò siêu tham số và lặp thực nghiệm

Quy trình có hỗ trợ dò siêu tham số theo từng kiến trúc, giới hạn số lượt thử và thời gian học mỗi lượt. Các cấu hình ứng viên được chọn bằng validation; cấu hình được lựa chọn sau dò cần được lưu đầy đủ trước khi huấn luyện và đánh giá cuối cùng. Những tham số không thuộc kiến trúc đang xét không được coi là thay đổi có hiệu lực.

Cấu hình benchmark cho phép tối đa ba seed đối với U-Net, Attention U-Net và Swin U-Net, hai seed đối với ConvLSTM. Số seed thực chạy phải được lấy từ hồ sơ thực nghiệm. Khi tổng hợp trung bình và độ lệch chuẩn, chỉ tính từ các lần chạy hoàn thành và công bố số lượng đi kèm.

Ngoài kiến trúc, thời gian train của Swin U-Net hiện khác các mô hình còn lại như mục 3.2 đã nêu. Vì vậy, một đợt so sánh kiểm soát cần thống nhất giai đoạn dữ liệu và ngân sách dò; nếu chưa làm được, phải báo rõ điều kiện riêng của mỗi phương án. Không dùng tuyên bố “cùng dữ liệu, cùng ngân sách” khi hồ sơ thực tế chưa đáp ứng.

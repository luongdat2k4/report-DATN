## 3.7. Huấn luyện và đánh giá sơ bộ

### 3.7.1. Quy trình huấn luyện dùng chung

Các mô hình được huấn luyện bằng Python và PyTorch, hỗ trợ GPU, lưu checkpoint và tiếp tục lần chạy trước. Hàm mất mát MSE đo sai lệch giữa phần thay đổi dự đoán và mục tiêu đã chuẩn hóa. AdamW cập nhật trọng số, kết hợp giảm learning rate theo lịch cosine và giới hạn gradient.

Quá trình học gồm hai giai đoạn: học một bước sáu giờ, sau đó tinh chỉnh ba bước bằng cách đưa kết quả dự đoán trở lại đầu vào. Thiết lập dùng chung được tổng hợp tại Bảng 3.3.

**Bảng 3.3: Thiết lập huấn luyện trong cấu hình dùng chung**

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
*Hình 3.8: Diễn biến hàm mất mát trên tập huấn luyện và validation theo epoch*

### 3.7.2. Kết quả so sánh bốn mô hình

Mô hình được khởi tạo từ các trạng thái lịch sử, chạy nhiều bước và đối chiếu với ERA5 cùng thời điểm. Đầu ra được hoàn nguyên về đơn vị vật lý, tổng hợp riêng theo biến, hạn và vùng Việt Nam. Persistence giữ nguyên trạng thái ban đầu và khí hậu trung bình từ tập train là hai phương án tham chiếu trong quy trình đánh giá.

Các chỉ số được trình bày tại Bảng 3.4. Hình đầu ra ở từng mô hình bổ sung thông tin về vị trí sai lệch và mức giữ cấu trúc trường khí tượng.

**Bảng 3.4: Chỉ số phục vụ đánh giá sơ bộ mô hình**

| **Chỉ số** | **Ý nghĩa** | **Cách đọc** |
|---|---|---|
| MAE | Sai số tuyệt đối trung bình | Thấp hơn là tốt hơn; cùng đơn vị đại lượng |
| RMSE | Sai số nhạy hơn với các sai lệch lớn | Thấp hơn là tốt hơn; đọc riêng từng biến, từng hạn |
| ACC | Tương quan dị thường so với khí hậu | Cao hơn thể hiện mức tương đồng tốt hơn |

Trên tập validation năm 2022 cho lãnh thổ Việt Nam, mô hình được chọn theo trung bình tỉ số RMSE mô hình trên RMSE persistence của sáu chỉ số tại các hạn 24–72 giờ. Tỉ số càng nhỏ cho thấy kết quả càng tốt hơn mốc persistence.

**Bảng 3.5: So sánh mô hình trên tập validation**

| Mô hình | Số seed | Tỉ số | Số tham số |
|---|---:|---:|---:|
| U-Net | 1 | 0,545 | 2.090.929 |
| Swin U-Net | 1 | 0,561 | 1.248.413 |
| Attention U-Net | 3 | 0,570 ± 0,007 | 2.337.473 |
| ConvLSTM | 2 | 0,617 ± 0,002 | 950.353 |

U-Net đạt tỉ số thấp nhất và được chọn triển khai phiên bản 1.0.0. Thời gian một bước mô phỏng là 0,0058 giây, bộ nhớ GPU đỉnh 908 MB. U-Net và Swin U-Net chỉ được huấn luyện một seed, chưa dò tham số; chênh lệch chưa đủ để kết luận có ý nghĩa thống kê. U-Net không tốt nhất ở mọi chỉ số: Swin U-Net tốt hơn ở khí áp, Attention U-Net tốt hơn ở nhiệt độ hạn 24 giờ. Ở hạn 168 giờ, RMSE của nhiều mô hình lớn hơn khí hậu trung bình, cho thấy hạn chế ở hạn dài. Tập validation được dùng để chọn mô hình; tập test 2023–2024 dành cho đánh giá cuối cùng.

Ở hạn 24, 48, 72 và 168 giờ trên tập test, RMSE nhiệt độ của U-Net lần lượt là 1,417; 1,851; 2,419 và 3,202 °C; persistence tương ứng là 2,107; 2,903; 3,328 và 3,957 °C. Nguồn kết quả: `ai-engine/artifacts/benchmark_all/report/results.md` và `results.json`.


> **Bảng cần bổ sung — Kết quả trên tập test:** Lấy mục 2–5 trong `Back_End/ai-engine/artifacts/benchmark_all/report/results.md` hoặc `results.json`. Bổ sung RMSE của sáu chỉ số tại các hạn 24, 48, 72 và 168 giờ, gồm cả Persistence và Climatology; ACC của t2m và msl; CSI mưa tại ngưỡng 0,5 và 2 mm/h; và chi phí từng mô hình gồm số tham số, thời gian huấn luyện, bộ nhớ GPU đỉnh, thời gian một bước. Ghi rõ tập test 2023–2024, vùng Việt Nam, số mẫu và cách tổng hợp seed theo kết quả gốc. Các tệp kết quả này hiện chưa có trong thư mục artifacts tại máy đang biên soạn.
>
*Bảng 3.6: RMSE các chỉ số trên tập test theo hạn dự báo*

*Bảng 3.7: ACC nhiệt độ và khí áp trên tập test*

*Bảng 3.8: CSI lượng mưa theo ngưỡng trên tập test*

*Bảng 3.9: Chi phí huấn luyện và suy luận của các mô hình*

> **Ảnh cần bổ sung — Kết quả benchmark thực:** Lấy sáu hình `rmse_temp.png`, `rmse_humidity.png`, `rmse_precipitation.png`, `rmse_pressure.png`, `rmse_windSpeed.png`, `rmse_cloudCover.png`, cùng `acc_t2m.png` và `cost_vs_skill.png` từ thư mục `Back_End/ai-engine/artifacts/benchmark_all/report/`. Chọn và ghép hình theo bố cục báo cáo, ghi rõ biến, đơn vị, tập đánh giá và chú giải. Không dùng các tệp ảnh mẫu `anh/3.4` đến `anh/3.8` có nhãn “Dữ liệu giả lập”; hình loss chỉ đưa vào khi có log huấn luyện thật.
>
*Hình 3.9: RMSE nhiệt độ theo hạn dự báo*

*Hình 3.10: RMSE độ ẩm theo hạn dự báo*

*Hình 3.11: RMSE lượng mưa theo hạn dự báo*

*Hình 3.12: RMSE khí áp theo hạn dự báo*

*Hình 3.13: RMSE tốc độ gió theo hạn dự báo*

*Hình 3.14: RMSE độ phủ mây theo hạn dự báo*

*Hình 3.15: ACC nhiệt độ theo hạn dự báo*

*Hình 3.16: Chi phí và chất lượng các mô hình*

> **Lưu ý:** Các bảng và hình trên là vị trí chờ số liệu, ảnh benchmark thực tế; chỉ đưa vào bản hoàn thiện khi đã có nguồn gốc tương ứng.

### 3.7.3. Phạm vi nhận xét và hạn chế

Đánh giá trên ERA5 phản ánh khả năng tái hiện diễn biến lịch sử. Với what-if, các phép kiểm tra không điều chỉnh, thay đổi mức can thiệp và đối chiếu SHOCK–SUSTAINED giúp xem xét tính nhất quán của phản ứng. Việc SUSTAINED giữ đúng mức thay đổi còn phụ thuộc quy tắc duy trì, chưa chứng minh độ chính xác khí tượng.

Sai số có thể tích lũy khi chạy nhiều bước. Độ phân giải lưới và cách điền thiếu giới hạn mức chi tiết; nội suy theo giờ không tạo thêm thông tin khí tượng. Sau huấn luyện, trọng số, thứ tự biến và thống kê chuẩn hóa được đóng gói cùng nhau để bảo đảm suy luận sử dụng đúng cấu hình đã học.

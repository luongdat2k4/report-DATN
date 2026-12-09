## 3.2. Dữ liệu và thiết lập thực nghiệm chung

### 3.2.1. Nguồn dữ liệu và phạm vi sử dụng

Đồ án lựa chọn ERA5, bộ dữ liệu tái phân tích của Trung tâm Dự báo thời tiết hạn vừa châu Âu (ECMWF), làm nguồn trạng thái khí tượng lịch sử [3]. Dữ liệu có cấu trúc theo lưới và chuỗi thời gian, phù hợp để xây dựng mẫu học sự chuyển tiếp giữa các trạng thái. Quy trình thu thập hỗ trợ Copernicus Climate Data Store và ARCO-ERA5 trên Google Cloud; dữ liệu tải về được đưa về cùng cấu trúc xử lý.

Miền tính toán trong cấu hình là 0–35° vĩ Bắc, 90–130° kinh Đông, với khoảng cách lưới 0,25°, gồm 141 hàng và 161 cột. Phần không gian quanh Việt Nam cung cấp ngữ cảnh cho sự phát triển và dịch chuyển của trường khí tượng. Vùng đánh giá chính chỉ gồm các ô có tâm thuộc lãnh thổ Việt Nam theo mặt nạ địa lý, do đó khác với toàn miền mà mô hình tiếp nhận.

> **Cần bổ sung hình — Miền tính toán và vùng đánh giá:** bản đồ khung 0–35°N, 90–130°E, có tọa độ, chú giải và lưới 0,25°; tô riêng các ô thuộc mặt nạ Việt Nam.

Dữ liệu được tổ chức theo bước sáu giờ tại các mốc 00, 06, 12 và 18 giờ theo Giờ Phối hợp Quốc tế (UTC). Phạm vi cấu hình chung là 2010–2024; riêng Swin U-Net sử dụng khoảng train ngắn hơn. Đây là phạm vi yêu cầu của quy trình, chưa phải thống kê dữ liệu đã tải đầy đủ. Bản sao phục vụ biên soạn chưa có hồ sơ kho thực nghiệm để xác nhận nguồn tải cuối cùng, định dạng tệp thô, dung lượng, số mốc hợp lệ và số ô đánh giá.

Bảy biến bề mặt được sử dụng vừa làm trạng thái đầu vào, vừa làm mục tiêu dự đoán thông qua phần thay đổi sáu giờ. Bảng 30 mô tả ý nghĩa và phép biến đổi của từng biến; các đơn vị trong bảng là đơn vị vật lý sau chuyển đổi, trước chuẩn hóa.

**Bảng 30: Các biến bề mặt trong trạng thái mô phỏng**

| Ký hiệu | Đại lượng | Đơn vị | Vai trò | Phép biến đổi trước chuẩn hóa |
|---|---|---|---|---|
| t2m | Nhiệt độ không khí ở độ cao 2 m | °C | Đầu vào và mục tiêu | Đổi từ kelvin |
| d2m | Nhiệt độ điểm sương ở độ cao 2 m | °C | Đầu vào và mục tiêu | Đổi từ kelvin |
| u10 | Thành phần gió hướng đông ở độ cao 10 m | m/s | Đầu vào và mục tiêu | Giữ đơn vị |
| v10 | Thành phần gió hướng bắc ở độ cao 10 m | m/s | Đầu vào và mục tiêu | Giữ đơn vị |
| msl | Khí áp quy về mực nước biển | hPa | Đầu vào và mục tiêu | Đổi từ pascal |
| tp | Cường độ mưa trung bình sáu giờ | mm/h | Đầu vào và mục tiêu | Đổi lượng mưa giờ từ m sang mm, lấy trung bình sáu giờ, biến đổi logarit |
| tcc | Tổng lượng mây | % | Đầu vào và mục tiêu | Đổi từ tỉ phần |

Độ ẩm tương đối được suy ra từ nhiệt độ và điểm sương; tốc độ gió được suy ra từ hai thành phần gió. Đây là các đại lượng phục vụ khai thác và đánh giá, không phải hai kênh dự đoán độc lập bổ sung vào cấu hình bảy biến. Dữ liệu tĩnh gồm mặt nạ đất–biển và địa hình khi có; bốn đặc trưng sin, cos biểu diễn chu kỳ ngày và năm. Chúng chỉ đóng vai trò đầu vào, không phải mục tiêu học.

Quy trình còn hỗ trợ độ cao địa thế vị, nhiệt độ, hai thành phần gió và độ ẩm riêng tại mỗi mực 850 và 500 hPa. Các biến này cung cấp thông tin khí quyển tầng cao khi kho dữ liệu có đủ. Độ cao địa thế vị được biểu diễn bằng mét sau chuyển từ địa thế vị, nhiệt độ bằng °C, gió bằng m/s và độ ẩm riêng bằng g/kg sau khi nhân giá trị kg/kg với 1.000. Việc hỗ trợ 17 biến không đồng nghĩa mọi thực nghiệm đã sử dụng đủ số biến này; danh sách thực dùng phải được xác nhận từ cấu hình đã gộp và kho của từng lần chạy.

### 3.2.2. Tiền xử lý và phân chia dữ liệu

Các tệp được sắp theo thời gian, thống nhất tên chiều, thứ tự tọa độ và lưới với dữ liệu tĩnh. Sau chuyển đơn vị, dữ liệu được lấy tại các mốc sáu giờ. Riêng mưa được tính trung bình từ dữ liệu theo giờ trong cửa sổ sáu giờ kết thúc tại mỗi mốc, biểu diễn bằng mm/h. Mã tiền xử lý cho phép cửa sổ chưa đủ sáu giờ ở đầu chuỗi, nên các mốc này phải được nhận diện khi thống kê và chọn mẫu đánh giá.

Giá trị thiếu hoặc không hữu hạn được điền bằng trung bình tháng của cùng biến tại cùng ô lưới; nếu không có giá trị để tính trung bình thì thay bằng không. Cách điền này giúp tạo kho liên tục nhưng có thể làm mượt cực trị và sử dụng dữ liệu xuất hiện sau mốc đang xét. Vì vậy, khi báo cáo kết quả cần nêu phạm vi điền thiếu, số mẫu chịu ảnh hưởng và cách xử lý chúng trong đánh giá; không diễn giải tập dữ liệu đã điền thiếu như toàn bộ quan trắc nguyên vẹn.

Mưa được giới hạn không âm và biến đổi logarit trước chuẩn hóa để giảm độ chênh giữa các mức mưa. Mỗi biến sau đó được chuẩn hóa bằng trung bình và độ lệch chuẩn tính trên tập train. Phần thay đổi sáu giờ có thang chuẩn hóa riêng theo biến thiên của từng biến. Thống kê chuẩn hóa và trường khí hậu theo tháng, khung giờ chỉ được tính từ train, sau đó giữ cố định cho validation, test và suy luận. Quy tắc này áp dụng cho thống kê huấn luyện, không loại bỏ hạn chế của bước điền thiếu theo tháng đã nêu.

Phân chia chung được thực hiện theo thời gian như Bảng 31. Các khoảng bắt đầu tại 00 giờ ngày đầu năm và kết thúc tại 18 giờ ngày cuối năm theo UTC. Số mẫu chỉ có thể xác định sau khi kiểm tra tính đầy đủ, liên tục của kho và độ dài mục tiêu; chưa có số lượng được xác minh trong hồ sơ hiện tại.

**Bảng 31: Phân chia dữ liệu theo thời gian trong cấu hình chung**

| Tập dữ liệu | Khoảng thời gian | Mục đích | Số mẫu hợp lệ |
|---|---|---|---|
| Train | 2010–2021 | Học trọng số, tính chuẩn hóa và khí hậu | Chưa xác nhận từ kho thực nghiệm |
| Validation | 2022 | Chọn siêu tham số, checkpoint và dừng sớm | Chưa xác nhận từ kho thực nghiệm |
| Test | 2023–2024 | Đánh giá cuối cùng | Chưa xác nhận từ kho thực nghiệm |

Một mẫu học một bước gồm hai trạng thái cách nhau sáu giờ và trạng thái kế tiếp làm mục tiêu. Chẳng hạn, hai mốc 00 giờ và 06 giờ tạo đầu vào, còn 12 giờ là mục tiêu. Khi học ba bước, chuỗi mục tiêu là 12, 18 và 24 giờ. Mẫu chỉ hợp lệ khi toàn bộ cửa sổ nằm trong cùng tập và có đủ các mốc liên tiếp; không tạo cửa sổ vượt ranh giới train, validation hoặc test. Chỉ thứ tự mẫu trong train được xáo trộn.

Kho sau xử lý lưu trạng thái, mốc thời gian, tọa độ, dữ liệu tĩnh và danh sách biến, hỗ trợ đọc theo nhu cầu để giảm bộ nhớ. Các thống kê và thông tin chia tập được lưu cùng hồ sơ huấn luyện để có thể khôi phục đúng phép biến đổi đã sử dụng.

> **Cần bổ sung hình — Quy trình tiền xử lý và tạo mẫu:** đồng bộ lưới, đơn vị → tổng hợp sáu giờ, xử lý thiếu → chia tập → tính thống kê trên train → chuẩn hóa, tạo cửa sổ. Minh họa một mẫu một bước và một mẫu ba bước, không vượt ranh giới chia tập.

### 3.2.3. Môi trường và phương pháp huấn luyện

Quy trình được cài đặt bằng Python và PyTorch, hỗ trợ GPU, tính toán hỗn hợp độ chính xác, lưu checkpoint và tiếp tục huấn luyện. Tài liệu triển khai hướng dẫn sử dụng Colab hoặc Kaggle với GPU T4/P100. Đây là môi trường được hỗ trợ; phần cứng, bộ nhớ, hệ điều hành và phiên bản Python, PyTorch, CUDA thực dùng chưa được xác nhận từ hồ sơ lần chạy. Do đó chưa có căn cứ báo cáo thời gian huấn luyện hay mức sử dụng tài nguyên.

Huấn luyện được tổ chức thành hai giai đoạn: học một bước để nắm chuyển tiếp sáu giờ, sau đó tinh chỉnh ba bước bằng cách đưa kết quả dự đoán trở lại đầu vào. Giai đoạn sau giúp mô hình tiếp xúc với sai lệch tích lũy trong cách chạy nhiều bước. Hàm mất mát đo sai số bình phương của phần dư đã chuẩn hóa, có trọng số theo biến và tổng hợp qua mẫu, ô lưới, biến cùng các bước học. Cấu hình hiện có dùng trọng số bằng một cho các biến và tính loss trên toàn miền; chất lượng trong vùng Việt Nam được báo cáo riêng.

Optimizer chung là AdamW với weight decay 0,0001; learning rate giảm theo lịch cosine. Giai đoạn đầu có một epoch warmup, giai đoạn tinh chỉnh không có warmup. Gradient được giới hạn ở mức 1,0. Số epoch tối đa, batch size và learning rate của từng mô hình được ghi trong bảng cấu hình riêng, giúp phân biệt thiết lập kế thừa với hồ sơ thực chạy.

Checkpoint được chọn bằng sai số chuẩn hóa khi rollout trên validation. Cấu hình mặc định chạy 12 bước, tổng hợp các hạn trong khoảng 24–72 giờ trên tối đa 64 mốc khởi tạo hợp lệ. Tiêu chí chọn checkpoint khác với validation loss một bước hoặc ba bước, nên hai đại lượng cần được thể hiện riêng khi đọc đồ thị. Dừng sớm được kích hoạt nếu tiêu chí lựa chọn không cải thiện sau số epoch chờ đã đặt; checkpoint tốt nhất của giai đoạn đầu được dùng để khởi tạo giai đoạn tinh chỉnh.

Quy trình có công cụ dò siêu tham số và chạy nhiều khởi tạo ngẫu nhiên, gọi là seed. Giới hạn trong cấu hình là tối đa ba seed cho U-Net, Attention U-Net, Swin U-Net và hai seed cho ConvLSTM. Đây là ngân sách cấu hình, chưa phải số lần thực sự hoàn tất. Các phương án được lựa chọn trên validation; test được dành cho đánh giá cuối cùng, không dùng để điều chỉnh mô hình.

### 3.2.4. Phương pháp và tiêu chí đánh giá

Đánh giá lịch sử sử dụng các mốc test có đủ hai trạng thái đầu vào và chuỗi tham chiếu cho toàn bộ hạn được chấm. Vùng chính là mặt nạ Việt Nam; các hạn tổng hợp ưu tiên 24, 48 và 72 giờ. Hạn 168 giờ chỉ được báo cáo khi có lần chạy và chuỗi tham chiếu phù hợp. Mỗi kết quả phải đi cùng danh sách biến, vùng, số mốc khởi tạo và số seed hoàn tất.

Hai phương án cơ sở là **persistence**, giữ nguyên trạng thái hiện tại cho mọi hạn, và **khí hậu trung bình**, dùng trường trung bình theo tháng, khung giờ tính từ train. Mô hình và đối chứng phải dùng cùng mốc khởi tạo, mặt nạ, biến và hạn. Nếu các mô hình sử dụng khoảng train khác nhau, phạm vi tính thống kê và khí hậu cũng phải được công bố khi so sánh.

Trước khi tính sai số, trạng thái dự đoán được hoàn nguyên về đơn vị vật lý, bao gồm đảo phép biến đổi logarit của mưa. Các đại lượng suy ra như độ ẩm tương đối và tốc độ gió được tính nhất quán cho dự đoán và tham chiếu. Ý nghĩa chỉ số do bộ đánh giá hỗ trợ được tổng hợp tại Bảng 32; việc có chỉ số trong mã nguồn chưa xác nhận đã có kết quả đo.

**Bảng 32: Chỉ số và cách đọc kết quả đánh giá mô hình**

| Chỉ số | Ý nghĩa | Đơn vị và cách đọc |
|---|---|---|
| MAE | Sai lệch tuyệt đối trung bình | Cùng đơn vị với biến; thấp hơn tốt hơn |
| RMSE | Sai lệch có nhấn mạnh lỗi lớn | Cùng đơn vị với biến; thấp hơn tốt hơn |
| Độ chệch | Xu hướng dự đoán cao hoặc thấp hơn tham chiếu | Cùng đơn vị với biến; gần không tốt hơn |
| ACC | Tương quan giữa dị thường dự đoán và tham chiếu so với khí hậu | Không đơn vị; gần một thể hiện phù hợp cao |
| CSI | Mức phát hiện sự kiện có xét bỏ sót và báo sai | Không đơn vị; cao hơn tốt hơn |
| POD | Tỉ lệ sự kiện thực tế được phát hiện | Không đơn vị; cao hơn tốt hơn |
| FAR | Tỉ lệ báo sai trong các dự đoán có sự kiện | Không đơn vị; thấp hơn tốt hơn |

Đánh giá một bước hỗ trợ MAE và độ chệch; đánh giá chuỗi tập trung RMSE, ACC theo biến và hạn. Với mưa, các ngưỡng 0,1; 0,5 và 2 mm/h phục vụ kiểm tra sự kiện trong thực nghiệm, không đại diện cho cấp cảnh báo chính thức. Các ô hợp lệ trong vùng được tổng hợp với trọng số bằng nhau. Chỉ số thiếu điều kiện tính, chẳng hạn tương quan khi trường không có biến thiên, phải ghi không xác định thay vì thay bằng một giá trị có vẻ hợp lệ.

Kiểm tra what-if gồm trường hợp không điều chỉnh, thay đổi dấu hoặc độ lớn điều chỉnh, đối chiếu SHOCK với SUSTAINED và theo dõi phản ứng theo không gian, thời gian. Đồng thời cần kiểm tra giá trị không hữu hạn, tần suất chạm giới hạn và mức suy giảm khi rollout dài. Các phép kiểm tra này mô tả hành vi của mô hình trong kịch bản giả định, chưa chứng minh tác động nhân quả ngoài thực tế.

Chi phí thực thi được đo trên cùng thiết bị và cấu hình đầu vào. Thời gian một bước suy luận phải tách khỏi thời gian toàn phiên, vì toàn phiên còn gồm dựng điều kiện đầu, chạy hai chuỗi, lấy chênh lệch và nội suy. Chỉ so sánh thời gian, bộ nhớ hoặc số tham số khi đã có phép đo; không suy ra hiệu năng từ tên kiến trúc.

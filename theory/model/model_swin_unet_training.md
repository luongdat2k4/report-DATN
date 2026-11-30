# Swin U-Net trong WeatherTwin AI

## Mô hình là gì?

Swin U-Net là mạng hình chữ U có encoder và decoder dùng các khối Swin Transformer. Self-attention diễn ra trong từng cửa sổ token. Các khối kế tiếp dịch cửa sổ để thông tin truyền qua ranh giới cũ, rồi nhiều tầng độ phân giải mở rộng phạm vi tương tác. Trong WeatherTwin AI, mô hình kiểm tra hiệu quả của self-attention đa tỉ lệ đối với mô phỏng thời tiết trên lưới.

### Kiến trúc trong mã nguồn

1. `patch_size=2`, `window_size=4` và 3 tầng khiến lưới được đệm lặp đến bội số 32 ở mỗi chiều. Lưới (141×161) thành (160×192). Tích chập patch embedding tạo lưới token (80×96) với 48 kênh.
2. Encoder có `depths=[2, 2, 2]` và `heads=[3, 6, 12]`. Patch merging giảm mỗi chiều còn một nửa, đồng thời tăng số kênh `48 → 96 → 192`. Trong một tầng, khối cửa sổ thường xen kẽ khối cửa sổ dịch nửa chiều rộng. Attention có độ lệch vị trí tương đối học được và mặt nạ ngăn các mép đối diện tương tác giả do phép cuộn.
3. Decoder dùng patch expanding và ghép đặc trưng từ encoder cùng độ phân giải. Sau cùng, mạng nội suy về lưới đã đệm, hợp nhất với một nhánh tích chập nông ở độ phân giải gốc, chạy head (1×1) rồi cắt về (141×161).

Cửa sổ và việc gộp patch giúp kiểm soát số cặp token cần tính attention. Nhánh tích chập nông bổ sung chi tiết tại từng ô sau khi đặc trưng được nâng mẫu.

[Xem lớp `SwinUNet`](../../../Back_End/ai-engine/models_impl/networks/swin_unet.py) · [Cấu hình `swin_unet`](../../../Back_End/ai-training/configs/swin_unet.yaml)

## Mô hình học gì từ ERA5?

Pipeline lấy dữ liệu tái phân tích ERA5 trên miền **0–35°N, 90–130°E**, bước lưới **0,25°**, tương ứng **141 × 161 ô**. Miền tính toán bao gồm Việt Nam và vùng đệm để mạng có thể học diễn biến từ khu vực lân cận. Notebook mặc định đọc ARCO-ERA5 và có tùy chọn tải qua Copernicus CDS. Tiền xử lý quy đổi đơn vị, lấy các mốc 00/06/12/18 UTC và biểu diễn mưa bằng tốc độ trung bình của 6 giờ trước mốc, tính theo mm/h.

| Nhóm đầu vào | Thành phần |
| --- | --- |
| Trạng thái khí quyển | Nhiệt độ và điểm sương ở 2 m, hai thành phần gió ở 10 m, áp suất mực biển, mưa, mây. Mỗi mực 850 và 500 hPa bổ sung độ cao địa thế vị, nhiệt độ, hai thành phần gió và độ ẩm riêng. Tổng cộng 17 biến trạng thái khi đủ hai mực. |
| Trường tĩnh | Mặt nạ đất/biển và độ cao địa hình nếu kho có dữ liệu tĩnh. |
| Thời gian | Sin và cos của ngày trong năm, sin và cos của giờ trong ngày. |

Mỗi mẫu gồm hai trạng thái liên tiếp tại `t − 6h` và `t`, cùng trường tĩnh và đặc trưng thời gian tại `t`. Với kho đầy đủ, đầu vào là `(B, 40, 141, 161)` và đầu ra là `(B, 17, 141, 161)`, với `B` là cỡ batch. Kho chỉ có 7 biến bề mặt và đủ 2 trường tĩnh cho 20 kênh vào và 7 kênh ra.

Mạng học **phần thay đổi trong 6 giờ**. Gọi `Y` là trạng thái trong không gian biến đổi, dùng `log1p` cho mưa và giữ nguyên các biến còn lại. Mạng nhận hai trạng thái `Y` đã chuẩn hóa bằng mean/std từng biến và học mục tiêu `(Y[t+6h] − Y[t]) / diff_std`. Trong mã, `diff_std` được tính bằng căn trung bình bình phương biến thiên 6 giờ trên tập train. Khi chạy, `EmulatorStepper` nhân đầu ra với `diff_std`, cộng vào trạng thái hiện tại và áp các giới hạn vật lý, ví dụ độ che phủ mây trong 0–100% và điểm sương không vượt nhiệt độ. Head được khởi tạo bằng 0 nên trạng thái ban đầu của mạng tương ứng với **persistence** (giữ nguyên trường hiện tại, trong các giới hạn vật lý).

[Notebook Colab](../../../Back_End/ai-training/notebooks/train_colab.ipynb) · [Tiền xử lý ERA5](../../../Back_End/ai-training/training/data/preprocess_era5.py) · [Bộ dữ liệu lưới](../../../Back_End/ai-training/training/datasets/gridded.py) · [EmulatorStepper](../../../Back_End/ai-engine/models_impl/emulator_core.py)

## Quy trình huấn luyện và chọn mô hình

1. **Chuẩn bị kho dữ liệu.** Notebook tải ERA5 2010–2024 rồi chạy `training.data.preprocess_era5` để tạo `data/era5_vn_6h`. Cấu hình chia theo thời gian, với train 2010–2021, validation 2022 và test 2023–2024. Toàn bộ cửa sổ của mỗi mẫu, từ khung quá khứ đến đích cuối, phải nằm trong cùng một tập. Thống kê chuẩn hóa và trường khí hậu trung bình theo tháng/khung giờ được tính từ mẫu train.
2. **Dò siêu tham số.** Notebook chạy Optuna cho tối đa 12 lượt, mỗi lượt tối đa 8 epoch trên tập train rút gọn 2018–2021, chọn theo validation 2022. Tất cả mô hình đều dò learning rate và weight decay. Riêng Swin U-Net dò `embed_dim ∈ {32, 48, 64}`, `depths ∈ {(2,2,2), (2,2,6), (2,4,2)}` và `window_size ∈ {4, 6}`. Số head mỗi tầng được suy ra theo số kênh, còn `patch_size` giữ ở 2. Kết quả dùng lại qua `best.yaml` của sweep.
3. **Giai đoạn 1.** Benchmark chạy các seed 1, 2 và 3. Mỗi seed học trước một bước 6 giờ bằng MSE của phần dư chuẩn hóa, với AdamW, warmup một epoch, learning rate giảm theo cosine và giới hạn chuẩn gradient. Cấu hình gốc dùng batch 16, tối đa 40 epoch và bật mixed precision trên CUDA. Các giá trị có thể thay đổi qua YAML hoặc tham số CLI.
4. **Giai đoạn 2.** Khởi tạo từ `best.pt` của giai đoạn 1 rồi tinh chỉnh bằng rollout 3 bước (18 giờ), dùng batch 8, learning rate `3e-4` và tối đa 10 epoch theo cấu hình mặc định. Mô hình đưa dự đoán bước trước vào bước tiếp theo và lấy trung bình loss qua ba bước. Cách này tập cho mô hình xử lý sai số do chính nó tạo ra khi chạy cuộn.
5. **Chọn checkpoint.** Trong từng giai đoạn, `train.py` dùng mặc định tối đa 64 mốc validation, cuộn 12 bước và lấy RMSE chuẩn hóa trên các hạn 24–72 giờ, trên toàn lưới và các biến trạng thái. Điểm này điều khiển việc lưu `best.pt` và dừng sớm.
6. **So sánh kiến trúc.** Benchmark cuộn mặc định 28 bước (7 ngày) trên validation và test. Báo cáo dùng mặt nạ Việt Nam khi có ô hợp lệ, so sánh RMSE, ACC và các chỉ số phát hiện mưa cùng mốc persistence và khí hậu. Tiêu chí chọn kiến trúc là trung bình tỷ số **RMSE mô hình / RMSE persistence** của 6 chỉ số bề mặt ở các hạn 24–72 giờ trên validation. Khi nhiều kiến trúc nằm trong khoảng từ điểm trung bình tốt nhất đến điểm đó cộng một độ lệch chuẩn theo seed, báo cáo ưu tiên mô hình ít tham số hơn. `winnerRun` là run có điểm validation tốt nhất trong kiến trúc được chọn. Test dùng cho báo cáo kết quả.

Có thể huấn luyện riêng Swin U-Net một bước từ thư mục `Back_End/ai-training` sau khi tạo kho ERA5.

```powershell
python -m training.train --config configs/swin_unet.yaml
```

Benchmark đo khả năng tái tạo diễn biến quan sát được trong ERA5, với điều kiện đầu lấy từ ERA5. Hiệu ứng của một thay đổi giả định trong M3 được ước tính từ hai quỹ đạo của mô hình. Pipeline huấn luyện không có nhãn ERA5 cho quỹ đạo giả định đó.

[Xem cấu hình ERA5 chung](../../../Back_End/ai-training/configs/era5_vn.yaml) · [Training](../../../Back_End/ai-training/training/train.py) · [Optuna sweep](../../../Back_End/ai-training/training/sweep.py) · [Benchmark](../../../Back_End/ai-training/training/benchmark.py) · [Đánh giá rollout](../../../Back_End/ai-training/training/rollout.py)

## Dùng để làm gì trong dự án hiện tại?

Nếu được triển khai, Swin U-Net tính hiệu ứng của điều chỉnh kịch bản bằng attention cửa sổ dịch ở nhiều độ phân giải. Vai trò của mô hình nằm ở **M3 Mô phỏng what-if**, chẳng hạn ước tính các chỉ số thời tiết theo giờ thay đổi thế nào khi tăng nhiệt độ ban đầu ở một nhóm tỉnh. Bản đồ và trang Dự báo lấy dữ liệu dự báo thông thường từ Open-Meteo.

1. `simulation-service` lấy chuỗi baseline theo tỉnh từ dự báo, dự báo lưu trữ hoặc quan trắc, rồi gửi mã phiên bản mô hình, thời gian, tọa độ tâm tỉnh và các điều chỉnh đến `POST /v1/simulate` của `ai-engine`.
2. Plugin `UNetEmulator` dựng trạng thái đầu từ khí hậu ERA5 theo tháng/khung giờ và nội suy tối ưu sai khác bề mặt tại các tỉnh. Các biến tầng cao khởi đầu từ khí hậu. Plugin trải điều chỉnh từ tâm tỉnh ra lưới rồi áp vào **hai khung điều kiện đầu**. Mạng cuộn song song quỹ đạo đối chứng và quỹ đạo đã điều chỉnh, mỗi bước 6 giờ.
3. Plugin lấy mẫu song tuyến tính tại tọa độ tỉnh và nội suy hiệu ứng về từng giờ. Nó cộng chênh lệch vào baseline cho nhiệt độ, độ ẩm, áp suất và mây. Với tốc độ gió và mưa, nó nhân baseline với tỷ số có hệ số ổn định và giới hạn. Các chỉ số thiếu baseline được trả về `null`. Nếu mọi điều chỉnh bằng 0, plugin trả kết quả theo baseline mà bỏ qua rollout.

M5 **Dữ liệu & AI** quản lý phiên bản triển khai. Sau benchmark, `training.export --run <winnerRun> --out <thu-muc-artifact>` đóng gói `model.json`, `model.pt`, `stats.json`, `static.npz` và `climatology.npz`. Định dạng mặc định là `state_dict`. Plugin dùng mục `architecture` trong manifest để dựng lớp mạng tương ứng, nên cùng một `UNetEmulator` phục vụ được cả bốn kiến trúc. Artifact đặt trong `ai-engine/artifacts/`, đăng ký với purpose `SIMULATION` rồi chuyển phiên bản qua `DRAFT → TESTING → DEPLOYED`.

**Trạng thái của bản checkout đã đọc:** Có mã nguồn và cấu hình cho Swin U-Net. Thư mục artifact chỉ có `.gitkeep` và thư mục huấn luyện chưa có `runs/`. Vì vậy, chưa có trọng số hoặc báo cáo benchmark tại checkout để xác nhận Swin U-Net đã được huấn luyện, thắng benchmark hay đang phục vụ. Khi thiếu phiên bản `SIMULATION` ở trạng thái `DEPLOYED`, mã khởi chạy phiên trả HTTP 409 `simulation.model.unavailable`.

[Plugin mô phỏng](../../../Back_End/ai-engine/models_impl/unet_emulator.py) · [Luồng chạy phiên Java](../../../Back_End/simulation-service/src/main/java/com/weather/simulation/service/impl/SimulationExecutionServiceImpl.java) · [Điều kiện khởi chạy](../../../Back_End/simulation-service/src/main/java/com/weather/simulation/service/impl/SimulationRunServiceImpl.java) · [Xuất artifact](../../../Back_End/ai-training/training/export.py) · [Đăng ký phiên bản](../../../Back_End/ai-training/training/register_model.py)

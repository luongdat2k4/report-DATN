# Quy trình Huấn luyện Mô hình ConvLSTM (Recurrent Spatiotemporal Model) trong Hệ thống WeatherTwin

## 1. Tổng quan mô hình & Triết lý thiết kế

### 1.1 Vai trò trong hệ sinh thái WeatherTwin
Trong hệ thống **WeatherTwin**, **ConvLSTM** đại diện cho họ mô hình **Hồi quy Không-Thời gian (Spatiotemporal Recurrent Neural Network)**. Trong khi các mô hình dạng tích chập thuần túy (như U-Net) coi việc đưa hai mốc thời gian $[x(t), x(t-6\text{h})]$ vào như việc xếp chồng các kênh thông tin tĩnh (channel stacking), thì ConvLSTM tiếp cận động lực học khí quyển như một **chuỗi thời gian của các trường không gian liên tục (sequential spatiotemporal process)**.

Mô hình ConvLSTM được kế thừa và tinh chỉnh từ công trình đột phá của Shi et al. (2015) (*Convolutional LSTM Network: A Machine Learning Approach for Precipitation Nowcasting*). Mục tiêu thiết kế của ConvLSTM trong WeatherTwin là:
- Duy trì **trí nhớ nội tại (internal temporal memory)** qua các trạng thái ẩn ($h_t, c_t$).
- Thay thế hoàn toàn các phép nhân ma trận toàn phần (Fully-Connected) trong tế bào LSTM tiêu chuẩn bằng **phép tích chập 2 chiều ($Conv2D$)**, từ đó vừa lưu giữ được diễn biến lịch sử khí tượng, vừa bảo toàn được cấu trúc tương quan không gian địa lý cục bộ.

### 1.2 Nguyên lý Residual Learning & Khởi tạo Persistence
Tương tự như U-Net, ConvLSTM không dự đoán trực tiếp trạng thái khí quyển tuyệt đối $x_{t+6\text{h}}$, mà dự đoán **phần dư biến thiên chuẩn hóa 6 giờ** $\Delta \tilde{x}_{t+6\text{h}}$:
$$x_{t+6\text{h}} = x_t + \sigma_{\Delta} \odot \mathcal{F}_{\text{ConvLSTM}}\Big(\mathbf{S}_{t-6\text{h}}, \mathbf{S}_t\Big)$$

Trong đó mỗi khung thời gian $\mathbf{S}_\tau = [x_\tau \mid s \mid \tau_\tau]$ chứa trạng thái khí quyển, đặc trưng tĩnh địa hình và vector mã hóa chu kỳ thiên văn. Tầng tích chập xuất tín hiệu cuối cùng (`head`) được khởi tạo bằng $0$ ($\mathbf{W}=0, \mathbf{b}=0$), giúp mạng nơ-ron luôn khởi hành an toàn từ mốc dự báo quán tính (**Persistence baseline**) và hội tụ ổn định mà không bị bùng nổ gradient trong quá trình lan truyền ngược qua thời gian (BPTT).

---

## 2. Kiến trúc mạng ConvLSTM chi tiết & Cơ sở toán học

### 2.1 Sơ đồ dòng dữ liệu thời gian (Sequential Dataflow)

```
Đầu vào tổng hợp x: (B, 20, 141, 161)
  │
  ├─ Tách thành 2 khung thời gian liên tiếp (Sequence Length = 2):
  │    Khung 0 (Quá khứ t-6h): S_{t-6h} = [state(t-6h) | static | time(t-6h)]  ── (B, 13, 141, 161)
  │    Khung 1 (Hiện tại t)  : S_{t}     = [state(t)    | static | time(t)]     ── (B, 13, 141, 161)
  │
  ▼
[Spatial Downsampling Encoder] (Conv 3x3, Stride = 2, GroupNorm, SiLU)
  │ Giảm độ phân giải không gian: (141, 161) ──► (71, 81) để tối ưu bộ nhớ
  │
  ├──► z_0 = Encode(S_{t-6h}) ──► (B, 64, 71, 81)
  │      │
  │      ▼
  │   [ConvLSTM Stack - Layer 1 & 2] (tích hợp trạng thái c_0, h_0)
  │      │
  │      ▼
  └──► z_1 = Encode(S_{t})    ──► (B, 64, 71, 81)
         │
         ▼
      [ConvLSTM Stack - Layer 1 & 2] (cập nhật trạng thái c_1, h_1)
         │
         ▼ Trạng thái ẩn cuối cùng: h_1 ──► (B, 64, 71, 81)
         │
         ▼
[Bilinear Upsampling] ──► Khôi phục không gian (B, 64, 141, 161)
  │
  ▼
[Skip Connection từ Khung hiện tại]: Concat([h_1_up, S_{t}]) ──► (B, 64 + 13 = 77, 141, 161)
  │
  ▼
[Decoder: Conv 3x3, GroupNorm, SiLU] ──► (B, 64, 141, 161)
  │
  ▼
[Head: Conv 1x1, W=0, b=0]           ──► (B, 7, 141, 161) [Phần dư chuẩn hóa 6 giờ]
```

### 2.2 Công thức Toán học của Tế bào ConvLSTM (`ConvLSTMCell`)

Tại mỗi bước thời gian $\tau \in \{0, 1\}$, một tế bào ConvLSTM bậc $k$ nhận tín hiệu đầu vào không gian $\mathbf{Z}_\tau \in \mathbb{R}^{B \times C_{\text{in}} \times H' \times W'}$ cùng trạng thái ẩn $\mathbf{H}_{\tau-1} \in \mathbb{R}^{B \times C_{\text{hidden}} \times H' \times W'}$ và trạng thái ô nhớ $\mathbf{C}_{\tau-1} \in \mathbb{R}^{B \times C_{\text{hidden}} \times H' \times W'}$ từ bước trước:

$$\mathbf{A}_\tau = \text{Conv}_{3\times3}\left(\Big[\mathbf{Z}_\tau, \mathbf{H}_{\tau-1}\Big]\right) + \mathbf{b}$$
Tích chập tổng hợp này có số kênh xuất là $4 \times C_{\text{hidden}}$, sau đó được tách (`chunk`) thành 4 cổng điều khiển:
$$\Big[\mathbf{i}_\tau, \mathbf{f}_\tau, \mathbf{o}_\tau, \mathbf{g}_\tau\Big] = \text{split}\big(\mathbf{A}_\tau\big)$$

Hệ phương trình trạng thái của tế bào:
$$\mathbf{i}_\tau = \sigma(\mathbf{i}_\tau) \quad \text{(Cổng vào - Input Gate: Quyết định lượng thông tin mới nạp vào)}$$
$$\mathbf{f}_\tau = \sigma(\mathbf{f}_\tau) \quad \text{(Cổng quên - Forget Gate: Quyết định lượng thông tin lịch sử cần xóa)}$$
$$\mathbf{g}_\tau = \tanh(\mathbf{g}_\tau) \quad \text{(Tín hiệu ứng viên - Candidate State: Động lực học thời tiết mới)}$$
$$\mathbf{C}_\tau = \mathbf{f}_\tau \odot \mathbf{C}_{\tau-1} + \mathbf{i}_\tau \odot \mathbf{g}_\tau \quad \text{(Cập nhật ô nhớ dài hạn)}$$
$$\mathbf{o}_\tau = \sigma(\mathbf{o}_\tau) \quad \text{(Cổng xuất - Output Gate: Lọc thông tin đưa ra trạng thái ẩn)}$$
$$\mathbf{H}_\tau = \mathbf{o}_\tau \odot \tanh(\mathbf{C}_\tau) \quad \text{(Trạng thái ẩn không gian ngắn hạn)}$$

Trong đó:
- $\sigma(z) = \frac{1}{1 + e^{-z}}$ là hàm kích hoạt Sigmoid đưa giá trị về $(0, 1)$.
- $\odot$ biểu thị phép nhân Hadamard (nhân từng phần tử tương ứng theo kênh và tọa độ không gian).
- Kernel tích chập sử dụng kích thước $3 \times 3$, padding $1$ để giữ nguyên chiều không gian $(H', W')$.

### 2.3 Cơ chế Tối ưu hóa Bộ nhớ: Hạ mẫu Không gian (Spatial Downsampling)
Tế bào ConvLSTM yêu cầu lưu trữ toàn bộ bản đồ đặc trưng của các cổng $\mathbf{i}, \mathbf{f}, \mathbf{o}, \mathbf{g}$ trong bộ nhớ GPU phục vụ lan truyền ngược BPTT. Nếu giữ nguyên kích thước gốc $141 \times 161$ trên lưới ERA5, lượng VRAM tiêu thụ sẽ vượt quá 16 GB ngay cả với batch size nhỏ.

Do đó, ConvLSTMNet thiết kế tầng **Spatial Encoder hạ mẫu**:
$$\mathbf{Z}_\tau = \text{SiLU}\Big(\text{GroupNorm}\big(\text{Conv}_{3\times3, s=2}(\mathbf{S}_\tau)\big)\Big)$$
- Sải bước $\text{stride}=2$ giúp giảm số điểm ảnh từ $141 \times 161 = 22.701$ xuống $71 \times 81 = 5.751$ điểm ảnh (**tiết kiệm ~75% bộ nhớ đệm và số phép tính FLOPs** trong vòng lặp hồi quy).
- Sau khi ConvLSTM hoàn tất chuỗi thời gian, nhánh giải mã sử dụng `F.interpolate` nội suy song tuyến tính để phóng đại bản đồ đặc trưng trở lại $141 \times 161$.
- Đồng thời, một đường truyền tắt (**skip connection**) đưa trực tiếp khung thời gian hiện tại $\mathbf{S}_t$ vào tầng giải mã:
  $$\mathbf{D} = \text{SiLU}\Big(\text{GroupNorm}\big(\text{Conv}_{3\times3}\left(\Big[\mathbf{H}_{\text{up}}, \mathbf{S}_t\Big]\right)\big)\Big)$$
  giúp mạng không làm mất các chi tiết địa hình hoặc gradient khí áp cục bộ ở độ phân giải gốc.

---

## 3. Quy cách Dữ liệu & Tiền xử lý

### 3.1 Cấu trúc Không gian & Biến Trạng thái
- **Miền tính toán**: Tọa độ $0^\circ - 35^\circ\text{N}$, $90^\circ - 130^\circ\text{E}$, lưới $141 \times 161$ điểm.
- **Tập biến bề mặt $C=7$**: Nhiệt độ 2m (`t2m`), Điểm sương 2m (`d2m`), Gió ngang (`u10`), Gió dọc (`v10`), Khí áp mực biển (`msl`), Lượng mưa 6h (`tp`), Độ phủ mây (`tcc`).
- **Biến tĩnh $s$**: Mặt nạ đất biển (`lsm`) và Độ cao địa thế (`z`) ($2$ kênh).
- **Đặc trưng thời gian $\tau$**: Sin/Cos của ngày trong năm (DOY) và giờ trong ngày (HOD) ($4$ kênh).

### 3.2 Tách khung tuần tự (Sequential Frame Packaging)
Khác với U-Net nhận một tensor phẳng $(B, 20, H, W)$, bộ tạo mẫu (`EmulatorStepper`) của ConvLSTM tự động phân rã tensor thành chuỗi 2 bước:
1. `curr`: Các kênh $[0:7]$ của tensor $\to x_t$.
2. `prev`: Các kênh $[7:14]$ của tensor $\to x_{t-6\text{h}}$.
3. `extra`: Các kênh $[14:20]$ gồm biến tĩnh và thời gian $\to [s, \tau_t]$.
4. Ghép thành chuỗi đầu vào tuần tự:
   $$\text{Frame } 0 = \Big[x_{t-6\text{h}}, s, \tau_{t-6\text{h}}\Big] \in \mathbb{R}^{B \times 13 \times 141 \times 161}$$
   $$\text{Frame } 1 = \Big[x_t, s, \tau_t\Big] \in \mathbb{R}^{B \times 13 \times 141 \times 161}$$

Mọi biến đều được xử lý phi tuyến ($log1p$ cho $tp$) và chuẩn hóa Z-score dựa trên thống kê tập Train (`stats.json`). Đầu ra qua bước cuộn luôn được kẹp giới hạn vật lý nghiêm ngặt ($d2m \le t2m$, $tp \ge 0$, $0 \le tcc \le 100$).

---

## 4. Chi tiết Quy trình Huấn luyện 2 Giai đoạn (Two-Stage Pipeline)

Huấn luyện ConvLSTM đòi hỏi kiểm soát chặt chẽ hiện tượng triệt tiêu hoặc bùng nổ gradient theo thời gian (vanishing/exploding gradients through time).

```mermaid
flowchart TD
    A["Kho dữ liệu GriddedStore ERA5 6h (2010-2024)"] --> B["Dò siêu tham số Optuna (TPE)<br/>(Ngân sách giới hạn: 6 trials, 8 epochs)"]
    B --> C["Tạo best.yaml: hidden_channels=64, layers=2, lr=1e-3"]
    C --> D["Giai đoạn 1: Huấn luyện đơn bước (rollout_steps=1)<br/>Epochs=40, Batch=16, AdamW, AMP<br/>Duyệt chuỗi Frame 0 -> Frame 1"]
    D --> E{"Đánh giá Rollout Score (24-72h)<br/>trên tập Val 2022"}
    E --> F["Lưu checkpoint xuất sắc nhất: best.pt (Giai đoạn 1)"]
    F --> G["Giai đoạn 2: Tinh chỉnh cuộn tự hồi quy (rollout_steps=3)<br/>Init-from best.pt, Batch=8, LR=3e-4, Epochs=10<br/>BPTT 2 tầng qua 3 bước thời gian liên tiếp"]
    G --> H{"Kiểm tra Rollout Val Score"}
    H --> I["Hoàn thiện mô hình (best.pt)"]
    I --> J["Đánh giá Test 2023-2024 (2 seeds)<br/>Xuất artifact weathertwin-convlstm-1.0.0"]
```

### 4.1 Phân chia Dữ liệu
- **Train (2010–2021)**: 12 năm dữ liệu lịch sử liên tục.
- **Validation (2022)**: 1 năm dùng để theo dõi suy giảm hàm mất mát và kích hoạt Early Stopping.
- **Test (2023–2024)**: 2 năm kiểm thử độc lập cho báo cáo tổng kết.

### 4.2 Giai đoạn 1: Huấn luyện Đơn bước (Single-Step Training)
- **Thiết lập**: `rollout_steps = 1`.
- **Đầu vào**: Nhận Frame 0 ($t-6\text{h}$) và Frame 1 ($t$), xuất phần dư dự báo cho mốc $t+6\text{h}$.
- **Hàm mất mát**:
  $$\mathcal{L} = \frac{1}{C} \sum_{c=1}^{C} w_c \cdot \left\| \hat{\Delta x}_c - \frac{x_{t+6\text{h}, c} - x_{t, c}}{\text{diff\_std}_c} \right\|_2^2$$
- **Bộ tối ưu & Lịch trình tốc độ học**:
  - **AdamW**: Tốc độ học cơ sở $\eta = 10^{-3}$, suy giảm trọng số $\lambda = 10^{-4}$.
  - **Warmup & Cosine Annealing**: Tuyến tính tăng dần trong 1 epoch đầu, sau đó hạ dần theo hàm cosine qua 40 epochs.
  - **Gradient Clipping**: Khống chế chuẩn đạo hàm ở mức $1.0$ (`torch.nn.utils.clip_grad_norm_`). Đối với ConvLSTM, bước này cực kỳ trọng yếu nhằm ngăn ngừa bùng nổ đạo hàm của các cổng LSTM khi ma trận chuyển trạng thái bắt đầu tích lũy.
  - **Automatic Mixed Precision (AMP)**: Sử dụng `torch.cuda.amp.autocast` kết hợp `GradScaler` để bảo vệ độ chính xác dấu phẩy động của các hàm phi tuyến `sigmoid` và `tanh`.
  - Batch size: 16.

### 4.3 Giai đoạn 2: Tinh chỉnh Cuộn Đa bước (Multi-Step Rollout Fine-Tuning)
Vì ConvLSTM sở hữu cơ chế nhớ trạng thái, khi chuyển sang chế độ tự hồi quy dài hạn (cuộn từ 24h đến 168h), các trạng thái ẩn $\mathbf{H}$ và ô nhớ $\mathbf{C}$ nếu chỉ học 1 bước sẽ rất dễ bị bão hòa hoặc suy biến (trôi dần về các giá trị cực biên $\pm 1$).

Giai đoạn 2 thực hiện cuộn $R = 3$ bước ($3 \times 6\text{h} = 18\text{ giờ}$):
$$\mathcal{L}_{\text{rollout}} = \frac{1}{3} \sum_{r=1}^{3} \mathcal{L}_{\text{step}}^{(r)}$$
- Tại bước $r=1$: Mạng nhận $x_{t-6\text{h}}$ và $x_t$, sinh $\hat{x}_{t+6\text{h}}$.
- Tại bước $r=2$: Mạng nhận $x_t$ và $\hat{x}_{t+6\text{h}}$, sinh $\hat{x}_{t+12\text{h}}$. Trạng thái ẩn được khởi tạo lại hoặc tiếp nối từ bước trước.
- Tại bước $r=3$: Mạng nhận $\hat{x}_{t+6\text{h}}$ và $\hat{x}_{t+12\text{h}}$, sinh $\hat{x}_{t+18\text{h}}$.
- Gradient được lan truyền ngược xuyên suốt cả 3 bước cuộn (Long-horizon BPTT).
- **Cấu hình tinh chỉnh**: Kế thừa `--init-from best.pt` của Giai đoạn 1; Giảm batch size xuống 8; Giảm tốc độ học xuống $3 \times 10^{-4}$; Epochs = 10; Patience = 4.

---

## 5. Dò Siêu tham số & Quy chế Thi đấu Benchmark Riêng biệt

### 5.1 Cấu hình Dò Siêu tham số (`configs/convlstm.yaml` & `training/sweep.py`)
Do chi phí tính toán tuần tự của ConvLSTM lớn hơn đáng kể so với CNN và Transformer, hệ thống áp dụng cơ chế **Huấn luyện nhẹ (Lightweight Benchmark)**:
- Ngân sách dò thông số bằng Optuna TPE được rút ngắn xuống **6 lượt thử** (`trials: 6`) thay vì 12 lượt như các mạng khác:
  - `model.hidden_channels`: Chọn trong $\{32, 64, 96\}$.
  - `model.layers`: Số tầng ConvLSTM xếp chồng trong khoảng $[1, 3]$.
  - `train.lr`: Khoảng logarit $[2 \times 10^{-4}, 3 \times 10^{-3}]$.
  - `train.weight_decay`: Chọn trong $\{10^{-5}, 10^{-4}, 10^{-3}\}$.

### 5.2 Quy chế Hạt giống Đánh giá (Max Seeds = 2)
Trong vòng chung kết so sánh mô hình (`training.benchmark run`):
- Các mô hình CNN và Transformer được chạy trên 3 seed ngẫu nhiên (`seeds: 1, 2, 3`).
- Riêng ConvLSTM được giới hạn ở **tối đa 2 seed** (`benchmark.max_seeds: 2` trong `configs/convlstm.yaml`) để đảm bảo không làm tắc nghẽn tài nguyên GPU Colab/Kaggle, trong khi vẫn cung cấp đủ dữ liệu phương sai (mean ± std) phục vụ nghiên cứu học thuật.

---

## 6. Đóng gói Artifact & Vận hành Phục vụ (Serving Engine)

### 6.1 Cấu trúc Artifact Xuất xưởng
Sau khi huấn luyện thành công, mô hình được đóng gói vào thư mục artifact:
```
ai-engine/artifacts/weathertwin-convlstm-1.0.0/
├── model.pt           # Trọng số ConvLSTMNet PyTorch
├── model.json         # Manifest quy định architecture.type = "convlstm", hidden_channels, layers...
├── stats.json         # Tham số chuẩn hóa z-score và log1p
├── static.npz         # Bản đồ địa hình và đất biển
├── climatology.npz    # Trường khí hậu 48 slot
└── metrics.json       # Chỉ số sai số đánh giá độc lập
```

### 6.2 Tích hợp với `UNetEmulator` và Khung Mô phỏng What-If
Mặc dù mang tên `UNetEmulator`, bộ phục vụ tại `ai-engine` được thiết kế theo mẫu giao diện trừu tượng (**Polymorphic Factory Pattern**). Khi nạp `model.json`, hệ thống đọc trường `architecture.type: "convlstm"` và khởi tạo lớp `ConvLSTMNet` thông qua hàm dựng `build_network(arch)`:
- Khởi tạo điều kiện biên ban đầu qua phép đồng hóa **Optimal Interpolation (OI)** từ dữ liệu quan trắc Open-Meteo của 34 tâm tỉnh.
- Chạy song song hai chuỗi tiến triển:
  - Bản đối chứng (Control Run) không áp nhiễu.
  - Bản kịch bản (Scenario Run) áp nhiễu Gaussian tại tỉnh chỉ định.
- Lấy chênh lệch phản thực tế:
  $$\Delta \mathbf{Y}(t) = \mathbf{X}'_{\text{ConvLSTM}}(t) - \mathbf{X}_{\text{ConvLSTM}}(t)$$
  và cộng vào đường dự báo cơ sở của Open-Meteo, loại trừ triệt để sai số thiên lệch (bias) của mạng hồi quy.

---

## 7. Đánh giá Ưu nhược điểm & Hồ sơ Kỹ thuật

| Tiêu chí | Thông số kỹ thuật của ConvLSTM |
|---|---|
| **Họ kiến trúc** | Mạng nơ-ron hồi quy không-thời gian (Spatiotemporal Recurrent CNN) |
| **Số lượng tham số** | ~1.420.000 tham số (với `hidden_channels=64`, `layers=2`) |
| **Dung lượng Checkpoint** | ~5.8 MB |
| **Bộ nhớ GPU khi train (Peak VRAM)** | ~5.8 GB (Giai đoạn 1, batch 16); **~13.2 GB** (Giai đoạn 2, batch 8, rollout 3) |
| **Thời gian huấn luyện** | ~1 giờ 45 phút trên GPU Nvidia T4 (chậm nhất trong 4 mô hình) |
| **Tốc độ suy luận (Inference Latency)** | **~65 ms / bước 6h** trên CPU; **~12 ms / bước** trên GPU |
| **Độ ổn định cuộn 7 ngày (168h)** | **Khá**; tuy nhiên khi cuộn vượt quá 96 giờ, các cổng tế bào có xu hướng làm mờ dần (over-smoothing) các cực trị khí tượng |
| **Ưu điểm nổi bật** | Mô hình hóa trực tiếp sự phụ thuộc thời gian thông qua trạng thái ẩn; nắm bắt tốt quán tính chuyển động của hoàn lưu gió và hoàn lưu áp |
| **Nhược điểm** | Tính toán tuần tự từng khung hình (không thể song song hóa dọc theo trục thời gian); tiêu tốn bộ nhớ VRAM lớn khi cuộn dài; tốc độ huấn luyện và suy luận chậm hơn đáng kể so với U-Net |

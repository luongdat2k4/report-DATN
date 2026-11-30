# Quy trình Huấn luyện Mô hình U-Net Attention (Hybrid CNN + Transformer) trong Hệ thống WeatherTwin

## 1. Tổng quan mô hình & Triết lý thiết kế

### 1.1 Vai trò trong hệ sinh thái WeatherTwin
Trong hệ thống **WeatherTwin**, **U-Net Attention** (`UNetAttention`) đại diện cho trường phái kiến trúc **Lai ghép (Hybrid Architecture)** kết hợp sức mạnh giữa Mạng nơ-ron Tích chập (CNN) và Bộ biến đổi Tự chú ý (Transformer Encoder). 

Mục tiêu cốt lõi của mô hình trong Module Mô phỏng What-If (Module 3) là giải quyết một mâu thuẫn kinh điển trong mô phỏng khí quyển:
1. **Tính cục bộ sắc nét (Local Inductive Bias)**: Các quá trình thời tiết vi mô và quy mô vừa (mesoscale) như mây đối lưu, lượng mưa dông cục bộ, hiệu ứng chắn gió của dãy Trường Sơn đòi hỏi mô hình phải có khả năng xử lý chi tiết không gian độ phân giải cao và tính bất biến tịnh tiến của phép tích chập $3 \times 3$.
2. **Tương tác toàn cầu quy mô lớn (Global Teleconnections)**: Khí quyển là một trường liên tục quy mô hành tinh. Một khối không khí lạnh cực đới di chuyển từ Siberia xuống phía Bắc Việt Nam, hoặc một cơn bão hình thành ngoài khơi Tây Thái Bình Dương tiến vào Biển Đông đòi hỏi mô hình phải có **trường tiếp nhận vô hạn (global receptive field)** để các điểm lưới cách xa nhau hàng nghìn kilomet có thể "giao tiếp" trực tiếp với nhau ngay trong một bước tính 6 giờ.

U-Net Attention giải quyết mâu thuẫn này bằng cách: **Giữ nguyên cấu trúc mã hóa – giải mã phân cấp của U-Net ở các tầng độ phân giải cao, và cấy ghép các khối Transformer Encoder đa đầu (Multi-Head Self-Attention) tại tầng đáy (Bottleneck)**.

### 1.2 Nguyên lý Residual Learning & Giữ sạch Đặc trưng Vị trí
U-Net Attention tuân thủ chặt chẽ công thức dự đoán phần dư chuẩn hóa 6 giờ:
$$x_{t+6\text{h}} = x_t + \sigma_{\Delta} \odot \mathcal{F}_{\text{Hybrid}}\Big(x_t, x_{t-6\text{h}}, s, \tau_t\Big)$$
Đặc biệt, lớp tích chập điểm cuối cùng (`head`) được khởi tạo bằng $0$ ($\mathbf{W}=0, \mathbf{b}=0$), bắt đầu từ mốc **Persistence**. 

Tại tầng đáy, biến đổi Transformer chỉ tính toán **độ lệch gia số ($\Delta_{\text{Transformer}}$)** và cộng ngược vào đặc trưng nguyên bản, đồng thời loại bỏ mã hóa tọa độ sin/cos trước khi chuyển sang nhánh giải mã, tránh gây nhiễu loạn tọa độ tuyệt đối cho các tầng tích chập giải mã phía sau.

---

## 2. Kiến trúc mạng U-Net Attention chi tiết & Cơ sở toán học

### 2.1 Sơ đồ khối tổng thể (Hybrid Architecture Flowchart)

```
Đầu vào: (B, 20, 141, 161)
  │
  ▼
[Replication Padding] ──► (B, 20, 144, 168) (Đệm biên bội số của 8)
  │
  ▼
[Stem Block: ConvBlock] ──► (B, 32, 144, 168)  ───────────────────────────────┐ (Skip 0)
  │                                                                           │
  ▼ [Down 0: Strided Conv 3x3 s=2] ──► (B, 32, 72, 84)                        │
  ▼ [Enc 0: ConvBlock]             ──► (B, 64, 72, 84)  ───────────────────┐  │ (Skip 1)
  │                                                                        │  │
  ▼ [Down 1: Strided Conv 3x3 s=2] ──► (B, 64, 36, 42)                     │  │
  ▼ [Enc 1: ConvBlock]             ──► (B, 128, 36, 42) ───────────────┐   │  │ (Skip 2)
  │                                                                     │   │  │
  ▼ [Down 2: Strided Conv 3x3 s=2] ──► (B, 128, 18, 21)                  │   │  │
  ▼ [Enc 2: ConvBlock]             ──► (B, 256, 18, 21)                  │   │  │
  │                                                                     │   │  │
  ▼═════════════════════════════════════════════════════════════════════▼═══│══│══
  ║              BOTTLENECK TRANSFORMER ENCODER (TẦNG ĐÁY)              ║   │  │
  ║                                                                     ║   │  │
  ║  Đặc trưng tầng đáy: C=256, H=18, W=21 ──► N = 18 x 21 = 378 tokens ║   │  │
  ║  tokens = Flatten(x) + SinCos_Position_2D(18, 21, 256)              ║   │  │
  ║                                                                     ║   │  │
  ║  [TransformerEncoder: 2 blocks, 4 heads, Pre-LN, GELU, MLP_ratio=2] ║   │  │
  ║  tokens_out = Encoder(tokens)                                       ║   │  │
  ║  delta = tokens_out - tokens                                        ║   │  │
  ║  x_bottleneck = x + Reshape(delta)                                  ║   │  │
  ╚═════════════════════════════════════════════════════════════════════╤═══│══│══
  │                                                                     │   │  │
  ▼ [Up 2: Conv 1x1 + Bilinear Interp] ──► (B, 128, 36, 42)             │   │  │
  ▼ [Concat với Skip 2]                ──► (B, 256, 36, 42) ◄───────────┘   │  │
  ▼ [Dec 2: ConvBlock]                 ──► (B, 128, 36, 42)                 │  │
  │                                                                         │  │
  ▼ [Up 1: Conv 1x1 + Bilinear Interp] ──► (B, 64, 72, 84)                  │  │
  ▼ [Concat với Skip 1]                ──► (B, 128, 72, 84)  ◄──────────────┘  │
  ▼ [Dec 1: ConvBlock]                 ──► (B, 64, 72, 84)                     │
  │                                                                            │
  ▼ [Up 0: Conv 1x1 + Bilinear Interp] ──► (B, 32, 144, 168)                  │
  ▼ [Concat với Skip 0]                ──► (B, 64, 144, 168) ◄─────────────────┘
  ▼ [Dec 0: ConvBlock]                 ──► (B, 32, 144, 168)
  │
  ▼
[Head: Conv 1x1, W=0, b=0] ──► (B, 7, 144, 168)
  │
  ▼
[Crop về kích thước gốc]   ──► (B, 7, 141, 161) [Phần dư chuẩn hóa 6 giờ]
```

### 2.2 Mã hóa Vị trí Sin/Cos 2 Chiều (`sincos_position_2d`)
Do lưới khí tượng có kích thước không gian bất kỳ và tỷ lệ khung hình không vuông ($18 \times 21$), việc sử dụng bảng nhúng vị trí học được (learnable absolute embeddings) sẽ làm mất tính tổng quát và không thể suy luận trên các miền lưới mở rộng. 

Mô hình sử dụng hàm mã hóa vị trí toán học giải tích 2 chiều liên tục:
$$\text{Với } C = 256, \text{chia thành 4 phần bằng nhau } q = \frac{C}{4} = 64:$$
$$\omega_k = \exp\left( -k \cdot \frac{\ln(10000)}{q - 1} \right), \quad k \in [0, q-1]$$
Tại mỗi tọa độ lưới $(y, x)$ với $y \in [0, H-1], x \in [0, W-1]$:
$$\mathbf{P}_{(y, x)} = \Big[ \sin(y \cdot \boldsymbol{\omega}), \cos(y \cdot \boldsymbol{\omega}), \sin(x \cdot \boldsymbol{\omega}), \cos(x \cdot \boldsymbol{\omega}) \Big] \in \mathbb{R}^{256}$$
Vector này cung cấp đầy đủ thông tin khoảng cách tương đối và hướng địa lý (bắc-nam, đông-tây) cho cơ chế tự chú ý mà không cần học bất kỳ tham số nào.

### 2.3 Khối Transformer Encoder tầng đáy (`BottleneckTransformer`)
Tại tầng sâu nhất ($depth = 3$), trường đặc trưng có kích thước không gian $H_b = 18, W_b = 21$, tương đương với độ phân giải gộp:
$$18 \times 21 = 378 \text{ tokens (mỗi token đại diện cho một khối khí quyển } \approx 220\text{ km} \times 220\text{ km})$$
Số lượng token $N = 378$ là kích thước "vàng": đủ nhỏ để phép tính ma trận chú ý toàn phần $O(N^2) \approx 378^2 \approx 142.884$ phép tính chạy cực nhanh trên GPU mà không bị tràn bộ nhớ, nhưng đủ lớn để bao quát toàn bộ các tâm áp cao Siberia, áp thấp nhiệt đới Biển Đông và gió mùa Ấn Độ Dương.

Mỗi khối Transformer Encoder áp dụng cấu trúc **Pre-LayerNorm** chuẩn mực:
$$\mathbf{Z}' = \mathbf{Z} + \text{MHA}\Big(\text{LN}(\mathbf{Z})\Big)$$
$$\mathbf{Z}_{\text{out}} = \mathbf{Z}' + \text{MLP}\Big(\text{LN}(\mathbf{Z}')\Big)$$

Trong đó:
- $\text{MHA}$ (Multi-Head Attention): Sử dụng 4 đầu chú ý (`heads = 4`), mỗi đầu có số chiều $d_k = 256 / 4 = 64$:
  $$\text{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \text{Softmax}\left(\frac{\mathbf{Q}\mathbf{K}^T}{\sqrt{d_k}}\right)\mathbf{V}$$
- $\text{MLP}$: Mạng nơ-ron truyền thẳng 2 tầng với tỷ lệ mở rộng $\text{mlp\_ratio} = 2.0$ (kênh ẩn $= 512$) và hàm kích hoạt `GELU`:
  $$\text{MLP}(\mathbf{u}) = \mathbf{W}_2 \cdot \text{GELU}(\mathbf{W}_1 \mathbf{u} + \mathbf{b}_1) + \mathbf{b}_2$$
- **Cơ chế Tiêm phần dư Tinh khiết (Pure Residual Delta Injection)**:
  $$\Delta = \text{Encoder}(\mathbf{Z}_{\text{tokens}} + \mathbf{P}) - (\mathbf{Z}_{\text{tokens}} + \mathbf{P})$$
  $$\mathbf{X}_{\text{bottleneck}} = \mathbf{X} + \text{Reshape}_{B \times C \times H \times W}(\Delta)$$
  Bằng cách trừ đi chính $(\mathbf{Z} + \mathbf{P})$, vector mã hóa vị trí $\mathbf{P}$ bị triệt tiêu, chỉ có **thông tin tương tác động lực học liên vùng** được bổ sung vào bản đồ đặc trưng trước khi đưa sang nhánh giải mã CNN.

---

## 3. Quy cách Dữ liệu & Tiền xử lý

### 3.1 Cấu trúc Không gian & Kênh Dữ liệu
- **Miền tính toán**: Tọa độ $0^\circ - 35^\circ\text{N}$, $90^\circ - 130^\circ\text{E}$, ma trận $141 \times 161$ điểm lưới.
- **Kênh đầu vào ($C_{\text{in}} = 20$)**:
  - $x(t)$: 7 biến bề mặt (`t2m`, `d2m`, `u10`, `v10`, `msl`, `tp`, `tcc`) tại thời điểm hiện tại.
  - $x(t-6\text{h})$: 7 biến bề mặt tại thời điểm 6 giờ trước.
  - $s$: 2 biến tĩnh địa hình (`lsm` và `z`).
  - $\tau_t$: 4 kênh mã hóa chu kỳ thiên văn ($\sin/\cos$ của DOY và HOD).
- **Chuẩn hóa & Ràng buộc vật lý**:
  - Mưa được biến đổi logarit: $\tilde{tp} = \ln(1 + \max(tp, 0))$.
  - Chuẩn hóa Z-score toàn bộ các kênh theo `stats.json` của tập Train.
  - Hậu xử lý suy luận kiểm soát chặt chẽ tính hợp lệ vật lý: kẹp điểm sương $d2m \le t2m$, lượng mưa $tp \ge 0$, và độ che phủ mây $0 \le tcc \le 100\%$.

---

## 4. Chi tiết Quy trình Huấn luyện 2 Giai đoạn (Two-Stage Pipeline)

Quy trình huấn luyện U-Net Attention kết hợp huấn luyện biểu diễn cục bộ và cơ chế tự chú ý toàn cục.

```mermaid
flowchart TD
    A["Kho dữ liệu ERA5 6h (2010-2024)"] --> B["Dò siêu tham số Optuna (TPE 12 trials)<br/>Tìm base_channels, depth, attn_blocks, attn_heads"]
    B --> C["Tạo best.yaml: base_channels=32, depth=3,<br/>attn_blocks=2, attn_heads=4, lr=1e-3"]
    C --> D["Giai đoạn 1: Huấn luyện đơn bước (rollout_steps=1)<br/>Epochs=40, Batch=16, AdamW, Cosine Warmup, AMP<br/>Tối ưu trọng số CNN + Transformer Bottleneck"]
    D --> E{"Đánh giá Rollout Score (24-72h)<br/>trên tập Val 2022"}
    E --> F["Lưu checkpoint xuất sắc nhất: best.pt (Giai đoạn 1)"]
    F --> G["Giai đoạn 2: Tinh chỉnh cuộn tự hồi quy (rollout_steps=3)<br/>Init-from best.pt, Batch=8, LR=3e-4, Epochs=10<br/>BPTT qua 3 bước cuộn 6h liên tiếp"]
    G --> H{"Kiểm tra Rollout Val Score"}
    H --> I["Hoàn thiện mô hình (best.pt)"]
    I --> J["Đánh giá Test 2023-2024 (3 seeds)<br/>Xuất artifact weathertwin-unet-attn-1.0.0"]
```

### 4.1 Phân chia Tập dữ liệu theo Thời gian
- **Tập Train (2010–2021)**: 12 năm (~17.532 mẫu), dùng tính toán tham số chuẩn hóa và tối ưu trọng số.
- **Tập Validation (2022)**: 1 năm (~1.460 mẫu), dùng theo dõi hàm mất mát và Rollout Score phục vụ Early Stopping.
- **Tập Test độc lập (2023–2024)**: 2 năm (~2.920 mẫu), dùng đánh giá tổng kết cuối cùng.

### 4.2 Giai đoạn 1: Huấn luyện Đơn bước (Single-Step Training)
- **Thiết lập**: `rollout_steps = 1`.
- **Hàm mất mát (Weighted MSE Loss)**:
  $$\mathcal{L}_{\text{step}} = \frac{1}{C} \sum_{c=1}^{C} w_c \cdot \left\| \hat{\Delta x}_c - \frac{x_{t+6\text{h}, c} - x_{t, c}}{\text{diff\_std}_c} \right\|_2^2$$
  Trọng số $w_{tp} = 1.0$, các biến còn lại $1.0$.
- **Bộ tối ưu hóa**:
  - Thuật toán: **AdamW** ($\beta_1 = 0.9, \beta_2 = 0.999$, weight decay $\lambda = 10^{-4}$).
  - Tốc độ học cực đại: $\eta = 10^{-3}$.
  - Warmup tuyến tính trong 1 epoch đầu, sau đó suy giảm theo đường cong Cosine Annealing trong 40 epochs.
  - Cắt xén gradient: Chuẩn $1.0$ (`clip_grad_norm_ = 1.0`), bảo vệ các khối Transformer khỏi sốc gradient trong giai đoạn đầu huấn luyện.
  - Tăng tốc phần cứng: Kích hoạt `torch.cuda.amp.autocast` (`bfloat16` trên GPU Ampere hoặc `fp16` trên T4/P100).
  - Batch size: 16.
  - Dừng sớm: `patience = 6` epochs dựa trên chỉ số $S_{\text{rollout}}$ (cuộn 12 bước, tính hạn 24h–72h trên 64 mẫu val).

### 4.3 Giai đoạn 2: Tinh chỉnh Cuộn Đa bước (Multi-Step Rollout Fine-Tuning)
Mô hình lai CNN-Transformer có xu hướng phản ứng rất nhạy với các biến động quy mô lớn. Khi cuộn tự hồi quy nhiều bước, sự tích tụ sai số ở tầng Transformer có thể dẫn đến hiện tượng trôi khí áp toàn miền.

Giai đoạn 2 khắc phục hiện tượng này bằng cách cuộn $R = 3$ bước ($18\text{ giờ}$):
$$\mathcal{L}_{\text{rollout}} = \frac{1}{3} \sum_{r=1}^{3} \mathcal{L}_{\text{step}}^{(r)}$$
- Nạp toàn bộ trọng số từ checkpoint `best.pt` của Giai đoạn 1 (`--init-from`).
- Đạo hàm BPTT xuyên suốt qua 3 chu kỳ chạy của cả khối CNN và Transformer Bottleneck.
- Giảm batch size xuống 8 (do bộ nhớ tiêu thụ của khối Self-Attention tăng gấp 3 lần trong đồ thị tính toán mở rộng).
- Tốc độ học hạ xuống $\eta = 3 \times 10^{-4}$, không warmup, epochs = 10, patience = 4.

---

## 5. Dò Siêu tham số & Quy trình Benchmark Đa hạt giống

### 5.1 Không gian Tìm kiếm Siêu tham số (`configs/unet_attn.yaml`)
Quy trình dò tự động bằng Optuna TPE (12 lượt thử, mỗi lượt 8 epochs trên tập con 2018–2021) tìm kiếm cấu hình tối ưu:
- `model.base_channels`: Chọn trong $\{24, 32, 48\}$.
- `model.depth`: Số tầng phân cấp trong khoảng $[2, 4]$.
- `model.attn_blocks`: Số khối Transformer Encoder tại đáy trong $\{1, 2, 4\}$.
- `model.attn_heads`: Số đầu chú ý trong $\{4, 8\}$.
- `train.lr`: Khoảng logarit $[2 \times 10^{-4}, 3 \times 10^{-3}]$.
- `train.weight_decay`: Chọn trong $\{10^{-5}, 10^{-4}, 10^{-3}\}$.

Bộ thông số tốt nhất được ghi vào `best.yaml` và áp dụng cho đợt thi đấu.

### 5.2 Huấn luyện 3 Hạt giống Độc lập (Seeds: 1, 2, 3)
Nhằm đảm bảo tính khách quan và độ tin cậy khoa học cao nhất:
- U-Net Attention được huấn luyện độc lập với 3 seed (`1, 2, 3`).
- Đánh giá trên tập kiểm thử Test 2023–2024 đối với 6 chỉ số thời tiết của 34 tỉnh thành Việt Nam.
- Kết quả được tổng hợp thành bảng thống kê $\text{mean} \pm \text{std}$. Nếu U-Net Attention đạt điểm số tương đương U-Net thuần (trong biên độ 1 độ lệch chuẩn), tiêu chí tinh gọn tham số (Occam's razor) sẽ được áp dụng để đưa ra quyết định chọn lựa cuối cùng.

---

## 6. Đóng gói Artifact & Vận hành Phục vụ (Serving Engine)

### 6.1 Xuất xưởng Thư mục Artifact
Khi kết thúc huấn luyện, mô hình được đóng gói thành công:
```
ai-engine/artifacts/weathertwin-unet-attn-1.0.0/
├── model.pt           # Trọng số UNetAttention PyTorch
├── model.json         # Manifest: architecture.type = "unet_attn", attn_blocks=2, attn_heads=4...
├── stats.json         # Thông số chuẩn hóa mean, std, diff_std
├── static.npz         # Bản đồ địa thế và đất biển
├── climatology.npz    # Trường khí hậu 48 slot
└── metrics.json       # Bảng điểm sai số (RMSE, MAE, ACC) trên tập Test
```

### 6.2 Chu trình Vận hành What-If tại Runtime
Bộ phục vụ `UNetEmulator` của `ai-engine` tự động phát hiện `architecture.type: "unet_attn"`:
1. Thực hiện đồng hóa dữ liệu quan trắc qua **Optimal Interpolation (OI)** trên trường khí hậu nền.
2. Áp đặt nhiễu động kịch bản Gaussian $\delta$ tại các vùng người dùng chỉ định (ví dụ: mô phỏng một đợt sóng nhiệt $+4^\circ\text{C}$ tại khu vực Bắc Bộ).
3. Chạy cuộn song song bản đối chứng và bản kịch bản qua mô hình U-Net Attention:
   - Các tầng tích chập mô phỏng sự lan truyền của sóng nhiệt theo sườn núi và bờ biển.
   - Các khối Transformer tầng đáy lập tức phản ánh sự thay đổi khí áp ở quy mô rộng (áp thấp nóng phát triển làm chuyển hướng luồng gió mùa trên Biển Đông).
4. Thực hiện phép trừ phản thực tế:
   $$y'_{\text{prov}}(t) = \text{Baseline}_{\text{prov}}(t) + \Big[x'_{\text{attn}}(t) - x_{\text{attn}}(t)\Big]_{\text{prov}}$$
   đem lại dự báo kịch bản có tính nhất quán vật lý cao nhất.

---

## 7. Đánh giá Ưu nhược điểm & Hồ sơ Kỹ thuật

| Tiêu chí | Thông số kỹ thuật của U-Net Attention |
|---|---|
| **Họ kiến trúc** | Mạng lai ghép CNN + Transformer Encoder (Hybrid CNN-Transformer) |
| **Số lượng tham số** | ~3.150.000 tham số (với `base_channels=32`, `depth=3`, `attn_blocks=2`, `attn_heads=4`) |
| **Dung lượng Checkpoint** | ~12.8 MB |
| **Bộ nhớ GPU khi train (Peak VRAM)** | ~4.8 GB (Giai đoạn 1, batch 16); ~11.5 GB (Giai đoạn 2, batch 8, rollout 3) |
| **Thời gian huấn luyện** | ~55 phút trên GPU Nvidia T4 (15 năm dữ liệu) |
| **Tốc độ suy luận (Inference Latency)** | **~35 ms / bước 6h** trên CPU; **~6 ms / bước** trên GPU |
| **Độ ổn định cuộn 7 ngày (168h)** | **Xuất sắc**; sự kết hợp giữa liên kết tắt CNN và Transformer tầng đáy triệt tiêu hiện tượng mờ ảnh trong khi vẫn giữ cân bằng năng lượng |
| **Ưu điểm nổi bật** | Cân bằng hoàn hảo giữa khả năng trích xuất chi tiết cục bộ (nhờ CNN) và khả năng nắm bắt tương tác khí tượng tầm xa (nhờ Multi-Head Attention); chi phí tính toán tăng không đáng kể so với U-Net thuần |
| **Nhược điểm** | Cần tinh chỉnh kỹ tỷ lệ học giữa các tầng CNN và Transformer; cơ chế tự chú ý chỉ xuất hiện ở tầng đáy với độ phân giải gộp ($18 \times 21$), chưa tương tác trực tiếp ở mức độ điểm ảnh siêu mịn |

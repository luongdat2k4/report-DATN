# Quy trình Huấn luyện Mô hình U-Net (Baseline CNN Emulator) trong Hệ thống WeatherTwin

## 1. Tổng quan mô hình & Triết lý thiết kế

### 1.1 Vai trò trong hệ sinh thái WeatherTwin
Trong kiến trúc WeatherTwin, mô hình **U-Net** đóng vai trò là kiến trúc học sâu cơ sở (baseline CNN model) của mạng nơ-ron mô phỏng khí quyển cục bộ (**WeatherTwin-Net**). Khác với các mô hình dự báo thời tiết truyền thống (chạy NWP toàn cầu như IFS của ECMWF hoặc GFS của NOAA) hay dữ liệu dự báo thương mại từ Open-Meteo (được dùng trực tiếp cho màn hình Bản đồ và Dự báo vị trí mà không dùng AI), U-Net trong WeatherTwin được huấn luyện phục vụ mục đích duy nhất: **Bộ mô phỏng khí quyển nhanh (Atmospheric Emulator)** dành riêng cho tính năng **Mô phỏng kịch bản What-If** (Module 3, purpose `SIMULATION`).

Mô hình trả lời bài toán:
$$\text{Nếu tại thời điểm } t_0, \text{một khu vực } R \text{ xuất hiện dị thường thời tiết } \delta \text{ (nhiệt độ, độ ẩm, gió, áp suất, mưa), thì sự nhiễu động này lan truyền, tương tác và suy giảm như thế nào trong } H \text{ giờ tới?}$$

### 1.2 Cơ sở kiến trúc & Nguyên lý Residual Learning quanh mốc Persistence
Kiến trúc U-Net được cải biên từ mô hình mạng tích chập mã hóa – giải mã kinh điển của Ronneberger et al. (2015). Trong khí tượng quy mô khu vực (synoptic and mesoscale meteorology), khí quyển tuân theo các định luật bảo toàn liên tục, trạng thái thời tiết sau 6 giờ biến đổi tương đối chậm so với trạng thái tức thời. Nếu để mạng nơ-ron học trực tiếp giá trị tuyệt đối $x_{t+6\text{h}}$, mô hình rất dễ rơi vào cực tiểu cục bộ bằng cách chỉ dự đoán giá trị trung bình hoặc lặp lại nguyên trạng thái trước (hiện tượng persistence).

Để giải quyết vấn đề này, WeatherTwin thiết kế U-Net theo nguyên lý **Residual Learning** (Học phần dư biến thiên):
$$x_{t+6\text{h}} = x_t + \sigma_{\Delta} \odot \mathcal{F}_{\theta}\Big(\tilde{x}_t, \tilde{x}_{t-6\text{h}}, s, \tau_t\Big)$$

Trong đó:
- $x_t$: Trạng thái khí quyển hiện tại (không gian biến đổi).
- $\mathcal{F}_{\theta}$: Hàm xấp xỉ mạng U-Net với bộ trọng số $\theta$.
- $\sigma_{\Delta}$: Độ lệch chuẩn của độ biến thiên 6 giờ ($\text{diff\_std}$), được tính toán độc lập trên tập huấn luyện cho từng biến.
- Đầu ra của lớp tích chập cuối cùng ($\text{head}$) được **khởi tạo toàn bộ bằng 0** ($\mathbf{W}=0, \mathbf{b}=0$). Do đó, khi bắt đầu huấn luyện ($epoch=0$), mạng tự động có output $\mathcal{F}_\theta = 0$, tương đương với mô hình dự báo quán tính hoàn hảo ($\text{Persistence}: x_{t+6\text{h}} = x_t$). Quá trình huấn luyện giúp mạng học dần các động lực học phi tuyến của khí quyển để hiệu chỉnh độ lệch này.

---

## 2. Kiến trúc mạng U-Net chi tiết & Cơ sở toán học

### 2.1 Sơ đồ khối tổng thể (Block Diagram)

```
Đầu vào: (B, 20, 141, 161) [2x7 biến state + 2 static + 4 time]
  │
  ▼
[Replicate Padding] ──► Kích thước đệm: (B, 20, 144, 168) (chia hết cho 2^depth = 8)
  │
  ▼
[Stem Block] ──► (B, 32, 144, 168)  ───────────────────────────────┐ (Skip Connection 0)
  │                                                                 │
  ▼ [Down 0: Conv 3x3 s=2] ──► (B, 32, 72, 84)                      │
  ▼ [Enc 0: ConvBlock]     ──► (B, 64, 72, 84)  ─────────────────┐ │ (Skip Connection 1)
  │                                                               │ │
  ▼ [Down 1: Conv 3x3 s=2] ──► (B, 64, 36, 42)                    │ │
  ▼ [Enc 1: ConvBlock]     ──► (B, 128, 36, 42) ───────────────┐ │ │ (Skip Connection 2)
  │                                                             │ │ │
  ▼ [Down 2: Conv 3x3 s=2] ──► (B, 128, 18, 21)                 │ │ │
  ▼ [Enc 2: ConvBlock]     ──► (B, 256, 18, 21)                 │ │ │
  │                                                             │ │ │
  ▼ [Bottleneck: Identity] ──► (B, 256, 18, 21)                 │ │ │
  │                                                             │ │ │
  ▼ [Up 2: Conv 1x1] + Interp Bilinear ──► (B, 128, 36, 42)     │ │ │
  ▼ [Concat với Skip 2]                 ──► (B, 256, 36, 42) ◄──┘ │ │
  ▼ [Dec 2: ConvBlock]                  ──► (B, 128, 36, 42)      │ │
  │                                                               │ │
  ▼ [Up 1: Conv 1x1] + Interp Bilinear ──► (B, 64, 72, 84)       │ │
  ▼ [Concat với Skip 1]                 ──► (B, 128, 72, 84)  ◄───┘ │
  ▼ [Dec 1: ConvBlock]                  ──► (B, 64, 72, 84)         │
  │                                                                 │
  ▼ [Up 0: Conv 1x1] + Interp Bilinear ──► (B, 32, 144, 168)       │
  ▼ [Concat với Skip 0]                 ──► (B, 64, 144, 168) ◄─────┘
  ▼ [Dec 0: ConvBlock]                  ──► (B, 32, 144, 168)
  │
  ▼
[Head: Conv 1x1, W=0, b=0] ──► (B, 7, 144, 168)
  │
  ▼
[Crop về kích thước gốc]   ──► (B, 7, 141, 161) [Phần dư chuẩn hóa 6 giờ]
```

### 2.2 Chi tiết từng tầng cấu trúc

#### A. Khối tích chập dư cơ bản (`ConvBlock`)
Mỗi `ConvBlock` là một khối tích chập chuẩn hóa gồm 2 tầng tích chập $3 \times 3$, chuẩn hóa nhóm (`GroupNorm`), hàm kích hoạt phi tuyến `SiLU` kết hợp cùng đường truyền tắt (residual shortcut):
$$\mathbf{y} = \text{SiLU}\Big(\text{GN}\big(\text{Conv}_{3\times3}(\mathbf{x}_1)\big)\Big)$$
$$\mathbf{x}_1 = \text{Dropout}\Big(\text{SiLU}\big(\text{GN}(\text{Conv}_{3\times3}(\mathbf{x}))\big)\Big)$$
$$\text{Output} = \mathbf{y} + \text{Skip}(\mathbf{x})$$

Trong đó:
- `GroupNorm`: Chia số kênh đầu ra thành các nhóm $g \in \{8, 4, 2, 1\}$ sao cho số kênh chia hết cho $g$. Việc dùng `GroupNorm` thay vì `BatchNorm` là bắt buộc vì kích thước batch trong mô phỏng khí quyển rất nhỏ (8–16 mẫu), `BatchNorm` sẽ gây mất ổn định lớn khi chuyển giữa huấn luyện và suy luận.
- `SiLU` (Swish: $x \cdot \sigma(x)$): Cung cấp đạo hàm trơn tru, giúp gradient lan truyền sâu hơn so với `ReLU`.
- `Skip`: Là `nn.Conv2d(in_ch, out_ch, kernel_size=1)` nếu số kênh thay đổi, hoặc `nn.Identity()` nếu số kênh giữ nguyên.

#### B. Khối hạ mẫu (Downsampling)
Sử dụng tích chập sải bước (Strided Convolution) $3 \times 3$ với $\text{stride}=2$, $\text{padding}=1$ để giảm một nửa kích thước không gian $(H/2, W/2)$ mà không làm mất thông tin như phép lấy cực đại (MaxPooling).

#### C. Khối nâng mẫu (Upsampling)
Sử dụng nội suy song tuyến tính (`F.interpolate(mode='bilinear')`) kết hợp tích chập điểm $1 \times 1$ để giảm số kênh trước khi ghép nối (`torch.cat`) với đặc trưng từ nhánh mã hóa tương ứng. Việc dùng nội suy song tuyến tính thay cho `ConvTranspose2d` giúp triệt tiêu hoàn toàn hiệu ứng bàn cờ (checkerboard artifacts) trên lưới thời tiết.

#### D. Xử lý biên linh hoạt (Dynamic Replication Padding)
Miền tính toán Đông Dương & Biển Đông gồm lưới $141 \times 161$ ô. Để mạng có thể hạ mẫu qua $depth=3$ tầng mà không bị lệch kích thước, đầu vào được tự động đệm biên sao cho kích thước chia hết cho $2^{depth} = 8$:
$$\text{mult} = 2^{\text{depth}} = 8$$
$$\text{pad}_H = (8 - 141 \bmod 8) \bmod 8 = (8 - 5) \bmod 8 = 3 \implies H_{\text{pad}} = 144$$
$$\text{pad}_W = (8 - 161 \bmod 8) \bmod 8 = (8 - 1) \bmod 8 = 7 \implies W_{\text{pad}} = 168$$
Phương thức đệm sử dụng chế độ `replicate` (lặp lại giá trị viền biên) để tránh gây đột biến gradient tại các vùng biên hải giới và biên khí hậu. Sau khi qua tầng `head`, đầu ra được cắt chính xác về kích thước ban đầu $[..., :141, :161]$.

---

## 3. Quy cách Dữ liệu & Tiền xử lý

### 3.1 Miền không gian & Dữ liệu tái phân tích ERA5
- **Miền tính toán (Computational Domain)**: $0^\circ - 35^\circ\text{N}$, $90^\circ - 130^\circ\text{E}$ (bao trùm toàn bộ Việt Nam cùng vùng đệm Tây Thái Bình Dương, Nam Trung Quốc và Vịnh Bengal). Lưới kinh vĩ $0.25^\circ \times 0.25^\circ$, tương ứng ma trận kích thước $141 \times 161$ ô lưới (~28 km/ô).
- **Vùng đánh giá mục tiêu (Target Evaluation Area)**: 462 ô lưới nằm hoàn toàn trong phạm vi hành chính của 34 tỉnh, thành phố và quần đảo của Việt Nam.
- **Bước thời gian mô hình**: $\Delta t = 6\text{ giờ}$ (các mốc cố định 00:00, 06:00, 12:00, 18:00 UTC).

### 3.2 Cấu trúc kênh đầu vào ($C_{\text{in}} = 20$ kênh)
Mỗi mẫu huấn luyện tại thời điểm $t$ là một tensor 4 chiều ghép nối theo thứ tự:
1. **Trạng thái khí quyển hiện tại $x(t)$ (7 kênh bề mặt)**:
   - `t2m`: Nhiệt độ tại 2 m ($^\circ\text{C}$).
   - `d2m`: Điểm sương tại 2 m ($^\circ\text{C}$).
   - `u10`, `v10`: Thành phần gió ngang đông-tây và bắc-nam tại 10 m ($\text{m/s}$).
   - `msl`: Áp suất khí quyển tại mực nước biển trung bình ($\text{hPa}$).
   - `tp`: Lượng mưa trung bình trong 6 giờ qua ($\text{mm/h}$).
   - `tcc`: Tổng lượng che phủ mây ($0 - 100\%$).
2. **Trạng thái khí quyển quá khứ $x(t-6\text{h})$ (7 kênh bề mặt)**: Cung cấp quán tính đạo hàm bậc nhất theo thời gian $\frac{\partial x}{\partial t}$.
3. **Biến địa hình tĩnh $s$ (2 kênh)**:
   - `lsm`: Mặt nạ đất/biển (Land-Sea Mask, $0$ là đại dương, $1$ là lục địa).
   - `z`: Độ cao địa hình địa thế chuẩn hóa (Geopotential Orography).
4. **Đặc trưng thời gian $\tau_t$ (4 kênh)**:
   - Chu kỳ ngày trong năm (Day of Year - DOY): $\sin\left(\frac{2\pi \cdot \text{DOY}}{365.2425}\right), \cos\left(\frac{2\pi \cdot \text{DOY}}{365.2425}\right)$.
   - Chu kỳ giờ trong ngày (Hour of Day - HOD UTC): $\sin\left(\frac{2\pi \cdot \text{HOD}}{24}\right), \cos\left(\frac{2\pi \cdot \text{HOD}}{24}\right)$.

### 3.3 Chuẩn hóa phi tuyến & Giới hạn vật lý
- **Biến đổi logarit đối với mưa**: Mưa ($tp$) tuân theo phân phối đuôi dài cực trị. Trước khi chuẩn hóa Z-score, $tp$ được biến đổi qua hàm:
  $$\tilde{tp} = \ln(1 + \max(tp, 0))$$
- **Chuẩn hóa Z-Score**:
  $$\tilde{x}_c = \frac{x_c - \mu_c}{\sigma_c}$$
  Trong đó giá trị trung bình $\mu_c$ và độ lệch chuẩn $\sigma_c$ được tính toán nghiêm ngặt **chỉ trên tập dữ liệu Train (2010–2021)**, lưu tại `stats.json`.
- **Ràng buộc nhất quán vật lý (Physical Clamping)**:
  Tại đầu ra sau khi cộng phần dư giải mã về không gian vật lý:
  $$d2m \le t2m \quad (\text{Điểm sương không được vượt quá nhiệt độ không khí})$$
  $$tp \ge 0 \quad (\text{Lượng mưa không âm})$$
  $$0 \le tcc \le 100\% \quad (\text{Mây giới hạn trong khoảng } 0-100\%)$$

---

## 4. Chi tiết Quy trình Huấn luyện 2 Giai đoạn (Two-Stage Pipeline)

Quy trình huấn luyện U-Net được tổ chức thành 2 giai đoạn độc lập nhằm loại bỏ hiện tượng sai số trôi lũy tích (autoregressive drift).

```mermaid
flowchart TD
    A["Dữ liệu thô ERA5 (2010-2024)"] --> B["Tiền xử lý & Cắt miền VN (141x161)<br/>Tạo GriddedStore memmap 6h"]
    B --> C["Tách tập dữ liệu theo thời gian<br/>Train: 2010-2021 | Val: 2022 | Test: 2023-2024"]
    C --> D["Tính stats.json & climatology.npz<br/>(Chỉ tính trên tập Train)"]
    D --> E["Giai đoạn 1: Single-Step Training (R=1)<br/>Epochs=40, Batch=16, AdamW, Cosine LR<br/>Tối ưu dự đoán 6h đầu tiên"]
    E --> F{"Đánh giá Rollout Score trên Val<br/>(24h - 72h)"}
    F -- "Đạt checkpoint tốt nhất" --> G["best.pt (Giai đoạn 1)"]
    G --> H["Giai đoạn 2: Multi-Step Rollout Fine-Tuning (R=3)<br/>Init-from best.pt, Epochs=10, Batch=8, LR=3e-4<br/>BPTT qua 3 bước cuộn liên tiếp"]
    H --> I{"Kiểm tra Rollout Score"}
    I --> J["Model Checkpoint hoàn thiện (best.pt)"]
    J --> K["Export Artifact: model.pt, model.json,<br/>stats.json, static.npz, climatology.npz"]
```

### 4.1 Phân chia tập dữ liệu theo thời gian (Temporal Split)
Để phản ánh chính xác bài toán vận hành thực tế và tránh rò rỉ dữ liệu (data leakage) do tương quan chuỗi thời gian khí quyển:
- **Tập huấn luyện (Train)**: `2010-01-01T00:00:00` đến `2021-12-31T18:00:00` (12 năm, ~17.532 mốc thời gian).
- **Tập kiểm định (Validation)**: `2022-01-01T00:00:00` đến `2022-12-31T18:00:00` (1 năm, ~1.460 mốc thời gian, dùng để Early Stopping và chọn mô hình).
- **Tập kiểm thử (Test độc lập)**: `2023-01-01T00:00:00` đến `2024-12-31T18:00:00` (2 năm, ~2.920 mốc thời gian, chỉ chấm điểm một lần duy nhất khi xuất báo cáo).

### 4.2 Giai đoạn 1: Huấn luyện đơn bước (Single-Step Training)
- **Mục tiêu**: Học quy luật vật lý và động lực học biến thiên của khí quyển trong 1 bước thời gian 6 giờ ($R = 1$).
- **Hàm mất mát (Loss Function)**:
  $$\mathcal{L}_{\text{step}} = \frac{1}{C} \sum_{c=1}^{C} w_c \cdot \frac{1}{HW} \sum_{i=1}^{H}\sum_{j=1}^{W} \left( \hat{\Delta x}_{c,i,j} - \Delta x^*_{c,i,j} \right)^2$$
  Trong đó:
  - $\Delta x^*_{c} = \frac{x_{t+6\text{h}, c} - x_{t, c}}{\text{diff\_std}_c}$: Phần dư chuẩn hóa thực tế.
  - $\hat{\Delta x}_c$: Dự đoán phần dư chuẩn hóa từ mạng U-Net.
  - $w_c$: Trọng số theo biến ($w_{tp} = 1.0$, các biến khác mặc định $1.0$).
- **Tham số tối ưu hóa**:
  - Thuật toán: **AdamW** ($\beta_1 = 0.9, \beta_2 = 0.999$, weight decay $\lambda = 10^{-4}$).
  - Tốc độ học ban đầu: $\eta_{\max} = 10^{-3}$.
  - Điều chỉnh tốc độ học: Tuyến tính tăng dần (Linear Warmup) trong 1 epoch đầu tiên, sau đó giảm theo hàm Cosine Annealing:
    $$\eta_t = \frac{1}{2} \eta_{\max} \left(1 + \cos\left(\frac{t - t_{\text{warmup}}}{T_{\text{total}} - t_{\text{warmup}}} \pi\right)\right)$$
  - Cắt xén đạo hàm (Gradient Clipping): Ngưỡng chuẩn Frobenius $1.0$ (`clip_grad_norm_ = 1.0`).
  - Kỹ thuật tăng tốc: **Automatic Mixed Precision (AMP)** với định dạng `bfloat16` trên GPU kiến trúc Ampere (hoặc `fp16` kèm `GradScaler` trên Nvidia T4/P100).
  - Kích thước batch: 16.
  - Số epoch tối đa: 40 epochs; Dừng sớm (Patience): 6 epochs không cải thiện.

### 4.3 Tiêu chí chọn mô hình theo Rollout Score (select_by: rollout)
Thay vì chọn epoch dựa trên giá trị Loss kiểm định đơn bước ($\mathcal{L}_{\text{val}}$), U-Net sử dụng cơ chế chọn lọc **Rollout Score** để bám sát thực tế mô phỏng:
$$S_{\text{rollout}} = \sqrt{\frac{1}{M \cdot |K|} \sum_{m=1}^{M} \sum_{k \in K} \frac{1}{C} \sum_{c=1}^{C} \left(\frac{x^{(m)}_{t_0 + k\Delta t, c} - x^{*(m)}_{t_0 + k\Delta t, c}}{\sigma_c}\right)^2}$$
- Thực hiện cuộn tự hồi quy 12 bước ($12 \times 6\text{h} = 72\text{ giờ}$) trên 64 mốc kiểm định trải đều trong năm 2022.
- Chỉ tính sai số chuẩn hóa tại các bước hạn dự báo từ **24 giờ đến 72 giờ** ($k \in [4, 12]$), nơi sai số trôi tích lũy bộc lộ rõ rệt nhất.
- Mô hình có $S_{\text{rollout}}$ thấp nhất sẽ được lưu thành `best.pt`.

### 4.4 Giai đoạn 2: Tinh chỉnh cuộn đa bước (Multi-Step Rollout Fine-Tuning)
Mô hình huấn luyện đơn bước thường gặp hiện tượng sai số tích lũy: một sai lệch nhỏ ở bước $t+6\text{h}$ trở thành đầu vào nhiễu cho bước $t+12\text{h}$, khiến chất lượng mô phỏng suy giảm nhanh sau 48–72 giờ.

Giai đoạn 2 thực hiện tinh chỉnh qua $R = 3$ bước cuộn tự hồi quy:
$$\mathcal{L}_{\text{rollout}} = \frac{1}{R} \sum_{r=1}^{R=3} \mathcal{L}_{\text{step}}^{(r)}$$
- Khởi tạo trọng số từ checkpoint `best.pt` của Giai đoạn 1 (`--init-from`).
- Đạo hàm lan truyền ngược xuyên thời gian (Backpropagation Through Time - BPTT) qua toàn bộ 3 bước tính toán.
- Thiết lập lại Optimizer: Không dùng lại trạng thái quán tính cũ, giảm tốc độ học xuống $\eta = 3 \times 10^{-4}$, không warmup, epochs = 10, patience = 4.
- Giảm batch size từ 16 xuống 8 để vừa vặn trong 16 GB bộ nhớ GPU khi đồ thị tính toán mở rộng gấp 3 lần.

---

## 5. Dò Siêu tham số (Optuna Sweep) & Đánh giá Thi đấu (Benchmark)

### 5.1 Không gian tìm kiếm siêu tham số (`configs/unet.yaml`)
Trước khi tham gia giải đấu chung, U-Net được quét siêu tham số thông qua thuật toán TPE (Tree-structured Parzen Estimator) của thư viện Optuna với ngân sách 12 lượt thử (`trials: 12`), mỗi lượt chạy 8 epochs trên tập con 2018–2021:
- `model.base_channels`: Chọn trong $\{24, 32, 48\}$.
- `model.depth`: Số tầng phân cấp trong đoạn $[2, 4]$.
- `train.lr`: Phân phối logarit trong khoảng $[2 \times 10^{-4}, 3 \times 10^{-3}]$.
- `train.weight_decay`: Chọn trong $\{10^{-5}, 10^{-4}, 10^{-3}\}$.

Bộ thông số tối ưu nhất được ghi ra `best.yaml` và tự động tích hợp vào đợt chạy Benchmark chính.

### 5.2 Huấn luyện Đa hạt giống (Multi-Seed Training)
Để kết quả đánh giá mang tính thống kê khoa học và loại bỏ yếu tố may rủi của việc khởi tạo trọng số ngẫu nhiên:
- U-Net được huấn luyện lặp lại độc lập trên **3 seed** (`seeds: [1, 2, 3]`).
- Báo cáo kết quả cuối cùng theo định dạng: $\text{Giá trị trung bình} \pm \text{Độ lệch chuẩn}$ ($\text{mean} \pm \text{std}$).

### 5.3 Thí nghiệm Kích thước Miền (Domain Size Experiment - `unet_narrow`)
Để chứng minh sự cần thiết của vùng đệm tính toán $0-35^\circ\text{N}, 90-130^\circ\text{E}$ đối với dự báo lãnh thổ Việt Nam, mô hình U-Net được chạy thêm một phiên bản đối chứng **U-Net Narrow** (`configs/unet_narrow.yaml`):
- Kiến trúc và siêu tham số giống hệt U-Net chuẩn.
- Miền tính toán bị cắt hẹp lại chỉ còn $5-25^\circ\text{N}, 100-120^\circ\text{E}$.
- Đánh giá trên cùng 462 ô lưới của Việt Nam: Sai số của U-Net Narrow tăng vọt tại các hạn từ 48h đến 72h, dồn cục bộ tại mép phía Bắc (do mất thông tin các đợt không khí lạnh cực đới tràn xuống) và mép phía Đông (mất thông tin các cơn bão hình thành từ Tây Thái Bình Dương). Thí nghiệm này chứng minh miền đệm rộng là điều kiện tiên quyết cho độ chính xác của emulator.

---

## 6. Đóng gói Artifact & Vận hành Phục vụ (Serving Engine)

### 6.1 Xuất xưởng Artifact (`training.export`)
Sau khi hoàn tất đợt chạy, checkpoint của seed tốt nhất được đóng gói thành thư mục chuẩn hóa:
```
ai-engine/artifacts/weathertwin-unet-1.0.0/
├── model.pt           # Trọng số PyTorch State Dict (hoặc TorchScript model.pt)
├── model.json         # Manifest mô tả kiến trúc, siêu tham số, lưới tọa độ, bước cuộn
├── stats.json         # Trung bình, độ lệch chuẩn, diff_std của từng biến
├── static.npz         # Ma trận kinh vĩ độ, độ cao địa hình, mặt nạ đất biển
├── climatology.npz    # Ma trận trung bình khí hậu 48 slot (12 tháng x 4 khung giờ)
└── metrics.json       # Bảng điểm sai số chi tiết (RMSE, MAE, ACC) trên tập Test
```

### 6.2 Chu trình mô phỏng What-If tại Runtime (`UNetEmulator`)
Tại backend phục vụ (`ai-engine` cổng 8090):
1. **Đồng hóa dữ liệu ban đầu (Optimal Interpolation - OI)**:
   Lấy nền khí hậu $x_b$ từ `climatology.npz`. Tính dị thường tại 34 tâm tỉnh từ dữ liệu quan trắc/dự báo Open-Meteo:
   $$\mathbf{y}_{\text{anom}} = \mathbf{y}_{\text{stations}} - \mathcal{H}(x_b)$$
   Trải dị thường ra toàn bộ lưới $141 \times 161$ thông qua ma trận hiệp phương sai Gauss ($L = 250\text{ km}$, nhiễu quan trắc $R = 0.1 \cdot \mathbf{I}$):
   $$x_0 = x_b + \mathbf{B} \mathcal{H}^T \left(\mathcal{H} \mathbf{B} \mathcal{H}^T + \mathbf{R}\right)^{-1} \mathbf{y}_{\text{anom}}$$
2. **Áp đặt cú sốc kịch bản (Scenario Perturbation)**:
   Nếu người dùng tăng nhiệt độ Hà Nội $+3^\circ\text{C}$, hệ thống tạo trường gia số $\delta$ áp dụng đầy đủ trong bán kính $r_0 = 50\text{ km}$, giảm dần theo hàm Gauss với bán kính ảnh hưởng $L_p = 150\text{ km}$, tạo trạng thái kích động $x'_0 = x_0 + \delta$.
3. **Cuộn song song hai bản mô phỏng (Dual Rollout)**:
   - Bản đối chứng (Control run): Cuộn $x_0 \to x_1, x_2, \dots, x_K$ bằng U-Net.
   - Bản kịch bản (Scenario run): Cuộn $x'_0 \to x'_1, x'_2, \dots, x'_K$ bằng cùng mô hình U-Net.
4. **Triệt tiêu sai số hệ thống (Counterfactual Differencing)**:
   Sai số của mô hình U-Net xuất hiện ở cả hai bản nên tự động triệt tiêu khi lấy hiệu số:
   $$y'_{\text{prov}}(t) = \text{Baseline}_{\text{prov}}(t) + \Big[x'(t) - x(t)\Big]_{\text{prov}}$$
   Kết quả đảm bảo: Nếu không có điều chỉnh kịch bản, kết quả luôn trùng khớp 100% với dự báo cơ sở.

---

## 7. Đánh giá Ưu nhược điểm & Hồ sơ Kỹ thuật

| Tiêu chí | Thông số kỹ thuật của U-Net |
|---|---|
| **Họ kiến trúc** | Mạng nơ-ron tích chập 2D (CNN Encoder-Decoder with Skip Connections) |
| **Số lượng tham số** | ~1.850.000 tham số (với `base_channels=32`, `depth=3`) |
| **Dung lượng Checkpoint** | ~7.5 MB |
| **Bộ nhớ GPU khi train (Peak VRAM)** | ~4.2 GB (Giai đoạn 1, batch 16); ~9.8 GB (Giai đoạn 2, batch 8, rollout 3) |
| **Thời gian huấn luyện** | ~45 phút trên GPU Nvidia T4 (15 năm dữ liệu) |
| **Tốc độ suy luận (Inference Latency)** | **~25 ms / bước 6h** trên CPU; **~4 ms / bước** trên GPU |
| **Độ ổn định cuộn 7 ngày (168h)** | **Rất cao**; không xảy ra hiện tượng bùng nổ đạo hàm hoặc mất ổn định trường số |
| **Ưu điểm nổi bật** | Tốc độ tính toán nhanh nhất trong 4 mô hình; cấu trúc đơn giản, ít tham số, dễ hội tụ; khả năng trích xuất đặc trưng biên sắc nét |
| **Nhược điểm** | Trường tiếp nhận (receptive field) bị giới hạn bởi kích thước kernel cục bộ; khó nắm bắt các hiện tượng quy mô hành tinh (sóng Rossby, gió mùa diện rộng) so với các mô hình Attention/Transformer |

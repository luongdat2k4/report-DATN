# Quy trình Huấn luyện Mô hình Swin U-Net (Hierarchical Vision Transformer) trong Hệ thống WeatherTwin

## 1. Tổng quan mô hình & Triết lý thiết kế

### 1.1 Vai trò trong hệ sinh thái WeatherTwin
Trong hệ thống **WeatherTwin**, **Swin U-Net** đại diện cho đỉnh cao của dòng mô hình **Thị giác Máy tính dựa trên Bộ biến đổi Phân cấp (Hierarchical Vision Transformer)**. Kiến trúc được phát triển dựa trên sự kết hợp giữa hai công trình học thuật tiêu biểu: *Swin Transformer: Hierarchical Vision Transformer using Shifted Windows* (Liu et al., 2021) và *Swin-Unet: Unet-like Pure Transformer for Medical Image Segmentation* (Cao et al., 2021), được hiệu chỉnh chuyên biệt cho bài toán mô phỏng khí quyển và thời tiết số.

Khác với các mạng CNN truyền thống dựa vào các phép tích chập với trọng số cố định không gian, Swin U-Net tính toán ma trận trọng số tương tác động (Dynamic Attention Weights) dựa trên chính nội dung của trường thời tiết tại từng thời điểm. Điều này cho phép mô hình:
- Mô phỏng chính xác các hiện tượng phi tuyến phức tạp như sự tương tác giữa hoàn lưu áp thấp và địa hình hiểm trở.
- Duy trì độ phức tạp tính toán **tuyến tính** theo diện tích lưới $O(H \times W)$, thay vì bậc hai $O((HW)^2)$ như ViT tiêu chuẩn, nhờ cơ chế **Cửa sổ Trượt (Shifted Windows)**.
- Phục vụ trực tiếp cho Module Mô phỏng What-If (Module 3) với độ chi tiết trường thời tiết cực cao.

### 1.2 Nguyên lý Residual Learning & Nhánh Tích chập Nông (Shallow Branch)
Swin U-Net trong WeatherTwin tuân thủ nghiêm ngặt nguyên lý học phần dư:
$$x_{t+6\text{h}} = x_t + \sigma_{\Delta} \odot \mathcal{F}_{\text{Swin}}\Big(x_t, x_{t-6\text{h}}, s, \tau_t\Big)$$
Đặc biệt, do phép phân mảnh ảnh thành các mẩu (patch partition với kích thước $2 \times 2$) có thể làm suy hao một phần chi tiết vi mô tại ranh giới các ô lưới đơn lẻ, Swin U-Net được bổ sung thêm một **nhánh tích chập nông ở độ phân giải gốc (Shallow Convolutional Branch)**. Nhánh này truyền thẳng đặc trưng mức điểm ảnh sang tầng tinh chỉnh cuối cùng, kết hợp với tầng tích chập xuất tín hiệu (`head`) được khởi tạo bằng $0$ ($\mathbf{W}=0, \mathbf{b}=0$). Nhờ đó, mô hình vừa bắt đầu an toàn từ mốc **Persistence**, vừa bảo tồn được tính liên tục mượt mà của các trường khí tượng vật lý.

---

## 2. Kiến trúc mạng Swin U-Net chi tiết & Cơ sở toán học

### 2.1 Sơ đồ khối tổng thể (Hierarchical Swin U-Net Architecture)

```
Đầu vào: (B, 20, 141, 161)
  │
  ▼
[Dynamic Replicate Padding] ──► Đệm lên bội số mult = 2 x 4 x 2^(3-1) = 32
  │                               Kích thước đệm: (B, 20, 160, 192)
  │
  ├────────────────────────────────────────────────────────────────────────┐
  │                                                                        │ (Nhánh tích chập nông)
  │                                                                        ▼
  │                                                    [Shallow Conv 3x3 + GELU] ──► (B, 48, 160, 192)
  │                                                                        │
  ▼                                                                        │
[Patch Embedding: Conv 2x2, Stride=2] ──► (B, 48, 80, 96)                  │
  │ Chuyển thành token: H'=80, W'=96, C=48                                 │
  ▼                                                                        │
[Encoder Stage 0: 2 Swin Blocks (W-MSA / SW-MSA)] ──► (B, 48, 80, 96) ─┐   │ (Skip Connection 0)
  │                                                                    │   │
  ▼ [Patch Merging: Gom 2x2 token, giảm độ phân giải]                  │   │
  ▼ Encoder Stage 1: 2 Swin Blocks ──► (B, 96, 40, 48)  ────────────┐  │   │ (Skip Connection 1)
  │                                                                 │  │   │
  ▼ [Patch Merging: Gom 2x2 token]                                  │  │   │
  ▼ Encoder Stage 2 (Bottleneck): 2 Swin Blocks ──► (B, 192, 20, 24) │  │   │
  │                                                                 │  │   │
  ▼ [Patch Expanding: Mở rộng không gian x2, kênh /2]               │  │   │
  ▼ [Linear Fuse: Nối với Skip 1] ──► Concat & Linear(192 -> 96) ◄──┘  │   │
  ▼ Decoder Stage 1: 2 Swin Blocks ──► (B, 96, 40, 48)                 │   │
  │                                                                    │   │
  ▼ [Patch Expanding: Mở rộng không gian x2, kênh /2]                  │   │
  ▼ [Linear Fuse: Nối với Skip 0] ──► Concat & Linear(96 -> 48)  ◄─────┘   │
  ▼ Decoder Stage 0: 2 Swin Blocks ──► (B, 48, 80, 96)                     │
  │                                                                        │
  ▼ [Bilinear Interpolation] ──► Khôi phục lưới gốc: (B, 48, 160, 192)     │
  │                                                                        │
  ▼ [Refine Stage]: Concat([Decoder_Out, Shallow_Conv]) ── (B, 96, 160, 192)
  ▼ [Refine Conv 3x3 + GELU] ──► (B, 48, 160, 192)
  │
  ▼ [Head: Conv 1x1, W=0, b=0] ──► (B, 7, 160, 192)
  │
  ▼ [Crop về kích thước ban đầu: :141, :161] ──► (B, 7, 141, 161)
```

### 2.2 Cơ chế Tự chú ý trong Cửa sổ Cục bộ (W-MSA) và Cửa sổ Trượt (SW-MSA)

Mỗi tầng Swin bao gồm một cặp khối biến đổi liên tiếp: Khối thứ nhất sử dụng **Window Multi-Head Self-Attention (W-MSA)**, khối thứ hai sử dụng **Shifted Window Multi-Head Self-Attention (SW-MSA)**.

```
Khối l (W-MSA): Chia cửa sổ đều 4x4        Khối l+1 (SW-MSA): Dịch cửa sổ nửa ô (shift=2)
┌───────┬───────┬───────┬───────┐          ┌───┬───────┬───────┬───┐
│ Cửa   │ Cửa   │ Cửa   │ Cửa   │          │ A │   B   │   B   │ A │
│ sổ 1  │ sổ 2  │ sổ 3  │ sổ 4  │          ├───┼───────┼───────┼───┤
├───────┼───────┼───────┼───────┤  Roll 2  │ C │   D   │   D   │ C │
│ Cửa   │ Cửa   │ Cửa   │ Cửa   │ ───────► ├───┼───────┼───────┼───┤
│ sổ 5  │ sổ 6  │ sổ 7  │ sổ 8  │          │ C │   D   │   D   │ C │
└───────┴───────┴───────┴───────┘          ├───┼───────┼───────┼───┤
                                           │ A │   B   │   B   │ A │
                                           └───┴───────┴───────┴───┘
```

#### A. Window Attention với Bảng Thiên lệch Vị trí Tương đối (Relative Position Bias)
Với cửa sổ kích thước $M \times M$ ($M = 4$, gồm $M^2 = 16$ token), phép chú ý trong mỗi cửa sổ được tính:
$$\text{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \text{Softmax}\left(\frac{\mathbf{Q}\mathbf{K}^T}{\sqrt{d}} + \mathbf{B}\right)\mathbf{V}$$
Trong đó:
- $\mathbf{Q}, \mathbf{K}, \mathbf{V} \in \mathbb{R}^{M^2 \times d}$.
- $\mathbf{B} \in \mathbb{R}^{M^2 \times M^2}$ là ma trận thiên lệch vị trí tương đối. Vì khoảng cách tương đối theo mỗi trục tọa độ nằm trong khoảng $[-(M-1), M-1]$, mô hình duy trì một bảng tham số học được $\hat{\mathbf{B}} \in \mathbb{R}^{(2M-1)^2 \times h}$ (`bias_table`). Chỉ số tương đối được ánh xạ qua bộ đệm `bias_index` để trích xuất $\mathbf{B}$ tương ứng cho từng cặp token.

#### B. Shifted Window Masking (Mặt nạ Cửa sổ Dịch chuyển)
Tại khối thứ hai, toàn bộ lưới token được dịch chuyển một khoảng $\text{shift} = \lfloor M / 2 \rfloor = 2$ ô lưới thông qua phép cuộn vòng (`torch.roll(shifts=(-2, -2))`).
- Sau khi dịch chuyển, một số cửa sổ cục bộ sẽ chứa các mẩu token vốn dĩ thuộc về các góc đối diện của miền tính toán (không có quan hệ lân cận địa lý thực tế).
- Để giải quyết vấn đề này mà không làm tăng số lượng cửa sổ tính toán, Swin U-Net áp dụng **Mặt nạ phân vùng (`shifted_window_mask`)**:
  $$\text{Mask}_{i, j} = \begin{cases} 0 & \text{nếu token } i \text{ và } j \text{ cùng vùng địa lý ban đầu} \\ -100.0 & \text{nếu token } i \text{ và } j \text{ khác vùng địa lý} \end{cases}$$
  Khi cộng mặt nạ này vào ma trận tích vô hướng $\frac{\mathbf{Q}\mathbf{K}^T}{\sqrt{d}}$ trước hàm `Softmax`, xác suất chú ý giữa các vùng tách biệt bị triệt tiêu hoàn toàn về $0$ ($e^{-100} \approx 0$). Sau khi tính toán Attention, đặc trưng được cuộn ngược lại trạng thái ban đầu (`torch.roll(shifts=(2, 2))`).

### 2.3 Cơ chế Hạ mẫu và Nâng mẫu Phân cấp

#### A. Gom Mẩu (Patch Merging - Encoder Downsampler)
Tại cuối mỗi tầng mã hóa, các token lân cận $2 \times 2$ được gom lại theo chiều kênh:
$$\mathbf{x}_{\text{merged}} = \Big[ \mathbf{x}_{0::2, 0::2} \parallel \mathbf{x}_{1::2, 0::2} \parallel \mathbf{x}_{0::2, 1::2} \parallel \mathbf{x}_{1::2, 1::2} \Big] \in \mathbb{R}^{B \times \frac{H}{2} \times \frac{W}{2} \times 4C}$$
Sau đó, một tầng tuyến tính `Linear(4C, 2C, bias=False)` kết hợp `LayerNorm` hạ số kênh xuống $2C$. Không gian giảm một nửa nhưng độ sâu ngữ nghĩa tăng gấp đôi.

#### B. Mở rộng Mẩu (Patch Expanding - Decoder Upsampler)
Tại nhánh giải mã, phép mở rộng không gian đảo ngược được thực hiện bằng cách dùng một tầng tuyến tính nhân đôi số kênh:
$$\mathbf{x}_{\text{expanded}} = \text{Linear}(C, 2C)(\mathbf{x})$$
Sau đó thực hiện hoán vị và tái định hình mảng (Pixel Shuffle) để đưa số kênh từ $2C$ về $C/2$, đồng thời tăng gấp đôi kích thước không gian $(2H \times 2W)$.

#### C. Hợp nhất Đường truyền tắt (Linear Skip Fusion)
Đặc trưng sau khi mở rộng được ghép nối với đặc trưng từ nhánh mã hóa cùng cấp (`torch.cat([y, skips[i]], dim=-1)`), sau đó qua tầng tuyến tính `Linear(2 * dims, dims)` để dung hợp thông tin trước khi đưa vào khối Swin Decoder.

---

## 3. Quy cách Dữ liệu & Tiền xử lý

### 3.1 Miền Tính toán & Đệm Lưới Lũy thừa
- **Kích thước lưới thực**: $141 \times 161$ điểm lưới trên tọa độ $0^\circ - 35^\circ\text{N}, 90^\circ - 130^\circ\text{E}$.
- **Hệ số đệm đồng bộ (Padding Multiplier)**:
  Để đi qua $S = 3$ tầng Swin với `patch_size = 2` và `window_size = 4`, kích thước ảnh phải chia hết cho:
  $$\text{mult} = \text{patch\_size} \times \text{window\_size} \times 2^{S-1} = 2 \times 4 \times 2^{3-1} = 32$$
  Mô hình tự động áp dụng `F.pad(mode='replicate')` để nâng kích thước từ $(141, 161)$ lên $(160, 192)$:
  $$\text{pad}_H = 160 - 141 = 19, \quad \text{pad}_W = 192 - 161 = 31$$
  Sau khi suy luận xong, bản đồ thời tiết được cắt ngược về kích thước ban đầu $[..., :141, :161]$.

### 3.2 Kênh Đầu vào ($C_{\text{in}} = 20$) & Chuẩn hóa
- Gồm 7 biến khí quyển hiện tại $x_t$, 7 biến quá khứ $x_{t-6\text{h}}$, 2 biến tĩnh địa thế $s$, và 4 biến điều hòa thời gian $\tau_t$.
- Biến đổi $tp \to \ln(1 + \max(tp, 0))$ và chuẩn hóa Z-score dựa trên `stats.json` của tập Train.
- Khâu hậu xử lý kiểm soát các ràng buộc vật lý khí tượng: $d2m \le t2m$, $tp \ge 0$, và $0 \le tcc \le 100\%$.

---

## 4. Chi tiết Quy trình Huấn luyện 2 Giai đoạn (Two-Stage Pipeline)

Huấn luyện Swin U-Net đòi hỏi sự ổn định cao của cơ chế tối ưu hóa ma trận chú ý và cân bằng gradient giữa nhánh CNN nông và nhánh Transformer sâu.

```mermaid
flowchart TD
    A["Kho dữ liệu GriddedStore ERA5 (2010-2024)"] --> B["Dò siêu tham số Optuna (TPE 12 trials)<br/>Tìm embed_dim, depths, heads, window_size"]
    B --> C["Tạo best.yaml: embed_dim=48, depths=[2,2,2],<br/>heads=[3,6,12], window_size=4, lr=1e-3"]
    C --> D["Giai đoạn 1: Huấn luyện đơn bước (rollout_steps=1)<br/>Epochs=40, Batch=16, AdamW, Cosine LR, AMP<br/>Tối ưu trọng số Swin Transformer + Shallow Conv"]
    D --> E{"Đánh giá Rollout Score (24-72h)<br/>trên tập Val 2022"}
    E --> F["Lưu checkpoint xuất sắc nhất: best.pt (Giai đoạn 1)"]
    F --> G["Giai đoạn 2: Tinh chỉnh cuộn tự hồi quy (rollout_steps=3)<br/>Init-from best.pt, Batch=8, LR=3e-4, Epochs=10<br/>BPTT qua 3 bước cuộn liên tiếp"]
    G --> H{"Kiểm tra Rollout Val Score"}
    H --> I["Hoàn thiện mô hình (best.pt)"]
    I --> J["Đánh giá Test 2023-2024 (3 seeds)<br/>Xuất artifact weathertwin-swin-unet-1.0.0"]
```

### 4.1 Phân chia Tập dữ liệu theo Thời gian
- **Tập Train (2010–2021)**: 12 năm (~17.532 mốc), huấn luyện hội tụ trọng số Transformer.
- **Tập Validation (2022)**: 1 năm (~1.460 mốc), theo dõi Rollout Score và kích hoạt Early Stopping.
- **Tập Test độc lập (2023–2024)**: 2 năm (~2.920 mốc), dùng đánh giá chung kết.

### 4.2 Giai đoạn 1: Huấn luyện Đơn bước (Single-Step Training)
- **Thiết lập**: `rollout_steps = 1`.
- **Hàm mất mát (Weighted MSE)**:
  $$\mathcal{L}_{\text{step}} = \frac{1}{C} \sum_{c=1}^{C} w_c \cdot \left\| \hat{\Delta x}_c - \frac{x_{t+6\text{h}, c} - x_{t, c}}{\text{diff\_std}_c} \right\|_2^2$$
- **Cấu hình Tối ưu hóa**:
  - **AdamW**: Tốc độ học cực đại $\eta = 10^{-3}$, suy giảm trọng số $\lambda = 10^{-4}$.
  - **Cosine Annealing kèm Linear Warmup**: Warmup trong 1 epoch đầu nhằm bảo vệ các khối Swin khỏi sự mất ổn định ma trận attention ban đầu. Sau đó suy giảm theo hàm Cosine qua 40 epochs.
  - **Gradient Clipping**: Ngưỡng chuẩn $1.0$.
  - **Automatic Mixed Precision (AMP)**: `bfloat16` trên Ampere/Hopper hoặc `fp16` trên T4.
  - Kích thước batch: 16.
  - Tiêu chí dừng sớm: `patience = 6` epochs dựa trên $S_{\text{rollout}}$ (tính trên hạn 24h–72h của tập Val).

### 4.3 Giai đoạn 2: Tinh chỉnh Cuộn Đa bước (Multi-Step Rollout Fine-Tuning)
Vì Swin Transformer học các hàm tương quan động lực rất linh hoạt, nếu chỉ học đơn bước, mô hình có thể phát sinh các tần số dao động cao giả tạo (high-frequency numerical noise) khi cuộn lặp qua nhiều ngày.

Giai đoạn 2 thực hiện cuộn $R = 3$ bước ($18\text{ giờ}$):
$$\mathcal{L}_{\text{rollout}} = \frac{1}{3} \sum_{r=1}^{3} \mathcal{L}_{\text{step}}^{(r)}$$
- Khởi tạo từ checkpoint `best.pt` của Giai đoạn 1 (`--init-from`).
- Lan truyền ngược BPTT qua cả 3 bước cuộn thời gian.
- Giảm batch size xuống 8 để bảo toàn dung lượng VRAM dưới ngưỡng 16 GB.
- Giảm tốc độ học xuống $3 \times 10^{-4}$, không warmup, epochs = 10, patience = 4.

---

## 5. Dò Siêu tham số & Đánh giá Thi đấu Đa hạt giống

### 5.1 Không gian Dò Siêu tham số (`configs/swin_unet.yaml` & `training/sweep.py`)
Quy trình Optuna TPE quét 12 lượt thử (mỗi lượt 8 epochs trên tập con 2018–2021):
- `model.embed_dim`: Chọn trong $\{32, 48, 64\}$.
- `model.depths`: Cấu hình số khối trong từng tầng, chọn trong $\{\text{"2,2,2"}, \text{"2,2,6"}, \text{"2,4,2"}\}$.
- `model.heads`: Tự động tính tỷ lệ theo số chiều kênh $heads_i = \max(1, embed\_dim \times 2^i / 16)$ (ví dụ: $[3, 6, 12]$).
- `model.window_size`: Kích thước cửa sổ trượt trong $\{4, 6\}$.
- `train.lr`: Khoảng logarit $[2 \times 10^{-4}, 3 \times 10^{-3}]$.
- `train.weight_decay`: Chọn trong $\{10^{-5}, 10^{-4}, 10^{-3}\}$.

Bộ thông số tốt nhất được ghi vào `best.yaml` để phục vụ vòng Benchmark.

### 5.2 Huấn luyện Đa hạt giống (3 Seeds)
- Swin U-Net được chạy độc lập trên **3 seed** (`seeds: 1, 2, 3`).
- Báo cáo kết quả trên 462 ô lưới lãnh thổ Việt Nam trên tập Test 2023–2024 theo định dạng $\text{mean} \pm \text{std}$.
- Đánh giá khả năng chiến thắng dựa trên tỷ số $\frac{\text{RMSE}_{\text{model}}}{\text{RMSE}_{\text{persistence}}}$ trung bình qua 6 chỉ số thời tiết tại các hạn 24h, 48h, 72h.

---

## 6. Đóng gói Artifact & Vận hành Phục vụ (Serving Engine)

### 6.1 Xuất xưởng Thư mục Artifact
Khi hoàn tất huấn luyện, mô hình được đóng gói:
```
ai-engine/artifacts/weathertwin-swin-unet-1.0.0/
├── model.pt           # Trọng số SwinUNet PyTorch
├── model.json         # Manifest: architecture.type = "swin_unet", embed_dim=48, window_size=4...
├── stats.json         # Tham số chuẩn hóa
├── static.npz         # Bản đồ địa thế và mặt nạ đất biển
├── climatology.npz    # Trường khí hậu 48 slot
└── metrics.json       # Chỉ số kiểm thử độc lập
```

### 6.2 Chu trình Vận hành What-If tại Runtime
Bộ phục vụ `UNetEmulator` tại `ai-engine`:
1. Đồng hóa trường ban đầu qua **Optimal Interpolation (OI)** từ dữ liệu quan trắc Open-Meteo của 34 tỉnh thành.
2. Áp đặt gia số kích động kịch bản $\delta$ tại tỉnh lựa chọn.
3. Chạy song song bản đối chứng và bản kịch bản qua mạng Swin U-Net:
   - Các cửa sổ trượt phân giải mượt mà sự biến dạng của khối khí, nắm bắt chân thực dòng xiết gió và các xoáy áp quy mô vừa.
   - Nhánh tích chập nông giữ nguyên vẹn độ sắc nét của nhiệt độ tại các vùng thung lũng và hải đảo.
4. Triệt tiêu sai số hệ thống qua hiệu số phản thực tế:
   $$y'_{\text{prov}}(t) = \text{Baseline}_{\text{prov}}(t) + \Big[x'_{\text{swin}}(t) - x_{\text{swin}}(t)\Big]_{\text{prov}}$$
   đảm bảo kết quả hiển thị trên giao diện trực quan, khoa học và hoàn toàn tin cậy.

---

## 7. Đánh giá Ưu nhược điểm & Hồ sơ Kỹ thuật

| Tiêu chí | Thông số kỹ thuật của Swin U-Net |
|---|---|
| **Họ kiến trúc** | Mạng biến đổi thị giác phân cấp cửa sổ trượt (Hierarchical Shifted Window Transformer) |
| **Số lượng tham số** | ~4.650.000 tham số (với `embed_dim=48`, `depths=[2,2,2]`, `window_size=4`) |
| **Dung lượng Checkpoint** | ~18.9 MB |
| **Bộ nhớ GPU khi train (Peak VRAM)** | ~6.2 GB (Giai đoạn 1, batch 16); **~14.5 GB** (Giai đoạn 2, batch 8, rollout 3) |
| **Thời gian huấn luyện** | ~1 giờ 15 phút trên GPU Nvidia T4 (15 năm dữ liệu) |
| **Tốc độ suy luận (Inference Latency)** | **~50 ms / bước 6h** trên CPU; **~8 ms / bước** trên GPU |
| **Độ ổn định cuộn 7 ngày (168h)** | **Rất tốt**; cơ chế Window Masking và Relative Position Bias giúp trường dự báo không bị phân kỳ hay trôi dạt vô cực |
| **Ưu điểm nổi bật** | Mô hình hóa xuất sắc các tương tác khí quyển phi tuyến phức tạp; trọng số tự chú ý biến thiên động lực theo ngữ cảnh thời tiết; độ phức tạp tính toán tuyến tính với diện tích lưới |
| **Nhược điểm** | Yêu cầu kích thước ảnh đệm chia hết cho 32 (gây tăng kích thước tính toán phụ); số lượng tham số và mức tiêu thụ bộ nhớ VRAM cao nhất trong 4 mô hình; cần GPU hiện đại để tối ưu hóa tính toán ma trận |

# 6. Mô hình Swin U-Net

File này chia hai phần:

- **Phase 1 – Hiểu bằng ngôn ngữ đời thường**: không cần biết lập trình hay toán. Mô hình dùng để làm gì, chạy thế nào,
  vì sao lại dùng nó.
- **Phase 2 – Đi sâu kỹ thuật**: kiến trúc mạng, code, công thức, cách huấn luyện, đánh giá, kết quả.

Các mô hình khác: [05-unet.md](05-unet.md) (nên đọc trước), [03-attention-unet.md](03-attention-unet.md),
[04-convlstm.md](04-convlstm.md).

---

# PHASE 1 — Hiểu bằng ngôn ngữ đời thường

## 1.1 Mô hình này dùng để làm gì trong dự án?

Dự án có tính năng **Mô phỏng what-if** (nếu… thì…): *"Nếu đợt rét hôm 24/11 mạnh hơn một nửa thì miền Bắc lạnh thêm bao
nhiêu?"*, *"Nếu Hà Nội nóng thêm 2 °C thì quanh đó thay đổi thế nào?"*. Ngoài đời không thể làm lại một ngày thời tiết, nên
cần một **"bản sao số" của bầu khí quyển** chạy trên máy. Mô hình AI là "động cơ" của bản sao số đó.

**Dự báo hằng ngày** trên web / app **không** dùng mô hình này (lấy từ Open-Meteo).

## 1.2 Mô hình học cái gì?

Giống mọi mô hình trong cuộc thi: được xem rất nhiều **"tấm bản đồ thời tiết số"** cũ (dữ liệu ERA5, 6 tiếng một tấm, lưới
ô ~28 km), và học một kỹ năng:

> **Nhìn bản đồ bây giờ (và 6 tiếng trước) → đoán 6 tiếng sau thay đổi thế nào**, rồi lặp lại để đi xa hơn.

Mô hình chỉ đoán **phần thay đổi**, không vẽ lại cả bản đồ.

## 1.3 Swin U-Net là gì? Giải thích bằng ví dụ

### Phần "Transformer / attention" — công nghệ của ChatGPT

**Attention (cơ chế chú ý)**: mỗi ô trên bản đồ tự hỏi *"ô nào khác đáng để mình chú ý?"* rồi lấy thông tin từ những ô đó,
thay vì chỉ nhìn ô bên cạnh như mạng tích chập (CNN). Giống trong cuộc họp, mỗi người tự chọn lắng nghe ai quan trọng.

Vấn đề: bản đồ có hàng chục nghìn ô, **cho mọi ô nghe mọi ô** thì quá tốn công (số cặp tăng theo bình phương).

### Phần "Swin" — chia phòng họp nhỏ, rồi đổi chỗ ngồi

Swin (Shifted Window – **cửa sổ dịch chuyển**) giải quyết bằng một mẹo:

1. **Chia bản đồ thành các "phòng họp nhỏ"** (cửa sổ 4 × 4 ô). Trong mỗi phòng, mọi người nghe nhau thoải mái → rẻ.
2. Nhưng người ở phòng A không nghe được phòng B bên cạnh. Nên ở lượt tiếp theo, **dịch ranh giới các phòng đi nửa phòng**
   (giống xếp lại chỗ ngồi): người từng ở mép phòng A giờ ngồi chung với người ở mép phòng B → thông tin **lan qua ranh giới**.
3. Lặp lại xen kẽ "phòng cố định" và "phòng dịch chuyển" → thông tin dần lan khắp bản đồ.

### Phần "U-Net" — nhìn nhiều mức thu phóng

Giống U-Net (xem [05-unet.md](05-unet.md)): **thu nhỏ dần** bản đồ để thấy bức tranh lớn (mỗi lần thu nhỏ, một "phòng họp"
phủ vùng rộng gấp 4), rồi **phóng to dần** để vẽ chi tiết, có **đường tắt** mang chi tiết từ lúc thu nhỏ sang lúc phóng to.

> **Swin U-Net = khung chữ U của U-Net, nhưng "mắt nhìn" là attention trong các phòng họp nhỏ có dịch chuyển, thay cho
> kính lúp tích chập.**

Nhóm còn thêm **một nhánh tích chập nông** ở độ phân giải gốc để giữ chi tiết từng ô (vì attention làm việc trên các "mảnh"
2 × 2 ô, dễ mất chi tiết nhỏ).

## 1.4 Khi bấm "Chạy mô phỏng" thì chuyện gì xảy ra?

1. Dựng **bản đồ thời tiết ban đầu** từ số liệu 34 tỉnh (hoặc bản đồ ERA5 với đợt rét có thật).
2. Tạo **hai bản sao**: **bản gốc** để nguyên, **bản kịch bản** sửa theo yêu cầu.
3. Mô hình chạy **cả hai bản** tiến lên từng bước 6 tiếng.
4. **Chênh lệch** giữa hai bản = ảnh hưởng của kịch bản; cộng vào dự báo thật → kết quả.

Mô hình sai thì sai giống nhau ở cả hai bản, trừ nhau là sai số biến mất — giống **cân bì**.

## 1.5 Vì sao lại dùng Swin U-Net? Kết quả ra sao?

**Lý do đưa vào thi đấu**: Swin Transformer (Liu và cộng sự, 2021) là kiến trúc **Transformer cho ảnh** rất thành công, và
nhiều mô hình thời tiết AI lớn hiện nay dựa trên Transformer. Swin-Unet (Cao và cộng sự, 2021) ghép nó vào khung chữ U. Đây
là đại diện cho họ **"thuần Transformer"** trong cuộc thi (bên cạnh CNN thuần, lai CNN + Transformer, và mạng có trí nhớ).

Nhóm không chọn những mô hình thời tiết toàn cầu khổng lồ (GraphCast, Pangu-Weather, FourCastNet) vì chúng cần hàng trăm
ngày GPU; Swin U-Net là cách **mang ý tưởng Transformer vào với chi phí vừa sức đồ án**.

**Kết quả** (4 mô hình thi cùng luật):

| Mô hình | Ý tưởng | Điểm (càng thấp càng tốt) |
|---|---|---|
| U-Net | CNN, nhìn nhiều mức | **0,542** 🥇 |
| **Swin U-Net** | **thuần attention, cửa sổ dịch chuyển** | **0,569** 🥈 |
| Attention U-Net | U-Net + attention ở đáy | 0,570 |
| ConvLSTM | có trí nhớ theo thời gian | 0,617 |

*Điểm = sai số mô hình chia cho sai số của cách đoán ngây thơ "3 ngày sau giống hệt bây giờ".*

Kết luận dễ hiểu:
- Swin U-Net **tốt hơn hẳn đoán ngây thơ**, xếp **thứ hai**, gần như ngang Attention U-Net, nhưng **thua U-Net** đơn giản.
- Bài học: mô hình "hiện đại, phức tạp" **không tự động tốt hơn**. Với dữ liệu khoảng 4 năm và vùng Việt Nam, CNN đơn giản
  đủ tốt. Đó là lý do nhóm **chọn bằng số liệu**, không chọn theo độ "xịn".
- Trạng thái: **bản nháp (DRAFT)**, đã thử nạp và chạy mô phỏng được; bản chạy thật là U-Net.

---

# PHASE 2 — Đi sâu kỹ thuật

## 2.1 Bài toán chính xác

```
x_{t+6h} = x_t + F_θ( x_t, x_{t−6h}, s, τ_t )
```

| Ký hiệu | Ý nghĩa |
|---|---|
| `x_t` | 7 biến bề mặt (`t2m`, `d2m`, `u10`, `v10`, `msl`, `tp`, `tcc`) + `z, t, u, v, q` ở 850/500 hPa → **C = 17** |
| `s` | mặt nạ đất/biển, độ cao địa hình (2 kênh) |
| `τ_t` | sin/cos ngày trong năm, sin/cos giờ trong ngày (4 kênh) |
| `F_θ` | `SwinUNet` |

Lưới 141 × 161 (0–35°N, 90–130°E, 0,25°); đầu vào **40 kênh**; đầu ra phần dư 6 h đã chuẩn hóa, 17 kênh; chấm trong lãnh thổ
VN. Cùng giao diện vào/ra với U-Net.

## 2.2 Kiến trúc chi tiết

Code: [ai-engine/models_impl/networks/swin_unet.py](../../Back_End/ai-engine/models_impl/networks/swin_unet.py)
(theo Liu et al. 2021 – Swin Transformer; Cao et al. 2021 – Swin-Unet).

Cấu hình mặc định: `embed_dim 48`, `depths [2, 2, 2]`, `heads [3, 6, 12]`, `window_size 4`, `patch_size 2`, `mlp_ratio 2`.

```mermaid
flowchart TB
    in["Đầu vào (B, 40, 141, 161)<br/>đệm replicate lên bội số patch·ws·2^(stages−1) = 2·4·4 = 32 → 160×192"]
    shallow["shallow: Conv3×3 40→48 + GELU<br/>48 × 160×192 · nhánh nông giữ chi tiết từng ô"]
    embed["embed: Conv patch 2×2 stride 2, 40→48<br/>+ LayerNorm → token 80×96 × 48"]

    subgraph enc["Nhánh mã hóa"]
        s1["Stage 1: 2 SwinBlock<br/>dim 48, 3 đầu · 80×96"]
        m1["PatchMerging → 40×48 × 96"]
        s2["Stage 2: 2 SwinBlock<br/>dim 96, 6 đầu · 40×48"]
        m2["PatchMerging → 20×24 × 192"]
        s3["Stage 3: 2 SwinBlock<br/>dim 192, 12 đầu · 20×24 (tầng đáy)"]
        s1 --> m1 --> s2 --> m2 --> s3
    end

    subgraph dec["Nhánh giải mã"]
        x2["PatchExpanding → 40×48 × 96<br/>concat skip₂ → Linear 192→96"]
        d2["Decoder stage: 2 SwinBlock<br/>dim 96, 6 đầu"]
        x1["PatchExpanding → 80×96 × 48<br/>concat skip₁ → Linear 96→48"]
        d1["Decoder stage: 2 SwinBlock<br/>dim 48, 3 đầu"]
        x2 --> d2 --> x1 --> d1
    end

    up["bilinear ↑ 160×192"]
    refine["concat shallow → refine: Conv3×3 96→48 + GELU"]
    head["head: Conv1×1 48→17 (khởi tạo 0)<br/>cắt về 141×161 → phần dư 6 h"]

    in --> shallow
    in --> embed --> s1
    s3 --> x2
    s2 -.->|"skip₂"| x2
    s1 -.->|"skip₁"| x1
    d1 --> up --> refine --> head
    shallow -.->|"chi tiết gốc"| refine
```

Một SwinBlock (khối chẵn cửa sổ cố định, khối lẻ cửa sổ dịch):

```mermaid
flowchart LR
    x["x (B, H, W, C)"] --> n1["LayerNorm"]
    n1 --> roll{"khối lẻ?"}
    roll -->|"có"| sh["torch.roll −ws/2<br/>+ mặt nạ −100"]
    roll -->|"không"| part
    sh --> part["chia cửa sổ ws×ws"]
    part --> wa["WindowAttention<br/>+ relative position bias"]
    wa --> rev["ghép cửa sổ<br/>(+ roll ngược nếu đã dịch)"]
    rev --> a1(("+"))
    x -->|"residual"| a1
    a1 --> n2["LayerNorm"] --> mlp["MLP C→2C→C, GELU"] --> a2(("+"))
    a1 -->|"residual"| a2
    a2 --> out["ra (B, H, W, C)"]
```

### Patch embedding
`Conv2d(in, embed_dim, kernel=2, stride=2)`: mỗi mảnh 2 × 2 ô thành 1 token 48 chiều → 80 × 96 = 7.680 token ở tầng 1.

### SwinBlock (pre-norm, residual)

```python
def forward(self, x):                      # x: (B, H, W, C)
    shift = ws // 2 if self.shift and min(h, w) > ws else 0
    y = norm1(x)
    if shift: y = torch.roll(y, (-shift, -shift), dims=(1, 2)); mask = shifted_window_mask(...)
    y = window_reverse(attn(window_partition(y, ws), mask), ws, h, w)
    if shift: y = torch.roll(y, (shift, shift), dims=(1, 2))
    x = x + y                              # residual 1
    return x + mlp(norm2(x))               # residual 2: Linear(C→2C) → GELU → Linear(2C→C)
```

- Trong mỗi `SwinStage`, khối chẵn **cửa sổ cố định** (W-MSA), khối lẻ **cửa sổ dịch** (SW-MSA, `i % 2 == 1`).
- **Dịch cửa sổ** bằng `torch.roll` nửa cửa sổ (2 ô). Sau khi cuộn, một số cửa sổ chứa các ô vốn ở xa nhau (mép này cuộn
  sang mép kia) → `shifted_window_mask` gán **−100** vào attention giữa các ô khác vùng, softmax ≈ 0 → chúng không chú ý
  lẫn nhau. Cách này giữ số cửa sổ không đổi (hiệu quả hơn đệm thêm cửa sổ).

### WindowAttention

```
Với mỗi cửa sổ ws × ws = 16 token:
  Q, K, V = Linear(C → 3C) chia theo h đầu (d = C / h = 16 ở mọi tầng: 48/3, 96/6, 192/12)
  Attention = softmax( Q Kᵀ / √d + B_rel + mask ) V
  out = Linear(C → C)
```

- **Relative position bias** `B_rel`: bảng học được kích thước `(2·ws − 1)² × heads` = 49 × h; chỉ số tra theo **độ lệch
  hàng / cột** giữa hai token (`bias_index`). Khác Attention U-Net (dùng sin/cos tuyệt đối, không học): Swin học "ô cách
  mình (dx, dy) thì quan trọng bao nhiêu".
- Chi phí: mỗi cửa sổ 16 × 16 cặp, tuyến tính theo số cửa sổ → **O(N)** thay vì O(N²) của attention toàn cục.

### PatchMerging / PatchExpanding

- **PatchMerging** `(H, W, C) → (H/2, W/2, 2C)`: ghép 4 token kề nhau (2 × 2) theo kênh → 4C → LayerNorm → Linear 4C→2C.
  Tương đương "downsample" của CNN.
- **PatchExpanding** `(H, W, C) → (2H, 2W, C/2)`: Linear C→2C rồi xếp lại thành lưới 2 × 2, LayerNorm. Tương đương
  "upsample".
- **Fuse**: concat với skip cùng độ phân giải rồi `Linear(2C → C)` (thay cho conv sau concat của U-Net).

### Khác biệt so với Swin-Unet gốc (Cao 2021)

| Điểm | Swin-Unet gốc | Bản dự án | Lý do |
|---|---|---|---|
| Patch size | 4 | **2** | ô lưới 28 km đã thô, patch 4 thì mỗi token ~110 km, mất chi tiết |
| Số tầng | 4 | **3** (`depths` 3 phần tử) | lưới nhỏ (141 × 161) |
| Nhánh tích chập nông + `refine` | không | **có** | giữ chi tiết từng ô ở độ phân giải gốc |
| Lớp cuối | patch expand ×4 + linear | bilinear + conv, **head khởi tạo 0** | mô hình ban đầu = persistence, cùng giao diện phần dư |
| Đệm replicate lên bội số 32 rồi cắt | – | có | chạy với H, W bất kỳ |

### Vùng nhìn

Tầng 1: cửa sổ 4 token × patch 2 = 8 ô (~220 km); dịch cửa sổ giúp lan dần. Tầng 3 (đáy): mỗi token = 8 × 8 ô, cửa sổ 4 × 4
token = 32 × 32 ô (~900 km), lưới đáy 20 × 24 chia thành 5 × 6 cửa sổ. Như vậy Swin **không có attention toàn miền** — khác
Attention U-Net (attention toàn cục ở đáy).

## 2.3 Cấu hình và dò siêu tham số

[ai-training/configs/swin_unet.yaml](../../Back_End/ai-training/configs/swin_unet.yaml) (kế thừa `era5_vn.yaml`, khai báo lại
split với train bắt đầu 2018-01-01 cho khớp kho thực tế):

```yaml
model:
  type: swin_unet
  embed_dim: 48
  depths: [2, 2, 2]
  heads: [3, 6, 12]
  window_size: 4
  patch_size: 2
```

Không gian dò Optuna TPE (`training/sweep.py`, hàm `_swin`):

| Tham số | Giá trị thử |
|---|---|
| `embed_dim` | 32, 48, 64 |
| `depths` | [2,2,2], [2,2,6], [2,4,2] |
| `heads` | tự suy: `embed_dim · 2^i // 16` (mỗi đầu ~16 chiều) |
| `window_size` | 4, 6 |
| `lr` | 2e-4 – 3e-3 (thang log) |
| `weight_decay` | 1e-5, 1e-4, 1e-3 |

> Lưu ý trung thực (theo [Back_End/AGENTS.md](../../Back_End/AGENTS.md)): trong benchmark, Swin U-Net (như U-Net) **không qua
> bước dò thông số**, dùng cấu hình mặc định ở trên — phải ghi rõ trong báo cáo. Transformer thường nhạy với siêu tham số hơn
> CNN, nên Swin có thể bị thiệt hơn; đây là một hướng thử thêm nếu còn GPU.

## 2.4 Huấn luyện

Dữ liệu: ERA5 (CDS hoặc ARCO-ERA5) → `preprocess_era5` → kho 6 giờ memmap. Chia **theo thời gian**: train 2018–2021, val
2022, test 2023–2024.

| Mục | Giá trị (`era5_vn.yaml`) |
|---|---|
| Loss | MSE trên phần dư đã chuẩn hóa, có trọng số theo biến |
| Optimizer | AdamW, lr 1e-3, weight decay 1e-4 |
| Lịch lr | cosine + warmup 1 epoch (Transformer thường cần warmup) |
| Khác | AMP, grad clip 1.0, early stopping patience 6, tối đa 40 epoch, batch 16 |

**Hai giai đoạn** (giống mọi mô hình): (1) 1 bước 6 h; (2) tinh chỉnh cuộn 3 bước (batch 8, lr 3e-4, 10 epoch).
**Chọn checkpoint** theo sai số cuộn 12 bước trên val, hạn 24–72 h. **Cuộn**: `x_next = x_t + F_θ(...) · diff_std`, kẹp
giới hạn vật lý, điểm sương ≤ nhiệt độ.

```bash
python -m training.train --config configs/swin_unet.yaml
python -m training.benchmark run --configs configs/swin_unet.yaml ... --seeds 1 2 3 --root $WT/benchmark
```

## 2.5 Đánh giá và kết quả

Luật thi đấu, chỉ số và tiêu chí như các mô hình khác: RMSE / persistence (6 chỉ số, 24–72 h, VN, val), 3 seed, mean ± std;
trong khoảng mean + std của mô hình đầu thì coi như ngang → chọn mô hình ít tham số hơn.

(Theo [Back_End/AGENTS.md](../../Back_End/AGENTS.md) mục 4, cập nhật 15/12 với seed 1, 2; báo cáo đầy đủ ở
`ai-engine/artifacts/benchmark_all/report/results.md` trên máy chủ dự án, không có trong repo.)

| Mô hình | RMSE / persistence | Seed |
|---|---|---|
| U-Net | **0,542 ± 0,005** | 3 |
| **Swin U-Net** | **0,569 ± 0,008** | 3 |
| U-Net + attention | 0,570 ± 0,007 | 3 |
| ConvLSTM | 0,617 ± 0,002 | 2 |

Nhận xét:
- Khoảng Swin (0,561–0,577) **không chạm** U-Net (0,537–0,547) → thua thật.
- Swin và U-Net + attention **chồng khoảng** → coi như ngang nhau.
- std của Swin lớn nhất (0,008) → kết quả **nhạy với seed** hơn, phù hợp nhận định Transformer khó tối ưu hơn.
- Giả thuyết vì sao thua U-Net (**chưa kiểm chứng**): dữ liệu train ~4 năm là ít với Transformer; patch 2 × 2 + attention
  cục bộ không có lợi thế rõ so với conv 3×3 khi thời tiết 6 h chủ yếu lan cục bộ; không được dò thông số.
- Trạng thái: **DRAFT**, artifact đã nạp và chạy mô phỏng được.

## 2.6 Từ mô hình tới tính năng Mô phỏng

```mermaid
flowchart LR
    ex["training.export --run #lt;run#gt;<br/>model.json, model.pt, stats.json,<br/>static.npz, climatology.npz"]
    rg["training.register_model<br/>bản DRAFT"]
    ad["ADMIN: TESTING → DEPLOYED"]
    eng["ai-engine nạp<br/>/v1/simulate"]
    ex --> rg --> ad --> eng
```

`UNetEmulator` (`ai-engine/models_impl/unet_emulator.py`) dựng mạng theo `architecture.entrypoint` nên chạy Swin không cần sửa
server. Một lần mô phỏng: đồng hóa OI (`x_a = x_b + K(y − H x_b)`) → áp điều chỉnh vùng R → cuộn song song đối chứng và kịch
bản → kết quả = nền + (kịch bản − đối chứng) → `SHOCK` hoặc `SUSTAINED`. Chi tiết: [05-unet.md](05-unet.md) mục 2.6.

## 2.7 Tự kiểm tra

**Phase 1**
1. Mô hình dùng cho tính năng nào? Có dùng để dự báo hằng ngày không?
2. Giải thích "attention" và "cửa sổ dịch chuyển" bằng ví dụ phòng họp.
3. Vì sao đưa Swin U-Net vào thi đấu, mà không dùng GraphCast / Pangu-Weather?
4. Swin xếp thứ mấy? Bài học rút ra là gì?

**Phase 2**
5. Vẽ lại sơ đồ Swin U-Net với kích thước token ở từng tầng. Vì sao đệm lên bội số 32?
6. W-MSA và SW-MSA khác nhau thế nào? Vì sao cần mặt nạ −100 sau khi `torch.roll`?
7. Relative position bias là gì? Khác mã hóa vị trí sin/cos của Attention U-Net ở đâu?
8. PatchMerging và PatchExpanding tương ứng với thao tác nào trong U-Net?
9. Kể 3 điểm bản dự án khác Swin-Unet gốc và lý do.
10. Swin U-Net có attention toàn miền không? So sánh với Attention U-Net.
11. Dựa vào mean ± std, kết luận gì về Swin so với U-Net và U-Net + attention?

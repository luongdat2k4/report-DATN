# 3. Mô hình Attention U-Net (U-Net + attention)

File này chia hai phần:

- **Phase 1 – Hiểu bằng ngôn ngữ đời thường**: không cần biết lập trình hay toán. Mô hình dùng để làm gì, chạy thế nào,
  vì sao lại dùng nó.
- **Phase 2 – Đi sâu kỹ thuật**: kiến trúc mạng, code, công thức, cách huấn luyện, đánh giá, kết quả.

Các mô hình khác: [05-unet.md](05-unet.md) (nền của mô hình này, nên đọc trước), [06-swin-unet.md](06-swin-unet.md),
[04-convlstm.md](04-convlstm.md).

---

# PHASE 1 — Hiểu bằng ngôn ngữ đời thường

## 1.1 Mô hình này dùng để làm gì trong dự án?

Hãy tưởng tượng một **"trò chơi giả lập thời tiết"** của Việt Nam. Bạn hỏi:

> *"Nếu đợt không khí lạnh hôm 24/11 mạnh hơn một nửa thì các tỉnh miền Bắc lạnh thêm bao nhiêu?"*
> *"Nếu Hà Nội tự nhiên nóng hơn 2 °C thì vài ngày tới quanh đó thay đổi thế nào?"*

Ngoài đời không thể "làm lại" một ngày thời tiết để thử. Mô hình AI cho phép **thử trên máy**. Đó là tính năng
**Mô phỏng what-if** (nếu… thì…), hay còn gọi là **bản sao số (digital twin)** của bầu khí quyển.

Lưu ý quan trọng: **dự báo thời tiết hằng ngày** trên web / app **không** do mô hình này làm (dự báo lấy từ Open-Meteo).
Mô hình chỉ dùng cho **giả lập kịch bản**.

## 1.2 Mô hình "học" cái gì?

Mô hình được cho xem **rất nhiều "ảnh chụp" bầu trời** trong quá khứ (dữ liệu ERA5 của châu Âu, nhiều năm, cứ 6 tiếng
một ảnh). Mỗi "ảnh" không phải ảnh thật mà là một **tấm bản đồ số** phủ Việt Nam và vùng xung quanh, chia thành lưới ô
vuông (~28 km mỗi ô). Mỗi ô ghi: nhiệt độ, độ ẩm, gió, khí áp, mưa, mây…

Mô hình học đúng một kỹ năng:

> **Nhìn bản đồ thời tiết bây giờ (và 6 tiếng trước) → đoán bản đồ 6 tiếng sau sẽ thay đổi thế nào.**

Muốn biết 3 ngày sau? Cho nó đoán 6 tiếng, lấy kết quả đó đoán tiếp 6 tiếng nữa… lặp 12 lần. Giống như **xem phim từng
khung hình**: biết khung này thì đoán khung tiếp theo.

Mẹo nhỏ: mô hình **không đoán lại cả bản đồ**, chỉ đoán **phần thay đổi** ("chỗ này ấm thêm 1 độ, chỗ kia gió mạnh lên").
Giống như dự báo "giá vàng mai tăng 50 nghìn" dễ hơn đoán thẳng "giá vàng mai là bao nhiêu".

## 1.3 U-Net là gì? (phần "mắt nhìn gần")

Hình dung bạn là **chuyên gia đọc bản đồ thời tiết** làm theo 3 bước:

1. **Nhìn kỹ từng vùng nhỏ** (một tỉnh): ở đây đang mưa, gió thổi về hướng nào.
2. **Lùi ra xa dần** để thấy bức tranh lớn hơn: cả miền Bắc đang có khối khí lạnh tràn xuống.
3. **Tiến lại gần** để vẽ dự đoán chi tiết cho từng tỉnh, **vừa dựa vào bức tranh lớn vừa nhớ lại chi tiết** đã thấy ở bước 1.

Đó chính là **U-Net**: đi xuống (thu nhỏ để hiểu toàn cảnh) rồi đi lên (phóng to để vẽ chi tiết), có các "đường tắt" mang
chi tiết từ lúc đi xuống sang lúc đi lên. Vẽ ra trông như chữ **U**, nên gọi là U-Net.

Điểm yếu: U-Net nhìn theo kiểu **"nhìn hàng xóm"** — mỗi ô chủ yếu để ý các ô xung quanh. Muốn biết chuyện xảy ra ở rất xa
(áp cao Siberia cách hàng nghìn km đẩy không khí lạnh xuống) thì phải "truyền tin" qua rất nhiều ô.

## 1.4 "Attention" thêm vào để làm gì? (phần "mắt nhìn xa")

**Attention (cơ chế chú ý)** — cùng loại công nghệ đứng sau ChatGPT — cho phép **mỗi ô trên bản đồ "liếc" thẳng tới bất
kỳ ô nào khác**, rồi tự quyết định ô nào đáng chú ý.

Ví dụ đời thường: trong một cuộc họp lớn, thay vì chỉ nói chuyện với người ngồi cạnh (U-Net), mỗi người được **nghe trực
tiếp bất kỳ ai** trong phòng và tự chọn nghe ai quan trọng (attention). Với thời tiết: ô Hà Nội có thể "chú ý" ngay tới
vùng áp cao phía Bắc hay cơn bão ngoài biển, không cần truyền tin qua từng ô.

Vì "nghe tất cả mọi người" rất tốn công, dự án đặt attention ở **chỗ bản đồ đã thu nhỏ nhất** (đáy chữ U, chỉ còn vài
trăm ô) → vừa nhìn được toàn miền, vừa rẻ.

> **Attention U-Net của dự án = U-Net ("mắt nhìn gần") + Attention ở đáy chữ U ("mắt nhìn xa").**

## 1.5 Khi người dùng bấm "Chạy mô phỏng" thì chuyện gì xảy ra?

1. Hệ thống dựng **bản đồ thời tiết hiện tại** từ số liệu của 34 tỉnh.
2. Tạo **hai bản sao** của bản đồ đó:
   - **Bản gốc** — để nguyên.
   - **Bản kịch bản** — sửa theo yêu cầu (vd. Hà Nội nóng thêm 2 °C).
3. Cho mô hình **chạy cả hai bản** tiến lên từng bước 6 tiếng.
4. **So sánh hai bản**: chênh lệch chính là "ảnh hưởng của kịch bản". Cộng chênh lệch này vào dự báo thật → kết quả hiển thị.

Vì sao làm hai bản? Mô hình nào cũng có sai số. Nhưng **cùng một mô hình sai thì sai giống nhau ở cả hai bản**, trừ nhau là
sai số biến mất, chỉ còn lại tác động của kịch bản. Giống như **cân bì**: đặt cùng một cái hộp lên cân, trừ đi khối lượng
hộp thì còn đúng khối lượng hàng.

## 1.6 Vì sao lại dùng mô hình này? Có tốt nhất không?

Dự án **không chọn trước** mô hình nào. Nhóm cho **4 mô hình "thi đấu" cùng luật** (cùng dữ liệu, cùng thời gian luyện,
cùng cách chấm điểm), rồi chọn theo điểm:

| Mô hình | Ý tưởng | Điểm (càng thấp càng tốt) |
|---|---|---|
| U-Net | chỉ "mắt nhìn gần" | **0,542** 🥇 |
| Swin U-Net | toàn bộ là attention | 0,569 |
| **Attention U-Net** | nhìn gần + nhìn xa | 0,570 |
| ConvLSTM | có "trí nhớ" theo thời gian | 0,617 |

*Điểm = sai số của mô hình so với cách đoán ngây thơ nhất "thời tiết 3 ngày sau giống hệt bây giờ". 0,57 nghĩa là sai số
chỉ còn khoảng 57% so với cách đoán ngây thơ đó.*

Kết luận dễ hiểu:
- Attention U-Net **dùng được, tốt hơn hẳn đoán ngây thơ**, nhưng **không thắng** U-Net thuần. Thêm "mắt nhìn xa" chưa giúp
  ích nhiều ở bài toán này.
- Vì vậy bản đang chạy thật trong hệ thống là **U-Net**; Attention U-Net được giữ ở trạng thái **bản nháp (DRAFT)**, đã thử
  nạp và mô phỏng được.
- Lý do vẫn đưa Attention U-Net vào thi đấu: đây là hướng **lai CNN + Transformer** đang phổ biến; muốn biết nó có hơn
  không thì phải **thử bằng số liệu** chứ không đoán.

---

# PHASE 2 — Đi sâu kỹ thuật

## 2.1 Bài toán chính xác

```
x_{t+6h} = x_t + F_θ( x_t, x_{t−6h}, s, τ_t )
```

| Ký hiệu | Ý nghĩa |
|---|---|
| `x_t` | trạng thái lưới tại t: 7 biến bề mặt (`t2m`, `d2m`, `u10`, `v10`, `msl`, `tp`, `tcc`) + `z, t, u, v, q` ở 850/500 hPa → **C = 17** |
| `s` | biến tĩnh: mặt nạ đất/biển, độ cao địa hình (2 kênh) |
| `τ_t` | sin/cos ngày trong năm, sin/cos giờ trong ngày (4 kênh) |
| `F_θ` | mạng nơ-ron (ở đây: `UNetAttention`) |

- Vùng tính toán 0–35°N, 90–130°E, ERA5 0,25° → lưới **141 × 161**; chấm điểm chỉ trong lãnh thổ Việt Nam (462 ô).
- Đầu vào mạng: `[x_t | x_{t−6h} | s | τ]` = 2·17 + 2 + 4 = **40 kênh** → tensor `(B, 40, 141, 161)`.
- Đầu ra: phần dư 6 h đã chuẩn hóa `(B, 17, 141, 161)`.
- Chuẩn hóa z-score theo biến (mưa `log1p` trước), thống kê chỉ trên train (`Normalizer` trong `emulator_core.py`).

## 2.2 Phân biệt với Attention U-Net kinh điển

| | Attention U-Net (Oktay et al., 2018) | Mô hình của dự án (`unet_attn.py`) |
|---|---|---|
| Attention đặt ở | các **skip connection** (attention gate lọc đặc trưng encoder trước khi nối sang decoder) | **bottleneck** (tầng đáy) |
| Loại attention | additive gate, cho ra hệ số 0–1 theo không gian | **multi-head self-attention** (Transformer encoder) |
| Mục đích | tập trung vào vùng quan trọng (ảnh y tế) | bắt **tương tác ở xa** trên cả miền |
| Gần với | — | TransUNet (lai CNN + Transformer) |

→ Trong báo cáo nên gọi là **"U-Net + attention ở tầng đáy"** hoặc **"U-Net lai Transformer"** và nói rõ điểm khác này.

## 2.3 Kiến trúc chi tiết

Code: [ai-engine/models_impl/networks/unet.py](../../Back_End/ai-engine/models_impl/networks/unet.py),
[unet_attn.py](../../Back_End/ai-engine/models_impl/networks/unet_attn.py).

```mermaid
flowchart TB
    in["Đầu vào (B, 40, 141, 161)<br/>đệm replicate lên 144×168 (bội số 2^depth = 8)"]

    subgraph enc["Nhánh mã hóa (giống U-Net)"]
        e0["stem: ConvBlock 40→32<br/>32 × 144×168"]
        e1["down Conv3×3 s2 + ConvBlock 32→64<br/>64 × 72×84"]
        e2["down Conv3×3 s2 + ConvBlock 64→128<br/>128 × 36×42"]
        e3["down Conv3×3 s2 + ConvBlock 128→256<br/>256 × 18×21"]
    end

    bott["BottleneckTransformer<br/>2 khối, 4 đầu, 378 token × 256<br/>CHỖ KHÁC DUY NHẤT so với U-Net"]

    subgraph dec["Nhánh giải mã (giống U-Net)"]
        d2["bilinear ↑ + Conv1×1 256→128<br/>concat skip₂ → ConvBlock 256→128"]
        d1["bilinear ↑ + Conv1×1 128→64<br/>concat skip₁ → ConvBlock 128→64"]
        d0["bilinear ↑ + Conv1×1 64→32<br/>concat skip₀ → ConvBlock 64→32"]
    end

    head["head: Conv1×1 32→17 (khởi tạo 0)<br/>cắt về 141×161 → phần dư 6 h"]

    in --> e0 --> e1 --> e2 --> e3 --> bott --> d2 --> d1 --> d0 --> head
    e2 -.->|"skip₂"| d2
    e1 -.->|"skip₁"| d1
    e0 -.->|"skip₀"| d0

    style bott fill:#fde68a,stroke:#b45309,stroke-width:2px
```

Bên trong `BottleneckTransformer`:

```mermaid
flowchart LR
    x["x (B, 256, 18, 21)"] --> flat["trải thành token<br/>(B, 378, 256)"]
    pos["mã hóa vị trí sin/cos 2D"] --> add(("+"))
    flat --> add --> enc["Transformer encoder<br/>pre-norm, 4 đầu, MLP 512, GELU<br/>× attn_blocks"]
    enc --> sub(("−"))
    add -->|"tokens"| sub
    sub -->|"delta"| plus(("+"))
    x -->|"nhánh tắt"| plus
    plus --> out["x + delta (B, 256, 18, 21)"]
```

- `ConvBlock` = (Conv3×3 → GroupNorm → SiLU → [Dropout2d] → Conv3×3 → GroupNorm → SiLU) + nhánh tắt (conv1×1 nếu đổi
  số kênh). GroupNorm thay BatchNorm vì batch nhỏ.
- Phóng to bằng **bilinear + conv1×1** thay ConvTranspose → tránh vân bàn cờ.
- **Head khởi tạo 0** → lúc đầu `F_θ = 0` → mô hình = persistence; train ổn định từ bước đầu.

### Code thay đổi so với U-Net

```python
class UNetAttention(UNet):
    def __init__(self, in_channels, out_channels, base_channels=32, depth=3, dropout=0.0,
                 attn_blocks=2, attn_heads=4):
        super().__init__(in_channels, out_channels, base_channels=base_channels, depth=depth, dropout=dropout)
        self.bottleneck = BottleneckTransformer(base_channels * (2 ** depth), attn_blocks, attn_heads, dropout)
```

U-Net gốc có `self.bottleneck = nn.Identity()`; lớp con chỉ thay đúng chỗ này → mọi thứ khác (encoder, decoder, head)
giống hệt, nên so sánh hai mô hình là **so sánh đúng tác dụng của attention**.

### BottleneckTransformer

```python
def forward(self, x):                                   # x: (B, C=256, H=18, W=21)
    b, c, h, w = x.shape
    tokens = x.flatten(2).transpose(1, 2) + sincos_position_2d(h, w, c, ...)   # (B, 378, 256)
    delta = self.encoder(tokens) - tokens               # chỉ lấy phần Transformer thay đổi
    return x + delta.transpose(1, 2).reshape(b, c, h, w)
```

1. **Token hóa**: mỗi ô của lưới đáy là một token → 18 × 21 = **378 token**, mỗi token 256 chiều.
2. **Mã hóa vị trí sin/cos 2D** (`sincos_position_2d`): ½ kênh mã hóa hàng, ½ kênh mã hóa cột, mỗi nửa gồm sin + cos với
   tần số `exp(−k · ln(10000)/quarter)`. Không cần học → chạy được với **kích thước lưới bất kỳ** (vd. thí nghiệm vùng hẹp).
   Vì vậy số kênh phải chia hết cho 4.
3. **Transformer encoder** (`nn.TransformerEncoderLayer`): `d_model=256`, `nhead=4`, `dim_feedforward=512` (mlp_ratio 2),
   GELU, **pre-norm** (`norm_first=True`, ổn định hơn khi train), `batch_first=True`.
4. **Chỉ cộng `delta`**: mã hóa vị trí đã cộng vào token, nếu trả thẳng đầu ra encoder thì vị trí sẽ "lẫn" vào đặc trưng
   đưa sang decoder. Trừ `tokens` đi rồi cộng vào `x` gốc → nhánh tắt kiểu residual, vị trí không bị mang theo.

### Self-attention (nhắc công thức)

```
Q = X W_Q,  K = X W_K,  V = X W_V
Attention(Q, K, V) = softmax( Q Kᵀ / √d_k ) V
MultiHead(X) = Concat(head₁, …, head_h) W_O,   d_k = 256 / 4 = 64
```

Ma trận attention kích thước 378 × 378 → mỗi ô ở tầng đáy (mỗi ô ≈ 8 × 8 ô gốc ≈ 220 km) kết nối trực tiếp với mọi ô khác
của miền 0–35°N, 90–130°E. Chi phí O(N²) với N = 378 là nhỏ; nếu đặt ở độ phân giải gốc (N ≈ 22.700) thì không khả thi.

## 2.4 Cấu hình và dò siêu tham số

[ai-training/configs/unet_attn.yaml](../../Back_End/ai-training/configs/unet_attn.yaml) (kế thừa `era5_vn.yaml`):

```yaml
model:
  type: unet_attn
  base_channels: 32
  depth: 3
  attn_blocks: 2
  attn_heads: 4
```

Không gian dò Optuna TPE (`training/sweep.py`, 12 lượt, 8 epoch, train rút gọn 2018–2021):

| Tham số | Giá trị thử |
|---|---|
| `base_channels` | 24, 32, 48 |
| `depth` | 2 – 4 |
| `attn_blocks` | 1, 2, 4 |
| `attn_heads` | 4, 8 |
| `lr` | 2e-4 – 3e-3 (thang log) |
| `weight_decay` | 1e-5, 1e-4, 1e-3 |

## 2.5 Huấn luyện

Dữ liệu: ERA5 (Copernicus CDS hoặc ARCO-ERA5 trên Google Cloud) → `preprocess_era5` → kho 6 giờ dạng memmap.
Chia **theo thời gian**: train 2010–2021 (kho thực tế bắt đầu 2018 → **train thực tế 2018–2021**), val 2022, test 2023–2024.

| Mục | Giá trị (`era5_vn.yaml`) |
|---|---|
| Loss | MSE trên phần dư đã chuẩn hóa, có trọng số theo biến |
| Optimizer | AdamW, lr 1e-3, weight decay 1e-4 |
| Lịch lr | cosine + warmup 1 epoch |
| Khác | AMP (mixed precision), grad clip 1.0, early stopping patience 6, tối đa 40 epoch, batch 16 (GPU T4 16 GB) |

**Hai giai đoạn**:
1. **1 bước** (dự đoán 6 h).
2. **Tinh chỉnh cuộn 3 bước** (`rollout_steps: 3`, khởi tạo từ `best.pt` giai đoạn 1, batch 8, lr 3e-4, 10 epoch, patience 4):
   loss cộng qua 3 bước → mô hình học sửa sai số tích lũy của chính nó, giảm **trôi (drift)** khi cuộn dài.

**Chọn checkpoint**: `select_by: rollout` — cuộn 12 bước (72 h) trên 64 mốc val, chỉ tính hạn 24–72 h. Chọn theo đúng
cách mô hình được dùng khi mô phỏng, không theo loss 6 giờ.

**Cuộn tự hồi quy** (`EmulatorStepper.rollout`): `(x_{t−6}, x_t) → x_{t+6} → (x_t, x_{t+6}) → x_{t+12} → …`. Mỗi bước:
`x_next = x_t + F_θ(...) · diff_std` (phần dư được chuẩn hóa theo độ lệch chuẩn của *thay đổi* 6 h), rồi **kẹp** trong giới
hạn vật lý và ép điểm sương ≤ nhiệt độ (`EmulatorStepper.clamp`).

Chạy trên Colab / Kaggle theo `ai-training/notebooks/train_colab.ipynb`:

```bash
python -m training.sweep --config configs/unet_attn.yaml --trials 12 --epochs 8 --train-range 2018-01-01 2021-12-31T18:00:00 --out $WT/sweep/unet_attn
python -m training.benchmark run --configs configs/unet_attn.yaml ... --seeds 1 2 3 --sweep-root $WT/sweep --root $WT/benchmark
```

## 2.6 Đánh giá và kết quả

**Luật thi đấu**: cùng dữ liệu, cùng cách chia, cùng loss, cùng hai giai đoạn, **cùng ngân sách dò thông số**; chọn trên val,
test chỉ dùng một lần; 3 seed, báo mean ± std. Mốc so sánh: Persistence, Climatology.

**Chỉ số** (`training.rollout`, trong lãnh thổ VN): RMSE 6 chỉ số theo hạn 6–168 h; ACC (tương quan dị thường); CSI / POD /
FAR của mưa ở 0,1 / 0,5 / 2 mm/h; thời gian một bước; số tham số.

**Tiêu chí chọn**: tỉ số RMSE mô hình / RMSE persistence (6 chỉ số, 24–72 h, VN, val), thấp nhất thắng; trong khoảng
mean + std của mô hình đứng đầu thì coi như ngang → chọn mô hình ít tham số hơn.

**Kết quả** (theo [Back_End/AGENTS.md](../../Back_End/AGENTS.md) mục 4; báo cáo đầy đủ ở
`ai-engine/artifacts/benchmark_all/report/results.md` trên máy chủ dự án, không có trong repo):

| Mô hình | RMSE / persistence | Seed |
|---|---|---|
| U-Net | **0,542 ± 0,005** | 3 |
| Swin U-Net | 0,569 ± 0,008 | 3 |
| **U-Net + attention** | **0,570 ± 0,007** | 3 |
| ConvLSTM | 0,617 ± 0,002 | 2 |

Nhận xét:
- Khoảng U-Net + attention (0,563–0,577) **không chạm** khoảng của U-Net (0,537–0,547) → kém hơn thật, không phải do nhiễu
  seed.
- Attention U-Net ngang Swin U-Net.
- Giả thuyết vì sao attention không giúp (**chưa kiểm chứng bằng thí nghiệm**): ở hạn 24–72 h, 3 tầng U + vùng đệm rộng đã
  đủ tầm nhìn; Transformer thêm tham số trong khi dữ liệu train thực tế chỉ 4 năm. Muốn khẳng định cần ablation (vd. thay
  số khối attention, thử hạn dài hơn).
- Trạng thái: **DRAFT** trong `ai_model_versions`; artifact đã nạp và chạy mô phỏng được. Bản DEPLOYED là U-Net.

## 2.7 Từ mô hình tới tính năng Mô phỏng

```mermaid
flowchart LR
    ex["training.export --run #lt;run#gt;<br/>model.json, model.pt, stats.json,<br/>static.npz, climatology.npz"]
    ro["training.rollout --update-artifact<br/>ghi chỉ số 24/48/72 h vào manifest"]
    rg["training.register_model<br/>bản DRAFT trong MongoDB"]
    ad["Dữ liệu & AI → Model AI (ADMIN)<br/>TESTING → DEPLOYED"]
    eng["ai-engine nạp<br/>/v1/simulate"]
    ex --> ro --> rg --> ad --> eng
```

`UNetEmulator` (`ai-engine/models_impl/unet_emulator.py`) dựng lại mạng theo `architecture.entrypoint` trong manifest, nên
dùng chung cho U-Net, U-Net + attention, Swin, ConvLSTM. Luồng một lần mô phỏng:

1. **Đồng hóa OI**: `x_a = x_b + K(y − H x_b)`, `K = B Hᵀ (H B Hᵀ + R)⁻¹`, `B_ij = exp(−d²/2L²)`; `x_b` khí hậu, `y` giá trị 34
   tâm tỉnh; L / nhiễu theo biến (vd. t2m 200 km, msl 400 km) ước lượng bằng `training.calibrate_analysis`.
2. **Áp điều chỉnh** trong vùng R: lõi = √(diện tích tỉnh / π), tắt dần Gauss, trộn 27,8 km giữa tỉnh kề nhau.
3. **Cuộn song song** bản đối chứng và bản kịch bản, ⌈H/6⌉ bước.
4. **Kết quả** = dự báo gốc + (kịch bản − đối chứng) (nhiệt, ẩm, áp, mây: cộng; mưa, gió: nhân), nội suy về từng giờ.
5. Chế độ `SHOCK` (thay đổi một lần tại t0) hoặc `SUSTAINED` (giữ chỉ số đã chỉnh sau mỗi bước).

## 2.8 Tự kiểm tra

**Phase 1**
1. Mô hình dùng cho tính năng nào? Có dùng để dự báo hằng ngày không?
2. Giải thích "U-Net" và "attention" bằng ví dụ đời thường.
3. Vì sao chạy hai bản (gốc và kịch bản) rồi lấy chênh lệch?
4. Vì sao hệ thống chạy U-Net mà không chạy Attention U-Net?

**Phase 2**
5. Đầu vào có bao nhiêu kênh, gồm những gì? Lưới tầng đáy kích thước bao nhiêu?
6. Mô hình của dự án khác Attention U-Net của Oktay (2018) ở đâu?
7. Vì sao đặt Transformer ở tầng đáy chứ không ở độ phân giải gốc?
8. Vì sao `BottleneckTransformer` trả `x + delta` thay vì đầu ra encoder?
9. Vì sao dùng mã hóa vị trí sin/cos cố định thay vì học?
10. Vì sao head khởi tạo 0? Giai đoạn 2 giải quyết vấn đề gì?
11. Dựa vào mean ± std, có thể kết luận U-Net + attention kém U-Net không?

# 4. Mô hình ConvLSTM

File này chia hai phần:

- **Phase 1 – Hiểu bằng ngôn ngữ đời thường**: không cần biết lập trình hay toán. Mô hình dùng để làm gì, chạy thế nào,
  vì sao lại dùng nó.
- **Phase 2 – Đi sâu kỹ thuật**: kiến trúc mạng, code, công thức, cách huấn luyện, đánh giá, kết quả.

Các mô hình khác: [05-unet.md](05-unet.md), [03-attention-unet.md](03-attention-unet.md), [06-swin-unet.md](06-swin-unet.md).

---

# PHASE 1 — Hiểu bằng ngôn ngữ đời thường

## 1.1 Mô hình này dùng để làm gì trong dự án?

Dự án có tính năng **Mô phỏng what-if** (nếu… thì…): người dùng đặt câu hỏi kiểu

> *"Nếu đợt không khí lạnh hôm 24/11 mạnh hơn một nửa thì miền Bắc lạnh thêm bao nhiêu?"*
> *"Nếu Hà Nội nóng hơn 2 °C thì vài ngày tới quanh đó thay đổi thế nào?"*

Ngoài đời không thể làm lại một ngày thời tiết để thử, nên cần một **"bản sao số" của bầu khí quyển** chạy trên máy. Mô hình
AI là "động cơ" của bản sao số đó: **nhìn thời tiết bây giờ → đoán 6 tiếng sau thay đổi thế nào**, lặp nhiều lần để ra 3
ngày, 7 ngày.

**Dự báo hằng ngày** trên web / app **không** dùng mô hình này (lấy từ Open-Meteo). Mô hình chỉ dùng để **giả lập kịch bản**.

## 1.2 Mô hình học từ đâu?

Từ **dữ liệu ERA5** — "cuốn nhật ký thời tiết" của châu Âu, ghi lại thời tiết toàn cầu nhiều năm. Dự án cắt vùng phủ Việt
Nam và xung quanh, chia thành lưới ô vuông (~28 km mỗi ô), cứ 6 tiếng có một **"tấm bản đồ số"**: mỗi ô ghi nhiệt độ, độ ẩm,
gió, khí áp, mưa, mây…

Mô hình được xem hàng nghìn cặp "bản đồ bây giờ → bản đồ 6 tiếng sau" để tự rút ra quy luật: gió thổi thì khối khí lạnh
trôi đi đâu, khí áp tụt thì gió đổi ra sao…

## 1.3 ConvLSTM là gì? Giải thích bằng ví dụ đời thường

Tên gồm hai phần, mỗi phần là một "năng lực":

### "LSTM" = có trí nhớ

Hãy nghĩ tới **người xem phim**. Xem một khung hình đứng yên, bạn không biết xe đang chạy hay đứng. Nhưng nếu **nhớ khung
hình trước**, bạn biết ngay xe đang chạy về phía nào, nhanh hay chậm.

LSTM là kiểu mạng **có một "cuốn sổ ghi nhớ"**. Mỗi khi xem khung mới, nó tự quyết định:
- **Quên** điều gì không còn quan trọng (cổng quên),
- **Ghi thêm** điều gì mới (cổng vào),
- **Nói ra** điều gì để dùng cho dự đoán (cổng ra).

Với thời tiết: nhìn bản đồ 6 tiếng trước rồi bản đồ bây giờ, mô hình "nhớ" được **xu hướng** — khối khí lạnh đang tiến
xuống, cơn mưa đang mạnh dần hay yếu đi.

### "Conv" = nhìn theo không gian

LSTM bình thường chỉ ghi nhớ một dãy số (ví dụ nhiệt độ của **một** điểm theo thời gian). Nhưng thời tiết là **bản đồ**: ô
này ảnh hưởng ô bên cạnh. "Conv" (tích chập) giống **một chiếc kính lúp trượt trên bản đồ**, mỗi lần nhìn một ô cùng các ô
xung quanh.

> **ConvLSTM = mỗi ô trên bản đồ có một "cuốn sổ ghi nhớ" riêng, và các ô hàng xóm trao đổi sổ với nhau.**

Nhờ vậy mô hình vừa hiểu **chuyển động theo thời gian** (trí nhớ), vừa hiểu **lan truyền theo không gian** (hàng xóm).

## 1.4 Cách mô hình chạy trong dự án (dễ hiểu)

Mỗi lần dự đoán, mô hình được cho xem **2 khung hình**: bản đồ **6 tiếng trước** và bản đồ **bây giờ**.

1. Xem khung "6 tiếng trước" → ghi vào sổ nhớ.
2. Xem khung "bây giờ" → cập nhật sổ (đã biết xu hướng đang đi về đâu).
3. Từ sổ nhớ, vẽ ra **phần thay đổi** của 6 tiếng tới (không vẽ lại cả bản đồ — chỉ "chỗ này ấm thêm 1 độ, chỗ kia gió
   mạnh lên"; giống đoán "giá vàng mai tăng bao nhiêu" dễ hơn đoán thẳng giá).
4. Lấy kết quả làm "bây giờ" mới, lặp lại để đi tiếp 12, 18, 24… tiếng.

Để tiết kiệm sức, mô hình **xem bản đồ ở dạng thu nhỏ một nửa** khi ghi nhớ, rồi phóng to lại và **nhìn lại bản đồ gốc** để
không mất chi tiết.

Khi người dùng chạy mô phỏng, hệ thống cho mô hình chạy **hai bản**: một bản để nguyên, một bản đã sửa theo kịch bản. Lấy
**chênh lệch** giữa hai bản cộng vào dự báo thật. Vì mô hình sai thì sai giống nhau ở cả hai bản, trừ nhau sai số biến mất
(giống **cân bì**: trừ khối lượng hộp để còn đúng khối lượng hàng).

## 1.5 Vì sao lại dùng ConvLSTM? Kết quả ra sao?

**Lý do đưa vào**: ConvLSTM (Shi và cộng sự, 2015) là mô hình **kinh điển cho dự báo thời tiết bằng học sâu** — bài báo gốc
dùng nó để dự báo mưa ngắn hạn từ ảnh radar. Thời tiết là **chuyển động theo thời gian trên bản đồ**, đúng thế mạnh của
ConvLSTM. Nó đại diện cho họ **mạng hồi quy (có trí nhớ)** trong cuộc thi.

**Cuộc thi**: nhóm không chọn trước, mà cho **4 mô hình thi cùng luật** (cùng dữ liệu, cùng cách chấm), chọn theo điểm:

| Mô hình | Ý tưởng | Điểm (càng thấp càng tốt) |
|---|---|---|
| U-Net | nhìn bản đồ nhiều mức (gần + xa) | **0,542** 🥇 |
| Swin U-Net | attention toàn phần | 0,569 |
| Attention U-Net | U-Net + attention | 0,570 |
| **ConvLSTM** | có trí nhớ theo thời gian | **0,617** |

*Điểm = sai số của mô hình chia cho sai số của cách đoán ngây thơ "3 ngày sau giống hệt bây giờ". 0,617 nghĩa là sai số còn
khoảng 62% so với cách đoán ngây thơ.*

Kết luận dễ hiểu:
- ConvLSTM **tốt hơn hẳn đoán ngây thơ**, nhưng **đứng cuối** trong 4 mô hình.
- Lý do chính: trong bài toán này mô hình **chỉ được xem 2 khung hình**, nên "trí nhớ dài" — thế mạnh lớn nhất của LSTM — gần
  như không được dùng. Nó lại phải xem bản đồ đã thu nhỏ, mất bớt chi tiết.
- ConvLSTM cũng **chậm nhất** (phải xem lần lượt từng khung, không làm song song được), nên được luyện "nhẹ" hơn: 2 lần
  luyện độc lập thay vì 3.
- Lịch sử: ConvLSTM 1.0.0 từng là bản **triển khai chạy thật**; ngày 8/12, khi có kết quả thi đấu của cả 4 mô hình, hệ thống
  chuyển sang U-Net và ConvLSTM được **cho nghỉ (RETIRED)**. Đây là ví dụ tốt cho báo cáo: **chọn mô hình bằng số liệu**, không theo cảm tính.

---

# PHASE 2 — Đi sâu kỹ thuật

## 2.1 Bài toán chính xác

```
x_{t+6h} = x_t + F_θ( x_t, x_{t−6h}, s, τ_t )
```

| Ký hiệu | Ý nghĩa |
|---|---|
| `x_t` | trạng thái lưới: 7 biến bề mặt (`t2m`, `d2m`, `u10`, `v10`, `msl`, `tp`, `tcc`) + `z, t, u, v, q` ở 850/500 hPa → **C = 17** |
| `s` | mặt nạ đất/biển, độ cao địa hình (2 kênh) |
| `τ_t` | sin/cos ngày trong năm, sin/cos giờ trong ngày (4 kênh) |
| `F_θ` | `ConvLSTMNet` |

- Lưới ERA5 0,25°, vùng 0–35°N, 90–130°E → **141 × 161**; chấm điểm chỉ trong lãnh thổ Việt Nam (462 ô).
- Đầu vào (giống mọi mô hình khác): `[x_t | x_{t−6h} | s | τ]` = **40 kênh**.
- Đầu ra: phần dư 6 h đã chuẩn hóa, 17 kênh. Chuẩn hóa z-score theo biến (mưa `log1p`), thống kê chỉ trên train.

ConvLSTM **giữ cùng giao diện vào/ra** với U-Net để thi đấu công bằng và để `UNetEmulator` của ai-engine dùng chung; khác biệt
nằm ở cách nó **tự tách** đầu vào thành chuỗi thời gian bên trong.

## 2.2 Từ LSTM tới ConvLSTM

LSTM chuẩn (vector):

```
i_t = σ(W_i [x_t, h_{t−1}] + b_i)        cổng vào
f_t = σ(W_f [x_t, h_{t−1}] + b_f)        cổng quên
o_t = σ(W_o [x_t, h_{t−1}] + b_o)        cổng ra
g_t = tanh(W_g [x_t, h_{t−1}] + b_g)     nội dung mới
c_t = f_t ⊙ c_{t−1} + i_t ⊙ g_t
h_t = o_t ⊙ tanh(c_t)
```

ConvLSTM: `x_t, h_t, c_t` là **tensor 3D (kênh × H × W)**, phép nhân ma trận `W ·` thay bằng **tích chập `W *`**. Mỗi ô có
cell state riêng, cổng tại ô phụ thuộc vùng lân cận (kernel 3×3).

Bản gốc của Shi et al. (2015) có thêm **peephole** (`W_ci ⊙ c_{t−1}` trong cổng i, f; `W_co ⊙ c_t` trong cổng o). **Bản của
dự án bỏ peephole** cho gọn — nên ghi rõ khi viết báo cáo.

## 2.3 Kiến trúc chi tiết

Code: [ai-engine/models_impl/networks/convlstm.py](../../Back_End/ai-engine/models_impl/networks/convlstm.py)

### ConvLSTMCell

```python
class ConvLSTMCell(nn.Module):
    def __init__(self, in_channels, hidden_channels, kernel_size=3):
        self.gates = nn.Conv2d(in_channels + hidden_channels, 4 * hidden_channels, kernel_size, padding=kernel_size // 2)

    def forward(self, x, h, c):
        i, f, o, g = torch.chunk(self.gates(torch.cat([x, h], dim=1)), 4, dim=1)
        c = torch.sigmoid(f) * c + torch.sigmoid(i) * torch.tanh(g)
        h = torch.sigmoid(o) * torch.tanh(c)
        return h, c
```

Một conv duy nhất tính cả 4 cổng (ra `4 × hidden` kênh rồi `chunk`) → hiệu quả hơn 4 conv riêng.

### ConvLSTMNet

```mermaid
flowchart TB
    x["x (B, 40, 141, 161)<br/>= curr (17) | prev (17) | extra: tĩnh + thời gian (6)"]
    f0["Khung 1 = cat(prev, extra)<br/>23 kênh · thời điểm t − 6 h"]
    f1["Khung 2 = cat(curr, extra)<br/>23 kênh · thời điểm t"]
    x --> f0 & f1

    subgraph t0["Bước thời gian 1"]
        enc0["encode: Conv3×3 stride 2, 23→64<br/>GroupNorm + SiLU → 64 × 71×81"]
        c00["ConvLSTMCell tầng 1"]
        c01["ConvLSTMCell tầng 2"]
        enc0 --> c00 --> c01
    end

    subgraph t1["Bước thời gian 2"]
        enc1["encode (cùng trọng số)<br/>→ 64 × 71×81"]
        c10["ConvLSTMCell tầng 1"]
        c11["ConvLSTMCell tầng 2"]
        enc1 --> c10 --> c11
    end

    zero(["h, c = 0"]) --> c00 & c01
    f0 --> enc0
    f1 --> enc1
    c00 -.->|"h₁, c₁"| c10
    c01 -.->|"h₂, c₂"| c11

    up["bilinear ↑ về 141×161<br/>64 kênh"]
    dec["decode: Conv3×3 (64 + 23 → 64)<br/>GroupNorm + SiLU"]
    head["head: Conv1×1 64→17 (khởi tạo 0)<br/>→ phần dư 6 h"]
    c11 --> up --> dec --> head
    f1 -->|"nối lại khung cuối ở độ phân giải gốc"| dec
```

Đường nét đứt là **trí nhớ** `(h, c)` truyền từ khung trước sang khung sau; ở mỗi khung, đầu ra tầng dưới (sau dropout) là
đầu vào tầng trên.

Các lựa chọn thiết kế và lý do:

| Lựa chọn | Lý do |
|---|---|
| Tách 40 kênh thành **2 khung** | biến đầu vào phẳng thành chuỗi thời gian để LSTM có ý nghĩa; `extra` (tĩnh + thời gian) gắn vào cả hai khung |
| **Downsample ×2** (`stride=2`) trước ConvLSTM | trạng thái `h, c` mỗi tầng là 64 kênh trên cả lưới; giảm 4 lần bộ nhớ / tính toán |
| **Xếp chồng 2 tầng** ConvLSTM | tầng trên học đặc trưng trừu tượng hơn, tăng receptive field |
| **Nối lại khung cuối** ở độ phân giải gốc trước `decode` | bù chi tiết mất khi downsample (giống skip connection của U-Net) |
| Nội suy **bilinear** để phóng to | đơn giản, không vân bàn cờ |
| **Head khởi tạo 0** | ban đầu `F_θ = 0` → mô hình = persistence, train ổn định |
| GroupNorm | batch nhỏ, BatchNorm không ổn định |

Giới hạn cấu trúc (giải thích kết quả ở mục 2.6):
- Chuỗi chỉ dài **2 bước** → cổng quên / trí nhớ dài gần như không phát huy.
- Toàn bộ phần hồi quy chạy ở **một độ phân giải** (71 × 81); receptive field tăng chậm, chỉ nhờ kernel 3×3 × số tầng × 2 bước.
- Hai khung phải chạy **tuần tự** → chậm hơn các mạng chỉ có tích chập / attention.

## 2.4 Cấu hình và dò siêu tham số

[ai-training/configs/convlstm.yaml](../../Back_End/ai-training/configs/convlstm.yaml) (kế thừa `era5_vn.yaml`):

```yaml
model:
  type: convlstm
  hidden_channels: 64
  layers: 2          # + mặc định kernel_size 3, downsample 2
benchmark:
  max_seeds: 2       # train "nhẹ": chạy tuần tự, chậm nhất
```

Dò Optuna TPE (`training/sweep.py`) — **6 lượt** (các mô hình khác 12), 8 epoch, train rút gọn 2018–2021:

| Tham số | Giá trị thử |
|---|---|
| `hidden_channels` | 32, 64, 96 |
| `layers` | 1 – 3 |
| `lr` | 2e-4 – 3e-3 (thang log) |
| `weight_decay` | 1e-5, 1e-4, 1e-3 |

## 2.5 Huấn luyện

Dữ liệu: ERA5 (Copernicus CDS hoặc ARCO-ERA5) → `preprocess_era5` → kho 6 giờ memmap. Chia **theo thời gian**: train
2010–2021 (kho bắt đầu 2018 → **train thực tế 2018–2021**), val 2022, test 2023–2024.

| Mục | Giá trị (`era5_vn.yaml`) |
|---|---|
| Loss | MSE trên phần dư đã chuẩn hóa, có trọng số theo biến |
| Optimizer | AdamW, lr 1e-3, weight decay 1e-4 |
| Lịch lr | cosine + warmup 1 epoch |
| Khác | AMP, grad clip 1.0, early stopping patience 6, tối đa 40 epoch, batch 16 |

**Hai giai đoạn** (giống mọi mô hình):
1. Học **1 bước** 6 h.
2. **Tinh chỉnh cuộn 3 bước** (khởi tạo từ `best.pt`, batch 8, lr 3e-4, 10 epoch): loss cộng qua 3 bước → giảm trôi khi cuộn dài.
   Lưu ý: "cuộn 3 bước" là cuộn **ở mức emulator** (đầu ra bước trước làm `x_t` bước sau); bên trong mỗi bước ConvLSTM vẫn
   chỉ xem 2 khung và trạng thái `h, c` **khởi tạo lại** — trí nhớ không được giữ qua các bước cuộn.

**Chọn checkpoint**: `select_by: rollout` — cuộn 12 bước (72 h) trên 64 mốc val, chỉ tính hạn 24–72 h.

**Cuộn tự hồi quy** (`EmulatorStepper.rollout` trong `emulator_core.py`): mỗi bước
`x_next = x_t + F_θ(...) · diff_std`, rồi kẹp trong giới hạn vật lý và ép điểm sương ≤ nhiệt độ.

Lệnh (Colab / Kaggle, notebook `ai-training/notebooks/train_colab.ipynb`):

```bash
python -m training.sweep --config configs/convlstm.yaml --trials 6 --epochs 8 --train-range 2018-01-01 2021-12-31T18:00:00 --out $WT/sweep/convlstm
python -m training.benchmark run --configs configs/convlstm.yaml ... --seeds 1 2 3 --sweep-root $WT/sweep --root $WT/benchmark   # max_seeds 2 → chỉ chạy 2 seed
```

## 2.6 Đánh giá và kết quả

**Luật thi đấu**: cùng dữ liệu, cách chia, loss, hai giai đoạn, cùng kiểu dò thông số (ConvLSTM ít lượt hơn); chọn trên val,
test chỉ dùng một lần; báo mean ± std qua các seed. Mốc: Persistence, Climatology.

**Chỉ số** (`training.rollout`, lãnh thổ VN): RMSE 6 chỉ số theo hạn 6–168 h; ACC; CSI / POD / FAR của mưa (0,1 / 0,5 /
2 mm/h); thời gian một bước; số tham số. **Tiêu chí chọn**: RMSE mô hình / RMSE persistence (6 chỉ số, 24–72 h, VN, val).

**Kết quả** (theo [Back_End/AGENTS.md](../../Back_End/AGENTS.md) mục 4; báo cáo đầy đủ ở
`ai-engine/artifacts/benchmark_all/report/results.md` trên máy chủ dự án, không có trong repo):

| Mô hình | RMSE / persistence | Seed |
|---|---|---|
| U-Net | **0,542 ± 0,005** | 3 |
| Swin U-Net | 0,569 ± 0,008 | 3 |
| U-Net + attention | 0,570 ± 0,007 | 3 |
| **ConvLSTM** | **0,617 ± 0,002** | 2 |

Nhận xét:
- ConvLSTM kém U-Net ~0,075 — khoảng cách lớn hơn nhiều so với std → kém hơn thật.
- std rất nhỏ (0,002) nhưng chỉ có **2 seed**, nên ước lượng độ dao động kém tin cậy hơn các mô hình 3 seed; cũng chỉ 6 lượt
  dò thông số. Cần nêu rõ hai điểm này khi so sánh.
- Giải thích có thể (dựa trên cấu trúc, **chưa kiểm chứng bằng ablation**): chuỗi chỉ 2 khung, hồi quy ở một độ phân giải đã
  downsample, không có cấu trúc đa mức như U-Net.
- Hướng cải thiện có thể thử: chuỗi dài hơn (t−12h, t−18h…), giữ `h, c` qua các bước cuộn, ConvLSTM nhiều mức kiểu U.
- Trạng thái: ConvLSTM 1.0.0 → **RETIRED** (8/12), thay bằng U-Net DEPLOYED. Artifact vẫn nạp và mô phỏng được.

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

`UNetEmulator` (`ai-engine/models_impl/unet_emulator.py`) dựng mạng theo `architecture.entrypoint` nên chạy được ConvLSTM
không cần sửa server. Một lần mô phỏng:

1. **Đồng hóa OI**: `x_a = x_b + K(y − H x_b)`, `K = B Hᵀ (H B Hᵀ + R)⁻¹`, `B_ij = exp(−d²/2L²)` — dựng lưới ban đầu từ 34 tâm tỉnh.
2. **Áp điều chỉnh** trong vùng R (lõi = √(diện tích / π), tắt dần Gauss).
3. **Cuộn song song** bản đối chứng và bản kịch bản, ⌈H/6⌉ bước.
4. **Kết quả** = dự báo gốc + (kịch bản − đối chứng) (nhiệt, ẩm, áp, mây: cộng; mưa, gió: nhân).
5. `SHOCK` (thay đổi một lần) hoặc `SUSTAINED` (giữ chỉ số đã chỉnh sau mỗi bước).

## 2.8 Tự kiểm tra

**Phase 1**
1. Mô hình dùng cho tính năng nào? Có dùng để dự báo hằng ngày không?
2. Giải thích "LSTM" và "Conv" bằng ví dụ đời thường. Ba "cổng" của LSTM làm gì?
3. Vì sao ConvLSTM được đưa vào thi đấu? Vì sao nó đứng cuối?
4. Vì sao hệ thống chuyển từ ConvLSTM sang U-Net?

**Phase 2**
5. Viết phương trình các cổng của `ConvLSTMCell`. Bản của dự án khác bản gốc Shi (2015) ở đâu?
6. `ConvLSTMNet` tách 40 kênh đầu vào thành gì? Mỗi khung bao nhiêu kênh?
7. Vì sao downsample ×2 trước ConvLSTM, và bù lại chi tiết bằng cách nào?
8. Vì sao head khởi tạo 0?
9. Khi tinh chỉnh cuộn 3 bước, trạng thái `h, c` có được giữ qua các bước không? Điều đó ảnh hưởng gì?
10. Vì sao ConvLSTM chỉ chạy 2 seed và 6 lượt dò? Điều đó ảnh hưởng thế nào tới độ tin cậy của kết luận?
11. Đề xuất một thay đổi kiến trúc có thể giúp ConvLSTM tốt hơn và giải thích vì sao.

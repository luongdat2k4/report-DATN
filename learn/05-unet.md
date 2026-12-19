# 5. Mô hình U-Net (mô hình đang chạy thật)

File này chia hai phần:

- **Phase 1 – Hiểu bằng ngôn ngữ đời thường**: không cần biết lập trình hay toán. Mô hình dùng để làm gì, chạy thế nào,
  vì sao lại dùng nó.
- **Phase 2 – Đi sâu kỹ thuật**: kiến trúc mạng, code, công thức, cách huấn luyện, đánh giá, kết quả.

U-Net là **mô hình thắng cuộc** và là bản đang **DEPLOYED** trong hệ thống. Nó cũng là **nền** của Attention U-Net, nên nên
đọc file này trước. Các mô hình khác: [03-attention-unet.md](03-attention-unet.md), [04-convlstm.md](04-convlstm.md),
[06-swin-unet.md](06-swin-unet.md).

---

# PHASE 1 — Hiểu bằng ngôn ngữ đời thường

## 1.1 Mô hình này dùng để làm gì trong dự án?

Dự án có tính năng **Mô phỏng what-if** (nếu… thì…). Người dùng hỏi:

> *"Nếu đợt không khí lạnh hôm 24/11 mạnh hơn một nửa thì miền Bắc lạnh thêm bao nhiêu?"*
> *"Nếu không có khối không khí lạnh đó thì sao?"*
> *"Nếu Hà Nội nóng hơn 2 °C thì vài ngày tới quanh đó thay đổi thế nào?"*

Ngoài đời không thể làm lại một ngày thời tiết để thử, nên cần một **"bản sao số" của bầu khí quyển** chạy trên máy. U-Net
là **"động cơ" của bản sao số** đang chạy thật trong hệ thống.

**Dự báo hằng ngày** trên web / app **không** dùng mô hình này (lấy từ Open-Meteo). Mô hình chỉ dùng để **giả lập kịch bản**.

## 1.2 Mô hình học cái gì?

Mô hình được cho xem **rất nhiều "tấm bản đồ thời tiết số"** trong quá khứ (dữ liệu ERA5 của châu Âu, cứ 6 tiếng một tấm).
Mỗi tấm phủ Việt Nam và vùng xung quanh, chia thành lưới ô (~28 km mỗi ô); mỗi ô ghi nhiệt độ, độ ẩm, gió, khí áp, mưa, mây.

Kỹ năng duy nhất nó học:

> **Nhìn bản đồ bây giờ (và 6 tiếng trước) → đoán bản đồ 6 tiếng sau thay đổi thế nào.**

Muốn biết 3 ngày sau thì đoán 6 tiếng, lấy kết quả đoán tiếp… lặp 12 lần — giống **xem phim từng khung hình**.

Mô hình chỉ đoán **phần thay đổi** ("chỗ này ấm thêm 1 độ") chứ không vẽ lại cả bản đồ — giống đoán "giá vàng mai tăng
bao nhiêu" dễ hơn đoán thẳng giá.

## 1.3 U-Net là gì? Giải thích bằng ví dụ

Hình dung một **chuyên gia đọc bản đồ thời tiết** làm việc theo 3 bước:

1. **Nhìn kỹ từng vùng nhỏ**: ở tỉnh này đang mưa, gió thổi hướng nào.
2. **Lùi ra xa dần**, mỗi lần lùi thì thấy vùng rộng hơn nhưng kém chi tiết hơn: cả miền Bắc đang có khối khí lạnh, cả Biển
   Đông đang có gió mùa.
3. **Tiến lại gần dần** để vẽ dự đoán cho từng tỉnh — **vừa dùng bức tranh lớn vừa lấy lại những chi tiết đã ghi chép ở
   bước 1** (đây là các "đường tắt").

Vẽ đường đi đó ra: đi xuống (thu nhỏ) rồi đi lên (phóng to), hai bên nối với nhau bằng đường tắt → trông như chữ **U**.

Một ví dụ khác: giống **Google Maps**. Phóng to thấy từng con phố, thu nhỏ thấy cả thành phố. U-Net nhìn bản đồ thời tiết ở
**nhiều mức thu phóng cùng lúc** rồi gộp lại.

Mắt "kính lúp" của U-Net là **tích chập (convolution)**: một ô vuông nhỏ trượt khắp bản đồ, mỗi lần nhìn một ô và các ô
xung quanh. Rất hợp với thời tiết, vì thời tiết chủ yếu **lan sang ô bên cạnh** (gió đẩy khối khí đi dần).

## 1.4 Khi người dùng bấm "Chạy mô phỏng" thì chuyện gì xảy ra?

1. Hệ thống dựng **bản đồ thời tiết ban đầu** (từ số liệu 34 tỉnh, hoặc với đợt rét có thật thì từ bản đồ ERA5 đầy đủ).
2. Tạo **hai bản sao**: **bản gốc** để nguyên, **bản kịch bản** sửa theo yêu cầu (vd. khối khí lạnh mạnh hơn 50%).
3. U-Net chạy **cả hai bản** tiến lên từng bước 6 tiếng.
4. **Chênh lệch giữa hai bản** = ảnh hưởng của kịch bản; cộng vào diễn biến thật → kết quả hiển thị.

Vì sao làm hai bản? Mô hình nào cũng sai một chút, nhưng **cùng một mô hình sai thì sai giống nhau ở cả hai bản**; trừ nhau
là sai số biến mất. Giống **cân bì**: trừ khối lượng hộp để còn đúng khối lượng hàng.

## 1.5 Vì sao chọn U-Net?

Nhóm **không chọn trước**. 4 mô hình **thi đấu cùng luật** (cùng dữ liệu, cùng cách chấm, chọn trên dữ liệu năm 2022, mỗi mô
hình luyện nhiều lần độc lập):

| Mô hình | Ý tưởng | Điểm (càng thấp càng tốt) |
|---|---|---|
| **U-Net** | nhìn bản đồ nhiều mức thu phóng | **0,542** 🥇 |
| Swin U-Net | toàn bộ là attention (kiểu ChatGPT) | 0,569 |
| Attention U-Net | U-Net + attention | 0,570 |
| ConvLSTM | có "trí nhớ" theo thời gian | 0,617 |

*Điểm = sai số mô hình chia cho sai số của cách đoán ngây thơ "3 ngày sau giống hệt bây giờ". 0,542 nghĩa là sai số chỉ còn
khoảng 54%.*

Kết luận dễ hiểu:
- U-Net **đơn giản nhất mà lại chính xác nhất**. Các mô hình "xịn" hơn (có attention) không giúp ích ở bài toán này.
- Chạy nhanh: một bước mô phỏng chỉ vài chục mili giây trên CPU → server không cần GPU.
- Đơn giản thì dễ giải thích, dễ kiểm tra — quan trọng với một đồ án.

## 1.6 Mô hình làm được gì khi chạy thật? (kết quả có số đo)

Thí nghiệm **"đợt không khí lạnh có thật"** tháng 11/2026 (3 đợt), đo nhiệt độ trung bình 15 tỉnh miền Bắc sau 48 giờ:

- **Nếu không có khối khí lạnh**: ấm hơn **+4,0 / +4,9 / +4,8 °C** (3 đợt).
- **Nếu khối khí mạnh hơn 50%**: lạnh hơn **−1,25 / −2,0 / −1,95 °C**.
- **Kiểm tra đối chứng**: đổi một vùng xa tận phía nam (8°N) thì miền Bắc thay đổi dưới 0,2 °C → mô hình không "phản ứng bừa".
- Số tỉnh **rét hại** (nhiệt độ trung bình ngày < 13 °C) khi khối khí mạnh hơn 50%: ví dụ ngày 25/11 từ 2 tỉnh lên 5 tỉnh.

Kiểm tra "hợp lý vật lý" (Hà Nội +2 °C):
- **Không sửa gì** → kết quả **trùng hoàn toàn** dự báo gốc.
- Sửa **+2 °C** thì phản ứng ≈ **gấp đôi** sửa +1 °C.
- Ảnh hưởng **lan sang tỉnh lân cận** và **yếu dần theo thời gian** (+1,04 °C sau 6 h → +0,14 °C sau 72 h).

Giới hạn phải nói rõ (trung thực khi bảo vệ):
- Đây là **giả định của mô hình, không phải dự báo**. Chỉ thử 3 đợt, một mùa.
- Khi U-Net **tự chạy** tái hiện đợt rét thì **không ra được tỉnh nào rét hại** (thực tế 0–2 tỉnh) — mô hình "ấm" hơn thực tế.
  Kịch bản lấy số thật làm nền rồi cộng phần thay đổi nên không mang theo sai lệch này.
- Đã thử dùng U-Net để **chỉnh dự báo theo số đo hiện tại**: không thắng được một công thức đơn giản không dùng AI → nên
  **không** giới thiệu mô hình là "giúp dự báo chính xác hơn".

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
| `F_θ` | `UNet` |

- Lưới ERA5 0,25°, vùng 0–35°N, 90–130°E → **141 × 161**; chấm điểm chỉ trong lãnh thổ VN (462 ô).
- Đầu vào `[x_t | x_{t−6h} | s | τ]` = **40 kênh**; đầu ra phần dư 6 h đã chuẩn hóa, 17 kênh.
- Chuẩn hóa z-score theo biến (mưa `log1p`), thống kê chỉ trên train (`Normalizer`, `emulator_core.py`).

## 2.2 Kiến trúc chi tiết

Code: [ai-engine/models_impl/networks/unet.py](../../Back_End/ai-engine/models_impl/networks/unet.py) (Ronneberger et al., 2015,
có chỉnh cho bài toán hồi quy lưới).

```mermaid
flowchart TB
    in["Đầu vào (B, 40, 141, 161)<br/>đệm replicate lên 144×168 (bội số 2^depth = 8)"]

    subgraph enc["Nhánh mã hóa (đi xuống)"]
        e0["stem: ConvBlock 40→32<br/>32 × 144×168"]
        e1["down Conv3×3 s2 + ConvBlock 32→64<br/>64 × 72×84"]
        e2["down Conv3×3 s2 + ConvBlock 64→128<br/>128 × 36×42"]
        e3["down Conv3×3 s2 + ConvBlock 128→256<br/>256 × 18×21 (tầng đáy)"]
    end

    bott["bottleneck = Identity<br/>(Attention U-Net thay chỗ này)"]

    subgraph dec["Nhánh giải mã (đi lên)"]
        d2["bilinear ↑ 36×42 + Conv1×1 256→128<br/>concat skip₂ → ConvBlock 256→128"]
        d1["bilinear ↑ 72×84 + Conv1×1 128→64<br/>concat skip₁ → ConvBlock 128→64"]
        d0["bilinear ↑ 144×168 + Conv1×1 64→32<br/>concat skip₀ → ConvBlock 64→32"]
    end

    head["head: Conv1×1 32→17 (khởi tạo 0)<br/>cắt về 141×161 → phần dư 6 h"]

    in --> e0 --> e1 --> e2 --> e3 --> bott --> d2 --> d1 --> d0 --> head
    e2 -.->|"skip₂"| d2
    e1 -.->|"skip₁"| d1
    e0 -.->|"skip₀"| d0
```

### ConvBlock

```python
class ConvBlock(nn.Module):
    """(Conv3x3 -> GroupNorm -> SiLU) x 2 + nhánh tắt."""
    body = Conv3x3(bias=False) → GroupNorm → SiLU → [Dropout2d] → Conv3x3(bias=False) → GroupNorm → SiLU
    skip = Conv1x1 nếu đổi số kênh, không thì Identity
    forward(x) = body(x) + skip(x)
```

### Các lựa chọn thiết kế và lý do

| Lựa chọn | So với U-Net gốc | Lý do |
|---|---|---|
| **Residual trong ConvBlock** | gốc không có | gradient truyền tốt hơn, train sâu ổn định |
| **GroupNorm** (8/4/2/1 nhóm) | gốc không chuẩn hóa / sau này hay dùng BatchNorm | batch nhỏ (16, giai đoạn 2 chỉ 8), BatchNorm không ổn định |
| **SiLU** | gốc ReLU | mượt, không "chết" nơ-ron, phổ biến trong mô hình thời tiết |
| **Downsample bằng Conv3×3 stride 2** | gốc MaxPool | học được cách thu nhỏ, không bỏ thông tin cứng nhắc |
| **Upsample bilinear + Conv1×1** | gốc ConvTranspose (up-conv 2×2) | tránh vân bàn cờ (checkerboard artifact) trên trường liên tục |
| **Padding 1** (giữ kích thước) | gốc không padding (cắt mép) | đầu ra cùng kích thước lưới |
| **Đệm replicate lên bội số 8 rồi cắt** | – | chạy được với **H, W bất kỳ** (vd. thí nghiệm vùng hẹp 81 × 81) |
| **Head khởi tạo 0** | – | ban đầu `F_θ = 0` → mô hình = persistence; học dần phần thay đổi |
| **Dự đoán phần dư** | gốc dự đoán nhãn | thay đổi 6 h nhỏ, dễ học hơn giá trị tuyệt đối |
| `bottleneck` là module riêng (`Identity`) | – | lớp con `UNetAttention` chỉ thay đúng chỗ này → so sánh công bằng |
| Viết để `torch.jit.trace` được | – | export TorchScript khi cần (`--format torchscript`; mặc định lưu `state_dict`) |

### Receptive field

Mỗi ConvBlock có 2 conv 3×3; mỗi lần downsample nhân đôi "bước nhìn". Tính theo lý thuyết với `depth = 3`: hết nhánh mã hóa
(tầng đáy) receptive field ≈ **75 ô** (~2.100 km); cộng các conv của nhánh giải mã ≈ **100 ô** (~2.900 km). Receptive field
*hiệu dụng* thường nhỏ hơn con số lý thuyết, nhưng vẫn cỡ nghìn km — tương đương quãng đường khối khí di chuyển trong 1–3 ngày.
Đây là một cách giải thích vì sao U-Net thuần đủ tốt mà không cần attention (giả thuyết, chưa có ablation riêng).

## 2.3 Cấu hình và dò siêu tham số

[ai-training/configs/unet.yaml](../../Back_End/ai-training/configs/unet.yaml) (kế thừa `era5_vn.yaml`):

```yaml
model:
  type: unet
  base_channels: 32     # độ rộng 32 / 64 / 128 / 256
  depth: 3              # 3 lần thu nhỏ
```

Không gian dò Optuna TPE (`training/sweep.py`): `base_channels ∈ {24, 32, 48}`, `depth ∈ [2, 4]`,
`lr ∈ [2e-4, 3e-3]` (log), `weight_decay ∈ {1e-5, 1e-4, 1e-3}`.

> Lưu ý trung thực (theo [Back_End/AGENTS.md](../../Back_End/AGENTS.md)): bản U-Net trong benchmark **không qua bước dò thông
> số** (dùng cấu hình mặc định ở trên) — phải ghi rõ trong báo cáo. Điều này lại làm kết quả "U-Net thắng" chắc hơn: U-Net
> thắng cả các mô hình đã được dò.

## 2.4 Huấn luyện

Dữ liệu: ERA5 (Copernicus CDS hoặc ARCO-ERA5) → `preprocess_era5` → kho 6 giờ memmap. Chia **theo thời gian**: train
2010–2021 (kho bắt đầu 2018 → **train thực tế 2018–2021**), val 2022, test 2023–2024.

| Mục | Giá trị (`era5_vn.yaml`) |
|---|---|
| Loss | MSE trên phần dư đã chuẩn hóa, có trọng số theo biến |
| Optimizer | AdamW, lr 1e-3, weight decay 1e-4 |
| Lịch lr | cosine + warmup 1 epoch |
| Khác | AMP, grad clip 1.0, early stopping patience 6, tối đa 40 epoch, batch 16 (GPU T4 16 GB) |

**Hai giai đoạn**:
1. Học **1 bước** 6 h.
2. **Tinh chỉnh cuộn 3 bước** (`--init-from best.pt`, batch 8, lr 3e-4, 10 epoch, patience 4): loss cộng qua 3 bước → mô hình
   học sửa sai số tích lũy của chính nó, giảm **trôi** khi cuộn dài.

**Chọn checkpoint**: `select_by: rollout` — cuộn 12 bước (72 h) trên 64 mốc val, chỉ tính hạn 24–72 h.

**Cuộn tự hồi quy** (`EmulatorStepper.rollout`): mỗi bước `x_next = x_t + F_θ(...) · diff_std`, rồi kẹp trong giới hạn vật lý
và ép điểm sương ≤ nhiệt độ.

```bash
python -m training.train --config configs/unet.yaml                          # train một mô hình
python -m training.benchmark run --configs configs/unet.yaml ... --seeds 1 2 3 --root $WT/benchmark
```

Máy dự án (RTX 3050 4 GB) chỉ đủ thử nhỏ; train thật trên Colab / Kaggle.

## 2.5 Đánh giá và kết quả benchmark

**Luật thi đấu**: cùng dữ liệu, cách chia, loss, hai giai đoạn; chọn trên val, test dùng một lần; 3 seed, mean ± std; mốc
Persistence, Climatology. **Chỉ số**: RMSE 6 chỉ số theo hạn 6–168 h, ACC, CSI / POD / FAR của mưa, thời gian một bước, số
tham số. **Tiêu chí**: RMSE mô hình / RMSE persistence (6 chỉ số, 24–72 h, VN, val); trong khoảng mean + std của mô hình đầu
thì coi như ngang → chọn mô hình ít tham số hơn.

(Theo [Back_End/AGENTS.md](../../Back_End/AGENTS.md) mục 4, cập nhật 8/12 và 15/12; báo cáo đầy đủ ở
`ai-engine/artifacts/benchmark_all/report/results.md` trên máy chủ dự án, không có trong repo.)

| Mô hình | RMSE / persistence | Seed |
|---|---|---|
| **U-Net** | **0,542 ± 0,005** | 3 |
| Swin U-Net | 0,569 ± 0,008 | 3 |
| U-Net + attention | 0,570 ± 0,007 | 3 |
| ConvLSTM | 0,617 ± 0,002 | 2 |

- Khoảng của U-Net (0,537–0,547) không chạm mô hình nào khác → **thắng rõ**.
- Bản **DEPLOYED là seed 42** (tỉ số 0,545). Hiệu chỉnh tham số đồng hóa và mô phỏng đợt có thật đều đo trên bản này nên
  **không đổi** sang seed khác dù có seed điểm nhỉnh hơn.

**Thí nghiệm vùng hẹp** (`configs/unet_narrow.yaml`): U-Net cùng thông số nhưng vùng 5–25°N, 100–120°E (81 × 81 ô, cắt từ
cùng kho), chấm trên cùng các ô trong lãnh thổ VN. Mục đích: chứng minh cần **vùng đệm rộng** — kỳ vọng sai số vùng hẹp
tăng nhanh theo hạn và dồn về mép Bắc / Tây (không khí lạnh, gió mùa đến từ ngoài vùng). Kết quả ở `report/` của benchmark.

## 2.6 Từ mô hình tới tính năng Mô phỏng

```mermaid
flowchart LR
    ex["training.export --run #lt;winnerRun#gt;<br/>model.json, model.pt, stats.json,<br/>static.npz, climatology.npz"]
    ro["training.rollout --update-artifact<br/>ghi chỉ số 24/48/72 h vào manifest"]
    ca["training.calibrate_analysis<br/>hiệu chỉnh tham số đồng hóa<br/>(không train lại)"]
    rg["training.register_model<br/>bản DRAFT"]
    ad["ADMIN: TESTING → DEPLOYED"]
    eng["ai-engine nạp<br/>/v1/simulate"]
    ex --> ro --> ca --> rg --> ad --> eng
```

Artifact đang chạy: `ai-engine/artifacts/weathertwin-unet-1.0.0` (không commit). Lớp phục vụ:
`ai-engine/models_impl/unet_emulator.py` (`UNetEmulator`, dựng mạng theo `architecture.entrypoint`). Một lần mô phỏng:

1. **Đồng hóa OI**: `x_a = x_b + K(y − H x_b)`, `K = B Hᵀ (H B Hᵀ + R)⁻¹`, `B_ij = exp(−d²/2L²)`. L / nhiễu theo biến ước
   lượng bằng Hollingsworth–Lönnberg + kiểm chứng chéo bỏ-một-tỉnh + Desroziers: t2m, d2m 200 km / 0,1; u10, v10 125 / 0,2;
   msl 400 / 0,003; tp 100 / 0,3; tcc 150 / 0,2.
   Với **đợt có thật**: dùng bản đồ ERA5 đầy đủ (có tầng cao) thay cho dựng từ 34 tỉnh.
2. **Áp điều chỉnh** trong vùng R: lõi √(diện tích tỉnh / π), tắt dần Gauss theo L, trộn 27,8 km.
3. **Cuộn song song** bản đối chứng và bản kịch bản, ⌈H/6⌉ bước.
4. **Kết quả** = nền + (kịch bản − đối chứng) (nhiệt, ẩm, áp, mây: cộng; mưa, gió: nhân), nội suy về từng giờ.
5. `SHOCK` (thay đổi một lần tại t0) hoặc `SUSTAINED` (sau mỗi bước kéo chỉ số đã chỉnh về đối chứng + thay đổi).

## 2.7 Kết quả đo trên U-Net DEPLOYED (số liệu cho báo cáo)

Nguồn: [ai-training/README.md](../../Back_End/ai-training/README.md) mục 4. Mỗi thí nghiệm ghi rõ điều kiện; **không phải
thống kê lớn**.

**(a) Kiểm tra vật lý** — Hà Nội +2 °C, baseline bắt đầu 2026-12-07 18:00 UTC, một lần chạy:

| | +6 h | +12 h | +24 h | +48 h | +72 h |
|---|---|---|---|---|---|
| `SHOCK`, nhiệt độ Hà Nội | +1,04 | +0,10 | +0,45 | +0,31 | +0,14 °C |
| Tỉ lệ (+2) / (+1) | 1,96 | 1,67 | 2,05 | 2,07 | 2,0 |
| `SUSTAINED` | +2,00 ở mọi hạn; 4 tỉnh lân cận (42–82 km) +1,88…+1,99 |

Không điều chỉnh → sai khác tối đa với baseline = **0**.

**(b) Đợt không khí lạnh có thật** (3 đợt tháng 11/2026, `configs/events.yaml`, nhiệt độ TB 15 tỉnh miền Bắc sau 48 h):

| Bắt đầu (giờ VN) | ERA5 thật | Dựng từ 34 tỉnh | Dựng từ bản đồ ERA5 đầy đủ |
|---|---|---|---|
| 01h 8/11 | 14,0 | 20,4 | 18,2 |
| 01h 18/11 | 16,4 | 20,2 | 17,7 |
| 01h 24/11 | 14,4 | 18,7 | 15,0 |

RMSE từng tỉnh ngày 1/2/3: bản đồ đầy đủ 0,9 / 2,4 / 3,4 °C; dựng từ 34 tỉnh 2,1 / 4,4 / 5,1; khí hậu 3,1 / 4,7 / 4,8.
→ Bản đồ ban đầu đầy đủ (có tầng cao) quan trọng hơn nhiều so với chỉ 34 điểm.

Đổi độ mạnh khối khí (ảnh hưởng tới nhiệt độ TB 15 tỉnh sau 48 h): không có khối khí +4,0 / +4,9 / +4,8 °C; mạnh hơn 50%
−1,25 / −2,0 / −1,95 °C; đối chứng đổi vùng 8°N → miền Bắc đổi < 0,2 °C. Giới hạn: chỉ 3 đợt, một mùa; sau ~60 h kết quả
nhiễu; chưa thử mưa lớn; bản tái hiện "như thật" cho 0 tỉnh rét hại (thực tế 0–2).

**(c) Cập nhật dự báo theo số đo** (`training/nudge_eval.py`): U-Net giảm MAE nhiệt độ 10–16% ở hạn 1–6 h nhưng **không thắng**
công thức độ lệch nhạt dần `exp(−t/τ)` không dùng AI ở mọi dòng → không làm tính năng này. ("Thực tế" ở đây là Open-Meteo
Archive, không phải trạm đo.)

## 2.8 Tự kiểm tra

**Phase 1**
1. U-Net dùng cho tính năng nào? Có dùng để dự báo hằng ngày không?
2. Giải thích U-Net bằng ví dụ "chuyên gia đọc bản đồ" hoặc "Google Maps". "Đường tắt" giữ lại cái gì?
3. Vì sao chọn U-Net dù nó đơn giản nhất?
4. Nêu 2 kết quả mô phỏng đợt rét có thật và 2 giới hạn phải nói khi bảo vệ.

**Phase 2**
5. Vẽ lại sơ đồ U-Net với kích thước tensor ở từng tầng.
6. Kể 4 điểm U-Net của dự án khác U-Net gốc (2015) và lý do từng điểm.
7. Vì sao đệm replicate lên bội số 8? Vì sao head khởi tạo 0?
8. Vì sao chọn checkpoint theo sai số cuộn 24–72 h? Giai đoạn 2 giải quyết vấn đề gì?
9. Vì sao bản DEPLOYED là seed 42 mà không phải seed có điểm tốt nhất?
10. Thí nghiệm `unet_narrow` chứng minh điều gì?
11. Vì sao dựng bản đồ ban đầu từ ERA5 đầy đủ cho kết quả tốt hơn hẳn dựng từ 34 tỉnh?

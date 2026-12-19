# 8. Tiền xử lý dữ liệu ERA5

File này chia hai phần:

- **Phase 1 – Hiểu bằng ngôn ngữ đời thường**: không cần biết lập trình hay toán. ERA5 là gì, vì sao phải xử lý trước khi
  cho mô hình học, các bước làm gì.
- **Phase 2 – Đi sâu kỹ thuật**: từng bước theo đúng code, đơn vị, công thức chuẩn hóa, cách ghép đầu vào.

Cả 4 mô hình (U-Net, U-Net + attention, Swin U-Net, ConvLSTM) dùng **chung** quy trình này, nên nên đọc file này trước các
file mô hình [05](05-unet.md), [03](03-attention-unet.md), [06](06-swin-unet.md), [04](04-convlstm.md).

---

# PHASE 1 — Hiểu bằng ngôn ngữ đời thường

## 1.1 ERA5 là gì?

ERA5 là **"cuốn nhật ký thời tiết của cả Trái Đất"** do Trung tâm Dự báo Thời tiết Hạn vừa châu Âu (ECMWF) làm, phát hành qua
dịch vụ Copernicus.

- Người ta lấy **số đo thật** (trạm mặt đất, vệ tinh, bóng thám không, tàu biển…) rồi ghép với **mô hình vật lý của khí quyển**
  để **dựng lại** thời tiết quá khứ cho **mọi ô lưới**, kể cả những nơi không có trạm đo. Cách làm này gọi là **tái phân tích**
  (reanalysis).
- Kết quả: **mỗi giờ** có một bức tranh đầy đủ về nhiệt độ, gió, mưa, mây, áp suất… trên một lưới ô vuông khoảng 28 km.

Dự án dùng ERA5 làm **"sách giáo khoa"** để mô hình AI học: xem rất nhiều cặp "thời tiết lúc này → thời tiết 6 giờ sau" trong
quá khứ để rút ra quy luật.

## 1.2 Vì sao phải tiền xử lý?

Giống **nấu ăn**: nguyên liệu mua về phải rửa, cắt, ướp trước khi cho vào nồi. Dữ liệu ERA5 tải về cũng chưa dùng ngay được:

| Vấn đề của dữ liệu thô | Nếu không xử lý thì sao? |
|---|---|
| **Đơn vị lạ**: nhiệt độ tính bằng Kelvin, áp suất bằng Pascal, mây từ 0 đến 1 | Khó đọc, khó kiểm tra đúng sai |
| **Quá dày**: mỗi giờ một bản đồ | Mô hình chỉ cần bước 6 giờ, giữ hết thì tốn bộ nhớ vô ích |
| **Mưa rất "thất thường"**: phần lớn thời gian bằng 0, thỉnh thoảng rất lớn | Mô hình bị vài trận mưa lớn "lấn át", học kém |
| **Các biến chênh lệch thang đo**: áp suất ~1.000 hPa, độ ẩm riêng ~10 g/kg | Mô hình chú ý quá nhiều vào biến có số to |
| **Mô hình cần thêm thông tin**: đâu là biển, đâu là núi, đang mùa nào, giờ nào | Mô hình phải tự đoán những thứ vốn đã biết |

## 1.3 Sáu bước, giải thích bằng ví dụ đời thường

```mermaid
flowchart LR
    A["1. Đi chợ<br/>tải ERA5"] --> B["2. Sơ chế<br/>đổi đơn vị, lấy mốc 6 giờ"]
    B --> C["3. Cất tủ<br/>ghi kho dữ liệu"]
    C --> D["4. Chia phần<br/>học / kiểm tra / thi"]
    D --> E["5. Ướp đều<br/>chuẩn hóa"]
    E --> F["6. Bày đĩa<br/>ghép 40 kênh"]
```

| Bước | Làm gì | Ví dụ đời thường |
|---|---|---|
| **1. Tải ERA5** | Tải dữ liệu vùng Việt Nam và xung quanh, từng tháng một | **Đi chợ**, mua đúng thứ cần |
| **2. Đổi đơn vị, lấy mốc 6 giờ** | Kelvin → °C, Pa → hPa…; chỉ giữ 0h, 6h, 12h, 18h; mưa lấy trung bình 6 giờ | **Sơ chế**: rửa, cắt bỏ phần thừa |
| **3. Ghi kho** | Lưu tất cả thành một khối dữ liệu gọn, đọc nhanh | **Cất vào tủ lạnh**, xếp ngăn nắp |
| **4. Chia tập** | Năm cũ để **học**, 1 năm để **chọn mô hình**, 2 năm mới nhất để **thi** | Chia đề: **bài tập**, **đề thi thử**, **đề thi thật** |
| **5. Chuẩn hóa** | Đưa mọi biến về cùng một thang đo; "nén" lượng mưa | **Ướp gia vị đều** cho mọi miếng |
| **6. Ghép đầu vào** | Gộp thời tiết hiện tại, 6 giờ trước, địa hình, thời điểm thành 40 lớp | **Bày lên đĩa** đúng thứ tự trước khi ăn |

**Điểm quan trọng nhất ở bước 4:** chỉ được tính "gia vị" (trung bình, độ lệch chuẩn) từ **bài tập**, không được nhìn đề thi.
Nếu tính từ cả đề thi, mô hình đã vô tình "biết trước" một chút về đề → điểm thi đẹp hơn thực tế.

## 1.4 Một con số đi qua các bước như thế nào?

Lấy ví dụ **nhiệt độ ở Hà Nội** tại một thời điểm. Các số trung bình và độ lệch chuẩn dưới đây **chỉ để minh họa**, không lấy
từ kho thật.

```
ERA5 gốc:          288,15 K
Bước 2 (đổi °C):   288,15 − 273,15 = 15 °C
Bước 5 (chuẩn hóa): giả sử trung bình 25 °C, độ lệch chuẩn 5 °C
                   (15 − 25) / 5 = −2
→ Mô hình nhìn thấy con số −2, nghĩa là "lạnh hơn bình thường khá nhiều".
```

Với **mưa**, có thêm một bước "nén" bằng hàm `log1p` (log của 1 + x):

```
Không mưa:      0 mm/h   → log1p(0)  = 0
Mưa vừa:        2 mm/h   → log1p(2)  ≈ 1,10
Mưa rất to:    20 mm/h   → log1p(20) ≈ 3,04
```

Mưa to gấp 10 lần mưa vừa, nhưng sau khi nén chỉ còn gấp khoảng 3 lần. Nhờ vậy vài trận mưa cực lớn không "lấn át" cả quá trình
học.

Khi mô hình dự đoán xong, các bước được làm **ngược lại** để ra lại °C, hPa, mm/h cho người dùng xem.

## 1.5 Những điều cần nhớ

- ERA5 là dữ liệu **dựng lại** từ số đo + mô hình vật lý, không phải số đo trạm trực tiếp.
- Dữ liệu được đưa về **bước 6 giờ**, khớp với bước dự đoán của mô hình.
- Chia **theo thời gian**: học trên năm cũ, thi trên năm mới, và mọi "gia vị" chỉ tính trên phần học.
- Mô hình không nhìn °C hay hPa, mà nhìn các con số **đã chuẩn hóa** quanh 0.
- Dữ liệu thực tế bắt đầu từ **2018**, nên mô hình chỉ có khoảng **4 năm** để học.

---

# PHASE 2 — Đi sâu kỹ thuật

## 2.1 Tổng quan quy trình

Bước 1–3 chạy **một lần** và lưu thành "kho" dữ liệu. Bước 4–6 chạy **mỗi lần huấn luyện hoặc mô phỏng**.

```mermaid
flowchart TB
    A["1. Tải ERA5<br/>download_era5.py / download_arco.py"] --> B["2. Đổi đơn vị, lấy mốc 6 giờ<br/>preprocess_era5.py"]
    B --> C["3. Ghi kho data.npy + static.npy<br/>gridded.py · StoreWriter"]
    C --> D["4. Chia train / val / test theo thời gian<br/>+ tính thống kê CHỈ trên train"]
    D --> E["5. log1p cho mưa + chuẩn hóa z-score<br/>emulator_core.py · Normalizer"]
    E --> F["6. Ghép 40 kênh đầu vào<br/>EmulatorStepper.make_input"]
```

## 2.2 Bước 1: Tải ERA5

Code: `ai-training/training/data/download_era5.py`.

- **Nguồn:** Copernicus CDS. Có phương án dự phòng không cần tài khoản là `download_arco.py`, lấy cùng dữ liệu ARCO-ERA5 trên
  Google Cloud.
- **Vùng tải:** `COMPUTE_AREA = (35, 90, 0, 130)`, tức 0–35°N, 90–130°E, lưới gốc 0,25°. Vùng này cho ra **141×161 ô**.
- **Tải theo từng tháng**, mỗi tháng một file, gồm 3 loại:
  - **Bề mặt, theo từng giờ, 7 biến:** nhiệt độ 2 m (`t2m`), điểm sương 2 m (`d2m`), gió 10 m (`u10`, `v10`), áp suất mực
    biển (`msl`), mưa (`tp`), mây (`tcc`).
  - **Tầng cao, chỉ 4 mốc 00/06/12/18 UTC:** độ cao địa thế vị (`z`), nhiệt độ (`t`), gió (`u`, `v`), độ ẩm riêng (`q`) tại
    mực **850 và 500 hPa**.
  - **Dữ liệu tĩnh, tải một lần:** mặt nạ đất/biển (`land_sea_mask`) và địa thế vị bề mặt, dùng để tính độ cao địa hình.

## 2.3 Bước 2: Đổi đơn vị và lấy mốc 6 giờ

Code: `ai-training/training/data/preprocess_era5.py`.

**Đổi đơn vị** (`convert_surface`, `convert_pressure`):

| Biến | ERA5 gốc | Sau khi đổi |
|---|---|---|
| `t2m`, `d2m`, `t` | K | °C (−273,15) |
| `msl` | Pa | hPa (÷100) |
| `tcc` | 0..1 | % (×100) |
| `z` (độ cao địa thế vị) | m²/s² | m (÷ g = 9,80665) |
| `q` | kg/kg | g/kg (×1000) |
| `tp` | m mỗi giờ | mm/h, **lấy trung bình 6 giờ** |
| gió | m/s | giữ nguyên |

**Mưa được xử lý riêng.** Lượng mưa từng giờ được đổi sang mm. Sau đó với mỗi mốc 6 giờ, code lấy **trung bình của 6 giờ tính
đến mốc đó** (`rolling(time=6)`). Ở đầu mỗi tháng, phép trung bình mượn thêm 5 giờ cuối của tháng trước, nên không bị đứt ở
ranh giới tháng.

**Chỉ giữ 4 mốc mỗi ngày:** 00, 06, 12, 18 UTC (`synoptic_mask`).

**Dữ liệu thiếu:** nếu có giá trị NaN, code ghi cảnh báo vào log và **điền bằng trung bình theo thời gian của tháng đó** tại
cùng ô.

**Code gộp được nhiều định dạng NetCDF:** CDS bản mới (`valid_time`, `pressure_level`) và bản cũ (`time`, `level`, `expver`).
Riêng bản cũ có thể trộn ERA5 với ERA5T (bản tạm), code lấy giá trị không rỗng.

## 2.4 Bước 3: Ghi kho dữ liệu

Code: `ai-training/training/datasets/gridded.py`, lớp `StoreWriter`.

| File | Nội dung |
|---|---|
| `data.npy` | Mảng `(T, 17, 141, 161)` float32, đơn vị vật lý. **17 biến** = 7 bề mặt + 5 biến × 2 mực tầng cao |
| `times.npy` | Thời điểm của từng mốc |
| `static.npy` | `lsm` và `orography` (độ cao địa hình, mét) |
| `meta.json` | Tên biến, đơn vị, kinh độ và vĩ độ của lưới |

Kho được đọc bằng **memmap**: chỉ phần dữ liệu đang cần mới được nạp vào RAM, nên kho vài GB vẫn chạy được trên Colab.

## 2.5 Bước 4: Chia tập và tính thống kê

Code: `ai-training/training/datasets/gridded.py`, lớp `GriddedStore`.

- **Chia theo thời gian, không xáo trộn.** Thực tế kho bắt đầu từ năm 2018, nên dữ liệu được dùng là:
  - **train:** 2018–2021
  - **val:** 2022
  - **test:** 2023–2024
- **Kiểm tra mốc hợp lệ** (`sample_indices`): một mốc `t` chỉ được dùng nếu có đủ `t − 6h` và các mốc `t + 6h`… **liền mạch,
  không thiếu**, và tất cả đều nằm trong cùng một tập. Nhờ vậy dữ liệu không bị lẫn giữa train và val/test.
- **Thống kê chỉ tính trên train** (`compute_stats`). Với mỗi biến, code tính:
  - `mean`, `std`: trung bình và độ lệch chuẩn của chính biến đó. Riêng mưa được tính sau khi đã lấy `log1p`.
  - `diff_std`: độ lệch chuẩn của **phần thay đổi sau 6 giờ** (`x(t+6h) − x(t)`). Con số này dùng để chuẩn hóa **mục tiêu**
    mà mô hình phải đoán.
- Ngoài ra code tính **khí hậu trung bình theo tháng và theo khung giờ** (`compute_climatology`). Đây là mốc so sánh
  "Climatology" khi đánh giá mô hình.

## 2.6 Bước 5: Biến đổi và chuẩn hóa

Code: `ai-engine/models_impl/emulator_core.py`, lớp `Normalizer` và `EmulatorStepper`.

```
Mưa:          x' = log1p(max(x, 0))            vì mưa thường bằng 0, nhưng có lúc rất lớn
Mọi biến:     x_chuẩn = (x' − mean) / std      đầu vào
Mục tiêu:     y = (x(t+6h) − x(t)) / diff_std  phần thay đổi đã chuẩn hóa
Tĩnh:         (lsm, orography − mean) / std    mean, std tính trên toàn lưới
```

Khi chạy mô phỏng, các con số đi theo chiều ngược lại:

1. Lấy dự đoán nhân với `diff_std`, cộng vào trạng thái hiện tại.
2. Đổi `log1p` ngược lại cho mưa.
3. **Kẹp vào giới hạn vật lý** (`clamp`): mưa ≥ 0, mây trong khoảng 0–100%, độ ẩm riêng ≥ 0, và **điểm sương không được cao
   hơn nhiệt độ**.

## 2.7 Bước 6: Ghép 40 kênh đầu vào

Code: `EmulatorStepper.make_input`.

```
[ x(t) chuẩn hóa (17) | x(t−6h) chuẩn hóa (17) | tĩnh (2) | thời gian (4) ] = 40 kênh
```

4 kênh thời gian là **sin/cos của ngày trong năm** và **sin/cos của giờ UTC trong ngày** (`time_features`). Dùng sin/cos để
ngày 31/12 nằm sát ngày 1/1, và 23h nằm sát 0h.

## 2.8 Vài điểm cần biết khi viết báo cáo

- **Chưa nội suy hay đổi độ phân giải.** Code dùng nguyên lưới 0,25° của ERA5. Tham số `--grid` có sẵn trong code nhưng mặc
  định không dùng.
- **Cấu hình ghi train từ 2010, nhưng kho thực tế bắt đầu từ 2018.** Trong `ai-training/configs/era5_vn.yaml`, tập train ghi
  `2010-01-01 → 2021-12-31`. Theo `Back_End/AGENTS.md`, dữ liệu thực tế chỉ bắt đầu từ 2018, nên tập train thật là
  **2018–2021, khoảng 4 năm**. Khi viết báo cáo nên ghi theo số thực tế.
- **Chỉ có các bước trên.** Code không lọc ngoại lai, không cân bằng mùa, không tăng cường dữ liệu.

## 2.9 Tự kiểm tra

1. Vì sao lưới có đúng 141×161 ô?
2. 17 biến gồm những biến nào? Tầng cao lấy ở những mực nào?
3. Vì sao mưa phải lấy trung bình 6 giờ và lấy `log1p`, còn các biến khác thì không?
4. Vì sao thống kê chuẩn hóa chỉ được tính trên tập train?
5. `std` và `diff_std` khác nhau thế nào? Mỗi cái dùng để chuẩn hóa thứ gì?
6. Sau khi mô hình dự đoán, cần làm những bước gì để ra lại số liệu °C, hPa, mm/h?
7. 40 kênh đầu vào được ghép từ những phần nào?

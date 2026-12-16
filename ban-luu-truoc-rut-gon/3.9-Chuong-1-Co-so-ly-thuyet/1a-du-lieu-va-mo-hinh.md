## 2. Dữ liệu khí tượng

### 2.1. Dữ liệu tái phân tích ERA5

#### 2.1.1. Giới thiệu

Tái phân tích kết hợp mô hình số và quan trắc để dựng lại trạng thái khí quyển trong quá khứ. ERA5 do ECMWF xây dựng, được phân phối qua Copernicus Climate Data Store và ARCO-ERA5 trên Google Cloud [3], [22], [23].

#### 2.1.2. Đặc điểm

ERA5 có dữ liệu theo giờ, lưới 0,25°, gồm các biến bề mặt và nhiều tầng khí áp [3], [22].

#### 2.1.3. Lý do lựa chọn

Chuỗi dữ liệu dài, tương đối đồng nhất và được cung cấp miễn phí, phù hợp cho huấn luyện và đánh giá mô hình học máy khí tượng [4], [16].

### 2.2. Dữ liệu dự báo và lưu trữ Open-Meteo

#### 2.2.1. Giới thiệu

Forecast API cung cấp dữ liệu dự báo cho bản đồ và trang dự báo; Archive API cung cấp dữ liệu lịch sử để đối chiếu [14]. Archive là dữ liệu mô hình, không phải số đo tại trạm.

#### 2.2.2. Đặc điểm

Dữ liệu gồm các biến theo giờ, ngày và những API chuyên biệt về chất lượng không khí, biển. Hạn mức của gói miễn phí là 10.000 lượt gọi mỗi ngày.

#### 2.2.3. Lý do lựa chọn

API có thể dùng miễn phí không cần khóa trong phạm vi sử dụng phù hợp, hỗ trợ tra cứu theo tọa độ các tỉnh và xã trong phạm vi hệ thống.

### 2.3. Tiền xử lý dữ liệu lưới

Dữ liệu được thống nhất đơn vị, lấy mẫu theo bước thời gian cố định và xử lý giá trị thiếu. Với mưa có phân phối lệch mạnh về không, phép log1p giúp giảm độ lệch. Chuẩn hóa z-score dùng thống kê tính riêng trên tập train để tránh rò rỉ thông tin. Dữ liệu được chia theo thời gian thay vì ngẫu nhiên vì các mẫu gần nhau phụ thuộc lẫn nhau.

## 3. Mô hình AI mô phỏng thời tiết

### 3.1. Bài toán mô phỏng bằng học sâu

Dự báo số trị giải các phương trình vật lý; mô hình học từ dữ liệu xấp xỉ diễn biến trạng thái bằng một emulator [4], [16]. Mạng học phần thay đổi Δ của trạng thái cho một bước, sau đó chạy cuốn chiếu để đạt hạn dài; sai số có thể tích lũy qua từng bước. Kịch bản what-if thay đổi điều kiện đầu hoặc duy trì một đại lượng và so sánh với lần chạy đối chứng cùng mô hình. SHOCK áp điều chỉnh một lần ở đầu; SUSTAINED duy trì điều chỉnh trong quá trình chạy.

### 3.2. Các kiến trúc mạng

#### 3.2.1. CNN và U-Net

CNN sử dụng phép tích chập để học đặc trưng không gian. U-Net gồm encoder, decoder và các kết nối tắt nối đặc trưng cùng tỉ lệ [5]. 

#### 3.2.2. Cơ chế tự chú ý và Transformer

Transformer sử dụng cơ chế tự chú ý, được tính như sau [18]:

$$
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^{T}}{\sqrt{d_k}}\right)V
$$

Trong đó, $Q$, $K$ và $V$ lần lượt là các ma trận truy vấn, khóa và giá trị; $d_k$ là số chiều của vectơ khóa. Multi-head attention học nhiều mối quan hệ, còn mã hóa vị trí cung cấp thông tin thứ tự.

#### 3.2.3. Swin Transformer và Swin U-Net

Swin Transformer chia ảnh thành patch và tính chú ý trong cửa sổ, dịch cửa sổ giữa các lớp để trao đổi thông tin; Swin U-Net đưa cấu trúc này vào encoder–decoder [19], [20]. 

#### 3.2.4. ConvLSTM

ConvLSTM kết hợp các cổng của LSTM với phép tích chập để biểu diễn quan hệ không gian và thời gian [21].


```mermaid
flowchart LR
    Input[Trường đầu vào] --> E[Encoder tích chập] --> B[Đặc trưng đa tỉ lệ] --> D[Decoder] --> Output[Trường đầu ra]
    E -. Kết nối tắt .-> D
```

**Hình 1.1: Cấu trúc tổng quát CNN và U-Net**

```mermaid
flowchart LR
    X[Đầu vào và mã hóa vị trí] --> QKV[Tạo Q, K, V] --> MH[Chú ý đa đầu] --> FF[Mạng truyền thẳng] --> Y[Đặc trưng đầu ra]
```

**Hình 1.2: Cơ chế tự chú ý trong Transformer**

```mermaid
flowchart LR
    A[Chia patch] --> B[Chú ý theo cửa sổ] --> C[Dịch cửa sổ] --> D[Chú ý cửa sổ dịch] --> E[Giải mã và kết nối tắt]
```

**Hình 1.3: Cấu trúc tổng quát Swin U-Net**

```mermaid
flowchart LR
    X[Đầu vào thời điểm t] --> G[Các cổng tích chập LSTM]
    H[Trạng thái trước] --> G
    G --> O[Trạng thái và đầu ra tại t]
```

**Hình 1.4: Cấu trúc tổng quát ConvLSTM**

### 3.3. Đồng hóa dữ liệu bằng nội suy tối ưu

Nội suy tối ưu (OI) kết hợp trường nền với quan trắc tại các điểm để tạo trường phân tích:

$$
x_a = x_b + K(y-Hx_b)
$$

Ma trận trọng số $K$ được xác định bởi:

$$
K = BH^{T}(HBH^{T}+R)^{-1}
$$

Trong đó, $x_a$ là trường phân tích; $x_b$ là trường nền; $y$ là vectơ quan trắc; $H$ là toán tử đưa trường lưới về vị trí quan trắc; $B$ và $R$ lần lượt là ma trận hiệp phương sai sai số nền và sai số quan trắc.

Một dạng mô hình hiệp phương sai sai số nền giữa hai điểm $i$ và $j$ là:

$$
B_{ij}=\sigma^2\exp\left(-\frac{d_{ij}^{2}}{2L^{2}}\right)
$$

Trong đó, $d_{ij}$ là khoảng cách giữa hai điểm, $\sigma^2$ là phương sai sai số nền và $L$ là độ dài tương quan. Tham số $L$ và tỉ lệ $R/B$ có thể được ước lượng theo Hollingsworth–Lönnberg [31], sau đó kiểm tra bằng Desroziers và kiểm chứng chéo bỏ một điểm.


> **Tài liệu cần bổ sung — Nội suy tối ưu:** Kiểm tra thông tin xuất bản và bổ sung trích dẫn của L. S. Gandin (1963) và G. Desroziers cùng cộng sự (2005) vào danh mục tài liệu tham khảo; gắn số trích dẫn tương ứng tại công thức OI và phần kiểm tra Desroziers. Giữ thống nhất số thứ tự tài liệu toàn báo cáo.

### 3.4. Độ đo đánh giá

Với $f_i$ là giá trị dự đoán, $y_i$ là giá trị tham chiếu và $N$ là số mẫu, sai số tuyệt đối trung bình (MAE) được tính bằng:

$$
\operatorname{MAE}=\frac{1}{N}\sum_{i=1}^{N}|f_i-y_i|
$$

Căn bậc hai của sai số bình phương trung bình (RMSE) là:

$$
\operatorname{RMSE}=\sqrt{\frac{1}{N}\sum_{i=1}^{N}(f_i-y_i)^2}
$$

Độ lệch trung bình (bias) cho biết xu hướng dự đoán cao hoặc thấp hơn giá trị tham chiếu:

$$
\operatorname{bias}=\frac{1}{N}\sum_{i=1}^{N}(f_i-y_i)
$$

Gọi $c_i$ là giá trị khí hậu trung bình, dị thường dự đoán và dị thường tham chiếu được xác định tương ứng:

$$
f'_i=f_i-c_i, \qquad y'_i=y_i-c_i
$$

Hệ số tương quan dị thường (ACC) là:

$$
\operatorname{ACC}=\frac{\sum_{i=1}^{N}f'_iy'_i}{\sqrt{\sum_{i=1}^{N}(f'_i)^2\sum_{i=1}^{N}(y'_i)^2}}
$$

Với mưa theo một ngưỡng xác định, chỉ số CSI được tính bằng:

$$
\operatorname{CSI}=\frac{H}{H+F+M}
$$

Trong đó, $H$ là số trường hợp dự đoán trúng, $F$ là số trường hợp báo khống và $M$ là số trường hợp bỏ sót.

Hai mốc tham chiếu là persistence, giữ nguyên trạng thái ban đầu, và climatology, dùng khí hậu trung bình theo tháng. Tỉ số so sánh với persistence được tính như sau:

$$
\text{Tỉ số skill}=\frac{\operatorname{RMSE}_{\text{mô hình}}}{\operatorname{RMSE}_{\text{persistence}}}
$$

Tỉ số nhỏ hơn 1 cho thấy mô hình có RMSE thấp hơn persistence.

### 3.5. Mô hình ngôn ngữ lớn cho trợ lý

Mô hình ngôn ngữ lớn chọn công cụ và tham số, còn số liệu được lấy từ dịch vụ tương ứng. LoRA tinh chỉnh một tập tham số nhỏ; QLoRA kết hợp lượng tử hóa 4-bit để giảm bộ nhớ [28]. Mô hình có thể xuất GGUF và chạy cục bộ bằng Ollama [29], [30]. Câu trả lời chứa số liệu không đến từ công cụ phải được loại để hạn chế tạo số liệu không có nguồn.

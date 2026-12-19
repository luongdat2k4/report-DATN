# Trả lời câu hỏi: "4 mô hình này là gì và tại sao lại sử dụng?"

File này soạn sẵn cách trả lời khi bị hỏi về 4 mô hình AI của đề tài (khi bảo vệ, phỏng vấn hoặc thuyết trình). Có 3 mức: bản
ngắn, bản đầy đủ và các câu hỏi phụ hay gặp. Số liệu lấy từ các file [03](03-attention-unet.md), [04](04-convlstm.md),
[05](05-unet.md), [06](06-swin-unet.md); chi tiết kỹ thuật xem ở đó.

## Bối cảnh cần nhớ trước khi trả lời

- Trang Bản đồ và trang Dự báo lấy số liệu từ **Open-Meteo**, **không dùng AI**.
- AI chỉ dùng cho **Mô phỏng what-if** (digital twin). Mô hình là một *emulator* học từ ERA5: nhận thời tiết hiện tại và 6 giờ
  trước, dự đoán **phần thay đổi sau 6 giờ**, rồi cuộn nhiều bước để ra dự báo dài hơn.
- Vì vậy khi nói "bài toán dự đoán 6 giờ", cần nói rõ đó là **bước tính của emulator dùng cho mô phỏng**, không phải dự báo
  hiển thị cho người dùng.

```mermaid
flowchart LR
    task["Bài toán chung<br/>bản đồ 40 kênh vào → phần thay đổi 6 h ra"]
    task --> unet["U-Net<br/>tích chập nhiều mức"]
    task --> attn["U-Net + attention<br/>Transformer ở đáy"]
    task --> swin["Swin U-Net<br/>Transformer trong phòng, mọi tầng"]
    task --> lstm["ConvLSTM<br/>hồi quy theo thời gian"]
    unet --> win["0.542 · thắng, triển khai"]
    attn --> r2["0.570"]
    swin --> r3["0.569"]
    lstm --> r4["0.617 · loại"]
```

## Bản ngắn (khoảng 30 giây)

> "Phần AI của em là một mô hình *emulator* cho tính năng mô phỏng what-if: nó học từ dữ liệu ERA5 để dự đoán thời tiết thay
> đổi thế nào sau **6 giờ** trên một lưới bản đồ, tức là bài toán **ảnh vào, ảnh ra**. Em chọn **4 mô hình đại diện cho 4 cách
> tiếp cận khác nhau**: U-Net thuần tích chập, U-Net có attention ở đáy, Swin U-Net thuần Transformer, và ConvLSTM là mạng hồi
> quy theo thời gian. Cả 4 được huấn luyện **cùng dữ liệu, cùng quy trình, cùng thước đo**, rồi chọn mô hình tốt nhất. Kết quả
> là **U-Net đơn giản nhất lại tốt nhất**: sai số chỉ bằng khoảng **54 % so với cách đoán 'thời tiết giữ nguyên'**, nên em
> dùng U-Net trong hệ thống."

## Bản đầy đủ (khoảng 1–2 phút)

### 1. Vì sao chọn 4 mô hình này?

> "Mỗi mô hình kiểm tra một giả thuyết khác nhau về cách học thời tiết:
> - **U-Net** đại diện cho cách nhìn **không gian ở nhiều mức**: thu nhỏ để thấy toàn cảnh, phóng to để giữ chi tiết. Đây là
>   mô hình nền.
> - **U-Net + attention** kiểm tra xem việc cho mỗi ô **nhìn toàn bản đồ** ở đáy có giúp ích không.
> - **Swin U-Net** kiểm tra xem dùng **Transformer ở mọi tầng**, hướng mà nhiều mô hình thời tiết AI lớn hiện nay đang đi, có
>   tốt hơn tích chập không.
> - **ConvLSTM** đại diện cho cách tiếp cận **theo chuỗi thời gian**; nó ra đời từ bài toán dự báo mưa ngắn hạn bằng radar."

### 2. Cách so sánh công bằng

> "Cả 4 mô hình dùng **cùng đầu vào**: 40 kênh, gồm thời tiết hiện tại, 6 giờ trước, địa hình và thời điểm. Cả 4 có **cùng
> đầu ra**: phần thay đổi sau 6 giờ. Chúng được huấn luyện theo cùng quy trình và chạy nhiều lần với các seed khác nhau.
> Thước đo là **sai số chia cho sai số của cách đoán 'giữ nguyên'** (persistence), càng nhỏ càng tốt."

### 3. Kết quả và lựa chọn

> "U-Net được **0.542**. Swin U-Net và U-Net + attention gần như ngang nhau, khoảng **0.57**. ConvLSTM kém nhất, **0.617**.
> Khoảng dao động điểm giữa các lần chạy của U-Net không chồng lên các mô hình khác, nên chênh lệch này là thật, không phải do
> may mắn. Vì vậy em **triển khai U-Net** và loại ConvLSTM."

| Mô hình | Điểm (mean ± std) | Số seed | Trạng thái |
|---|---|---|---|
| U-Net | 0.542 ± 0.005 | 3 | Thắng, đang triển khai |
| Swin U-Net | 0.569 ± 0.008 | 3 | |
| U-Net + attention | 0.570 ± 0.007 | 3 | |
| ConvLSTM | 0.617 ± 0.002 | 2 | Đã loại |

### 4. Giải thích vì sao U-Net thắng

> "Ở bước 6 giờ, thời tiết chủ yếu thay đổi do các hiện tượng **lan cục bộ**. U-Net đã nhìn được khoảng 2.900 km quanh mỗi ô,
> đủ cho bài toán này. Transformer thường cần **nhiều dữ liệu hơn**, trong khi em chỉ có khoảng 4 năm dữ liệu huấn luyện.
> ConvLSTM chỉ được xem **2 khung hình** nên thế mạnh ghi nhớ gần như không dùng tới. Đây là **giả thuyết**, em chưa làm thí
> nghiệm riêng (ablation) để kiểm chứng."

## Câu hỏi phụ hay gặp

| Câu hỏi | Gợi ý trả lời |
|---|---|
| "Sao trang Dự báo không dùng AI của em?" | Mô hình của em là emulator phục vụ **mô phỏng what-if** (so sánh bản chạy gốc với bản có kịch bản), không thay thế dịch vụ dự báo vận hành. Dự báo hiển thị lấy từ Open-Meteo. |
| "Sao không dùng GraphCast hay Pangu-Weather?" | Các mô hình đó cần dữ liệu toàn cầu và tài nguyên tính toán rất lớn. Đề tài làm trên một vùng nhỏ, trong phạm vi đồ án, nên chọn các kiến trúc vừa sức và vẫn đại diện được các hướng tiếp cận chính. |
| "Attention U-Net của em có phải bản của Oktay 2018 không?" | **Không.** Bản của em đặt **khối Transformer ở đáy**. Bản của Oktay dùng các "cổng lọc" (attention gate) ở cầu nối tắt. Nên chủ động nói rõ điểm này. |
| "So sánh đã công bằng chưa?" | Cùng dữ liệu, cùng quy trình, cùng thước đo. Hạn chế: **U-Net và Swin chưa được dò siêu tham số**, còn ConvLSTM chỉ chạy 2 seed vì quá chậm. Kết luận đúng trong phạm vi thí nghiệm này. |
| "Vì sao dự đoán phần thay đổi chứ không dự đoán thẳng?" | Phần thay đổi sau 6 giờ nhỏ và dễ học hơn. Lớp cuối được khởi tạo bằng 0, nên lúc mới bắt đầu mô hình tương đương cách đoán "giữ nguyên", rồi học dần lên. Cách này giúp huấn luyện ổn định. |
| "ConvLSTM sinh ra cho thời tiết, sao lại thua?" | Nó mạnh khi có **chuỗi dài**. Ở đây chỉ có 2 khung, và trí nhớ bị xóa ở mỗi bước dự báo cuốn chiếu. Thêm nữa, nó chỉ làm việc ở một mức bản đồ nên nhìn hẹp. |
| "U-Net + attention và Swin U-Net khác nhau thế nào?" | Cả hai đều là chữ U có một đáy. U-Net + attention chỉ có **một** khối Transformer ở đáy, nhìn **toàn bản đồ**. Swin U-Net dùng Transformer ở **mọi tầng**, nhưng mỗi ô chỉ nhìn **trong phòng nhỏ** (cửa sổ 4×4), rồi dịch phòng để thông tin lan dần. |

## Mẹo khi trả lời

- **Nói kết luận trước, giải thích sau:** "U-Net tốt nhất, vì…".
- **Tách rõ đâu là số liệu đo được, đâu là giả thuyết.** Thầy cô đánh giá cao việc này hơn là nói chắc chắn mọi thứ.
- **Chủ động nêu hạn chế** (chưa dò siêu tham số, ConvLSTM ít seed). Như vậy cho thấy bạn hiểu thí nghiệm của mình, và tránh
  bị hỏi dồn.

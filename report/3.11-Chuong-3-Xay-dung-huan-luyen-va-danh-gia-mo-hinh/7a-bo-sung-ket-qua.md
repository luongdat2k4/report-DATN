## 3.8. Hiệu chỉnh đồng hóa và kiểm chứng kịch bản

### 3.8.1. Hiệu chỉnh tham số nội suy tối ưu

Tham số nội suy tối ưu (OI) được ước lượng bằng phương pháp Hollingsworth–Lönnberg trên tập huấn luyện, kiểm chứng chéo bỏ một tỉnh trên validation và kiểm tra bằng Desroziers. Việc hiệu chỉnh không huấn luyện lại mạng. Bảng dưới trình bày bán kính tương quan L và tỉ lệ nhiễu theo biến.

**Bảng 3.10: Tham số nội suy tối ưu sau hiệu chỉnh**

| Biến | L | Tỉ lệ nhiễu |
|---|---:|---:|
| t2m, d2m | 200 km | 0,1 |
| u10, v10 | 125 km | 0,2 |
| msl | 400 km | 0,003 |
| tp | 100 km | 0,3 |
| tcc | 150 km | 0,2 |

RMSE dựng lại giá trị tỉnh trên tập test giảm 1–12% so với tham số đặt tay 250 km và 0,1. Nguồn được chỉ định: `ai-engine/artifacts/calibration_in/calibration/report.md`.


> **Ảnh cần bổ sung — Hiệu chỉnh OI:** Chèn `correlation.png` và `cv.png` từ `Back_End/ai-engine/artifacts/calibration_in/calibration/`; đối chiếu `report.md` cùng thư mục để ghi tên biến, tập train/validation, đơn vị và chú giải. Các tệp này hiện chưa có trong thư mục artifacts tại máy đang biên soạn.

*Hình 3.17: Tương quan sai số nền theo khoảng cách*

*Hình 3.18: Kiểm chứng chéo tham số nội suy tối ưu*

### 3.8.2. Kiểm chứng SHOCK và SUSTAINED

Với U-Net, một lần chạy tại một thời điểm bắt đầu được thiết lập tăng 2 °C tại Hà Nội. Khi không điều chỉnh, kết quả trùng baseline. SHOCK áp điều chỉnh một lần ở đầu, cho hiệu ứng +1,04; +0,45; +0,31 và +0,14 °C tại các hạn 6, 24, 48 và 72 giờ. SUSTAINED duy trì mức +2,00 °C tại mọi hạn; các tỉnh cách 42–82 km tăng 1,88–1,99 °C. Tỉ lệ hiệu ứng giữa kịch bản +2 và +1 xấp xỉ 2. Một lần chạy không cho phép kết luận thống kê. Nguồn: `ai-training/README.md`, bước 6b.

### 3.8.3. Cập nhật dự báo theo dữ liệu hiện tại

U-Net giảm MAE 10–16% ở hạn 1–6 giờ, nhưng không vượt công thức làm nhạt dần độ lệch không dùng AI. Đối chiếu sử dụng Open-Meteo Archive, không phải số đo trạm; phạm vi chỉ có 11–13 ngày. Vì vậy trang Mô phỏng là công cụ khảo sát giả định, chưa chứng minh cải thiện dự báo. Nguồn: `ai-training/README.md`, mục thí nghiệm cập nhật dự báo.


> **Bảng cần bổ sung — Cập nhật dự báo theo dữ liệu hiện tại:** Chép bảng MAE theo tuổi dự báo và hạn từ `Back_End/ai-training/README.md`, mục “Thí nghiệm: cập nhật dự báo theo số đo hiện tại”; giữ số mẫu, số đợt, số ngày, bốn phương án so sánh và khoảng tin cậy. Ghi rõ Open-Meteo Archive không phải số đo trạm.

*Bảng 3.11: MAE cập nhật dự báo theo dữ liệu hiện tại*

## 3.9. Mô phỏng trên đợt không khí lạnh có thật

Ba đợt được chọn theo mức giảm nhiệt độ trung bình 15 tỉnh miền Bắc trong 48 giờ, từ dữ liệu giai đoạn 04/10–09/12/2026. Thời điểm bắt đầu là 01 giờ Việt Nam các ngày 08/11, 18/11 và 24/11. Hệ thống dùng diễn biến thực tế làm nền, thay đổi độ mạnh khối khí phía Bắc và không huấn luyện lại mô hình. Nguồn: `ai-training/README.md`, mục mô phỏng đợt thời tiết có thật.

**Bảng 3.12: Nhiệt độ trung bình 15 tỉnh sau 48 giờ (°C)**

| Đợt | ERA5 | Dựng từ 34 tỉnh | Dựng từ bản đồ ERA5 |
|---|---:|---:|---:|
| 08/11 | 14,0 | 20,4 | 18,2 |
| 18/11 | 16,4 | 20,2 | 17,7 |
| 24/11 | 14,4 | 18,7 | 15,0 |

RMSE theo tỉnh ngày 1, 2 và 3 tương ứng là 0,9; 2,4; 3,4 °C khi dựng từ bản đồ đầy đủ; 2,1; 4,4; 5,1 °C khi dựng từ 34 tỉnh; và 3,1; 4,7; 4,8 °C đối với khí hậu. Khi bỏ khối khí, nhiệt độ trung bình sau 48 giờ thay đổi +4,0; +4,9; +4,8 °C theo ba đợt; khi tăng độ mạnh 50%, thay đổi −1,25; −2,0; −1,95 °C. Đối chứng thay đổi vùng phía nam 8°N làm miền Bắc thay đổi dưới 0,2 °C.

**Bảng 3.13: Số tỉnh rét hại thực tế và kịch bản mạnh hơn 50%**

| Ngày | Open-Meteo | Mạnh hơn 50% |
|---|---:|---:|
| 09/11 | 1 | 1 |
| 10/11 | 1 | 2 |
| 19/11 | 0 | 1 |
| 20/11 | 2 | 4 |
| 25/11 | 2 | 5 |
| 26/11 | 1 | 4 |

Rét hại được xác định khi nhiệt độ trung bình ngày dưới 13 °C. Bản tái hiện của mô hình cho 0 tỉnh trong cả sáu ngày, trong khi dữ liệu thực tế cho 0–2 tỉnh. MAE so với Open-Meteo của ba đợt là 2,30; 1,89; 1,37 °C, mỗi đợt gồm 2.448 mẫu tỉnh–giờ. Chỉ có ba đợt cùng mùa; không có số liệu thật cho giả định ngược thực tế; sau khoảng 60 giờ kết quả nhiễu. Kết quả là giả định của mô hình, không phải dự báo.


> **Ảnh cần bổ sung — Mô phỏng đợt không khí lạnh:** Sau khi chạy lại một phiên trên trang Mô phỏng, chụp thẻ chọn đợt và độ mạnh, bản đồ kết quả, phần so sánh với dữ liệu thực tế và số tỉnh rét hại theo từng ngày. Ghi tên đợt, mức điều chỉnh và nguồn dữ liệu; chỉ dùng ảnh của phiên chạy thực tế.

*Hình 3.19: Lựa chọn đợt thời tiết và độ mạnh khối không khí lạnh*

*Hình 3.20: Bản đồ kết quả mô phỏng đợt thời tiết*

*Hình 3.21: So sánh kết quả mô phỏng đợt thời tiết với dữ liệu thực tế*

*Hình 3.22: Số tỉnh rét hại theo ngày trong đợt thời tiết*

## 3.10. Mô hình ngôn ngữ cho trợ lý thời tiết

Qwen2.5-3B-Instruct được tinh chỉnh bằng QLoRA trong hai epoch trên Colab T4, xuất GGUF Q4_K_M và chạy bằng Ollama trên RTX 3050 4 GB. Bộ dữ liệu bản 2 chia theo họ mẫu câu gồm 946 câu train, 114 câu validation và 200 câu test. Dữ liệu do AI sinh, nhãn chưa có người độc lập duyệt và tác giả là người đo.

**Bảng 3.14: Kết quả chọn công cụ và tham số trên dữ liệu tổng hợp**

| Mô hình | Bộ 200 câu | Bộ 18 câu hỏi tiếp |
|---|---:|---:|
| Qwen gốc | 110/200 (55%) | 1/18 |
| Fine-tune bản 1 | 180/200 (90%) | 13/18 |
| Fine-tune bản 2 | 181/200 (91%) | 16/18 |
| Groq gpt-oss-120b | 157/183 (chưa đo xong) | 13/18 |

Trên bộ 200 câu, bản 2 có khoảng tin cậy Wilson 95% từ 86% đến 94%; trên 18 câu hỏi tiếp, kết quả 16/18 có khoảng tin cậy 67% đến 97%. Trung vị độ trễ bản tinh chỉnh khoảng 0,5 giây. LLM chọn công cụ và tham số; số liệu phải đến từ công cụ. Mô phỏng chỉ chạy sau khi người dùng xác nhận thẻ đề xuất. Kết quả chưa thay thế đánh giá trên câu hỏi thực tế được gán nhãn độc lập.
> **Số liệu cần bổ sung — Khoảng tin cậy và bộ đo trợ lý:** Bổ sung khoảng tin cậy Wilson 95% cho từng kết quả trong bảng và hoàn tất phép đo Groq còn dở, nếu có kết quả gốc. Ghi rõ tập câu hỏi, số câu, cách chấm và người đo. Đối chiếu lại kết quả bản 1 với báo cáo đánh giá gốc và `Back_End/ai-training/chatbot/README.md` trước khi chốt báo cáo.
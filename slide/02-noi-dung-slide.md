# Nội dung bài trình chiếu: WeatherTwin AI (bản 2)

Bản nháp để duyệt, chưa dựng slide. **Bản 2** viết lại sau khi đọc báo cáo hoàn thiện `Downloads/docVer2.md`. File này thay thế bản 1. File [01-phan-tich-cau-truc-slide.md](01-phan-tich-cau-truc-slide.md) vẫn đúng về cấu trúc chung, nhưng các số liệu và tình trạng ảnh trong đó đã cũ, lấy file này làm chuẩn.

## 0. Báo cáo mới bổ sung gì cho slide

| Thay đổi trong docVer2 | Ảnh hưởng tới slide |
|---|---|
| **Có đủ ảnh thật cho phần AI** (Hình 3.1–3.23): bản đồ ERA5 – U-Net – sai số, đường cong loss, 6 biểu đồ RMSE, ACC, chi phí–chất lượng, đợt không khí lạnh, tỉ lệ đúng của trợ lý | Hết thiếu ảnh. Tôi đã trích ra `slide/anh-bao-cao-v2/` (106 file, tên `L<dòng>-<số>.png`) |
| Bảng 3.5: U-Net **3 seed**, tỉ số **0,542 ± 0,005** (bản trước: 1 seed, 0,545); Swin U-Net 3 seed, 0,569 ± 0,008 | Slide kết quả đổi số. Bỏ câu "chỉ 1 seed". Chênh lệch U-Net với Swin (0,542 so với 0,569) nay có sai số kèm theo |
| Bảng 3.6–3.9 đầy đủ trên tập test (RMSE 6 biến × 4 hạn × 4 mô hình, ACC, CSI mưa, chi phí) | Slide so sánh dùng số test của cả 4 mô hình, không chỉ U-Net |
| Kiểm thử: chạy lại **16/12/2026**, **496 kiểm thử, 493 đạt, 3 bỏ qua** (Bảng 4.9); 5 tình huống chức năng đều **đúng mong đợi** (Bảng 4.10) | Slide kiểm thử có kết quả thật, bỏ dòng "chưa có kết quả" |
| Trợ lý: Qwen gốc **113/200 (57%)**, bản 2 **181/200 (91%)**, Groq 157/183 (86%); có Hình 3.23 theo nhóm câu hỏi | Đổi số ở slide trợ lý (trước đây ghi 110/200, 55%) |
| Có thêm: mô hình dùng **17 biến** (7 bề mặt + 5 biến × 2 mực áp suất), số mẫu 5844/1460/2924, ERD, 3 phần cơ sở lý thuyết (OI, độ đo, LLM) | Cập nhật slide dữ liệu; thêm ERD vào dự phòng |
| Thông tin bìa đầy đủ: Học viện Công nghệ Bưu chính Viễn thông, Khoa CNTT1, GVHD, tên và mã sinh viên | Điền slide 1 |
| Phân công công việc có tên thành viên (khớp với ảnh bạn gửi) | Thay TV1/TV2/TV3 bằng tên thật |

### Phân công (theo báo cáo, mục 6 phần mở đầu)

| Thành viên | Việc | Gọi tắt trong file |
|---|---|---|
| **Lê Thành Đạt** (B22DCCN189) | App di động; huấn luyện Swin U-Net và U-Net; kiểm thử app; viết báo cáo; backend | **Thành Đạt** |
| **Nguyễn Thế Trường** (B22DCCN885) | Backend, frontend; kiến trúc hệ thống, cơ sở dữ liệu; xử lý dữ liệu, quy trình huấn luyện, đánh giá, tích hợp mô hình; xây dựng và tinh chỉnh trợ lý; kiểm thử hệ thống; viết báo cáo | **Trường** |
| **Lương Tiến Đạt** (B22DCCN190) | Frontend, backend; giao diện app di động; huấn luyện Attention U-Net, ConvLSTM; viết báo cáo | **Tiến Đạt** |

### Đã chốt từ trước

| Mục | Quyết định |
|---|---|
| Thời lượng | 20 phút (chưa kể hỏi đáp); bảng cắt còn 15 phút ở cuối file |
| Ảnh | Chỉ ảnh chụp và biểu đồ có sẵn. Demo trực tiếp làm sau khi slide xong |
| Ảnh dữ liệu mẫu | Được dùng, gắn nhãn **"Dữ liệu mẫu"**. Áp dụng cho 4 ảnh web: `hinh-45`, `hinh-46`, `hinh-47`, `hinh-57`. Báo cáo mới không còn ghi chú này, nên nhãn phải do slide thêm |

### Quy ước trong file

- **Tên người nói không ghi lên slide.** Tên người nói, thời lượng và nguồn của mỗi slide nằm ở dòng *Ghi chú diễn giả*, khi dựng đưa vào phần Notes cùng với lời nói. Trên slide chỉ giữ tên sinh viên ở trang bìa.
- **Chữ trên slide:** đúng như sẽ gõ. **Lời nói:** gợi ý, không đọc nguyên văn.
- **Ảnh:** đường dẫn tương đối từ thư mục `slide/`. `B2/` = `anh-bao-cao-v2/` (ảnh trích từ docVer2). `HA/` = `../report/3.12-Chuong-4-Phat-trien-ung-dung/hinh-anh/` (ảnh giao diện chụp sẵn). Số hình (Hình x.y) theo docVer2.
- Mọi con số có nguồn ở bảng đối chiếu cuối file.

---

## 1. Báo cáo còn chỗ không nhất quán, nên sửa trước khi bảo vệ

Slide dùng số ở **Chương 3 và 4** (mới hơn). Phần Kết luận chưa được cập nhật theo. Hội đồng đọc báo cáo sẽ thấy ngay.

| # | Vị trí trong docVer2 | Vấn đề | Đề xuất |
|---|---|---|---|
| 1 | Kết luận, mục 1.1 | Ghi tỉ số U-Net **0,545**; Bảng 3.5 ghi **0,542 ± 0,005** | Sửa thành 0,542 |
| 2 | Kết luận 1.1 | Ghi "**429** kiểm thử backend ngày **10/12/2026**, cần chạy lại"; mục 4.4.1 đã chạy lại **496** (493 đạt) ngày **16/12/2026** | Cập nhật số và bỏ câu "cần chạy lại" |
| 3 | Kết luận, mục 1.2 | "**hai mô hình chỉ chạy một seed**"; Bảng 3.5 đã có U-Net và Swin 3 seed | Sửa hoặc xóa |
| 4 | Kết luận 1.2 | Ghi chưa có "đo thời gian suy luận"; Bảng 3.9 đã có giây/bước suy luận từng mô hình | Sửa: chỉ chưa đo tải/độ trễ toàn hệ thống |
| 5 | Mục 3.7.2, đoạn sau Bảng 3.5 | Viết "Swin U-Net có RMSE khí áp thấp hơn ở hạn 48, 72, 168 giờ". Bảng 3.6 cho thấy ở **72 giờ ConvLSTM thấp nhất** (2,729), Swin 2,777, U-Net 2,902 | Sửa: "thấp hơn U-Net" hoặc nêu đúng mô hình tốt nhất ở từng hạn |
| 6 | Mục 3.2.3 và 3.7.2 | Bảng 3.2 ghi test **2023–2024**; mục 3.7.2 ghi đánh giá cuối dùng **365 thời điểm khởi đầu trong 2023** | Thống nhất, hoặc giải thích vì sao chỉ dùng 2023 |
| 7 | Mục 3.2.1, 3.2.3, 3.7.2 | Tham chiếu bảng bị lỗi số: "Bảng 30", "Bảng 31", "Bảng 33" (đúng ra 3.1, 3.2, 3.4) | Cập nhật trường tham chiếu |
| 8 | Hình 3.4–3.7 | Chú thích và đoạn văn không nêu thời điểm khởi tạo và tập dữ liệu. Nhãn trên hình ghi hạn 24 giờ = 01 giờ 25/11, hạn 72 giờ = 01 giờ 27/11, không ghi năm, trong khi tập test là 2023–2024 | Bổ sung vào chú thích: khởi tạo khi nào, thuộc tập nào. Nếu là ngày 2026 (ngoài tập test) cần nói rõ |
| 9 | Hình 3.20 | Không nêu đợt nào (08/11, 18/11 hay 24/11) | Ghi rõ đợt |
| 10 | Mục 2 chương 2 | Hình 2.3 ghi "Hỉnh"; Hình 2.15 không thấy chú thích, danh sách hình nhảy 2.14 → 2.16 | Sửa chính tả, kiểm lại số hình |

Các mục 1–3 và 5 ảnh hưởng trực tiếp nội dung slide, nên tôi dùng số của Chương 3–4 và ghi lại ở bảng đối chiếu.

---

## 2. Tổng quan 20 slide

| # | Slide | Người nói (chỉ ghi trong Notes) | Thời lượng |
|---|---|---|---|
| 1 | Trang bìa | cả nhóm | 0:30 |
| 2 | Bài toán | Tiến Đạt | 0:45 |
| 3 | Mục tiêu và phạm vi | Tiến Đạt | 0:45 |
| 4 | Digital Twin: hệ thống ở mức nào | Tiến Đạt | 0:45 |
| 5 | Kiến trúc hệ thống | Trường | 1:15 |
| 6 | Phân tích thiết kế | Tiến Đạt | 0:45 |
| 7 | Dữ liệu ERA5 và tiền xử lý | Trường | 1:15 |
| 8 | Bốn kiến trúc mô hình | Thành Đạt (U-Net, Swin) + Tiến Đạt (Attention, ConvLSTM) | 1:15 |
| 9 | Huấn luyện | Thành Đạt | 0:45 |
| 10 | Kết quả so sánh mô hình | Trường | 1:30 |
| 11 | Đầu ra U-Net so với ERA5 | Thành Đạt | 0:45 |
| 12 | Kiểm chứng kịch bản what-if | Trường | 1:15 |
| 13 | Mô phỏng đợt không khí lạnh có thật | Thành Đạt | 1:30 |
| 14 | Bản đồ, cảnh báo và dự báo | Tiến Đạt | 1:15 |
| 15 | Mô phỏng what-if trên web và app | Thành Đạt | 1:15 |
| 16 | Tích hợp mô hình vào hệ thống | Trường | 1:00 |
| 17 | Trợ lý, dữ liệu và quản trị | Trường | 1:15 |
| 18 | Kiểm thử | Thành Đạt | 1:00 |
| 19 | Kết luận, hạn chế, hướng phát triển | Tiến Đạt | 1:00 |
| 20 | Cảm ơn và hỏi đáp | cả nhóm | 0:15 |
| | **Tổng** | | **20:00** |

Thời gian nói: Thành Đạt khoảng 6:30, Trường khoảng 7:15, Tiến Đạt khoảng 5:30, phần chung 0:45. Trường nhiều hơn vì phụ trách nhiều mảng nhất (dữ liệu, đánh giá, tích hợp, trợ lý, hệ thống). Muốn cân hơn có thể chuyển slide 14 hoặc 6 sang Trường hoặc slide 19 sang Thành Đạt. **Đề xuất, bạn đổi tùy ý.**

---

## Phần A. Đặt vấn đề

### Slide 1. Trang bìa
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **cả nhóm** · **0:30**

**Chữ trên slide**
- ĐỒ ÁN TỐT NGHIỆP
- Xây dựng ứng dụng Digital Twin dự báo thời tiết và mô phỏng kịch bản bằng học sâu
- **WeatherTwin AI**
- Sinh viên: Nguyễn Thế Trường (B22DCCN885) · Lê Thành Đạt (B22DCCN189) · Lương Tiến Đạt (B22DCCN190)
- Giảng viên hướng dẫn: TS. Phạm Hoàng Việt
- Học viện Công nghệ Bưu chính Viễn thông · Khoa Công nghệ thông tin 1 · Hà Nội, 12/2026

**Ảnh:** nền mờ từ `HA/hinh-39.png`.

**Lời nói:** "Kính chào quý thầy cô. Nhóm em xin trình bày đồ án tốt nghiệp: xây dựng ứng dụng Digital Twin dự báo thời tiết và mô phỏng kịch bản bằng học sâu, tên hệ thống là WeatherTwin AI."

---

### Slide 2. Bài toán
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Tiến Đạt** · **0:45** · Nguồn: Phần mở đầu, mục 1 và 2

**Tiêu đề:** Hai nhóm người dùng cần hai loại thông tin khác nhau

**Chữ trên slide**
- *Người dùng phổ thông:* thông tin theo **đúng địa điểm và thời gian** quan tâm; dữ liệu đang nằm rải rác ở nhiều nguồn
- *Nhà nghiên cứu:* ngoài xem dự báo cần **thiết lập kịch bản giả định**, đổi điều kiện đầu vào, **so sánh** các lần thử
- *Yêu cầu chung:* mỗi lần chạy lưu **tham số, phiên bản mô hình, mốc thời gian dữ liệu** để kiểm tra và tái lập

**Ảnh:** không. Hai khung song song, ba biểu tượng (vị trí, kịch bản, truy vết).

**Lời nói:** "Thời tiết khác nhau nhiều giữa các vùng của Việt Nam, nên người dùng cần thông tin đúng nơi và đúng giờ, trong khi dữ liệu dự báo, chất lượng không khí và cảnh báo lại nằm ở nhiều nguồn. Nhà nghiên cứu cần thêm khả năng hỏi 'nếu điều kiện thay đổi thì sao' và so sánh các lần thử, nên mỗi lần chạy phải lưu tham số và phiên bản mô hình để tái lập."

---

### Slide 3. Mục tiêu và phạm vi
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Tiến Đạt** · **0:45** · Nguồn: Phần mở đầu, mục 3 và 4

**Tiêu đề:** Hệ thống làm được gì, và không làm gì

| Làm được | Ngoài phạm vi |
|---|---|
| Bản đồ và các lớp thời tiết theo khu vực | Thu dữ liệu trực tiếp từ trạm IoT (MQTT) |
| Dự báo theo vị trí, giờ và ngày | Mô phỏng thời tiết ba chiều |
| **Mô phỏng what-if** bằng học sâu | Vận hành chính thức |
| Quản lý dữ liệu, mô hình, người dùng | Thay thế bản tin cảnh báo khí tượng chính thức |
| Web (React) và app (Flutter) dùng chung API | |

Dòng chân slide: **Dự báo lấy từ Open-Meteo. Mô hình học sâu phục vụ mô phỏng giả định.**

**Lời nói:** "Mục tiêu là hệ thống web và app theo hướng bản sao số cho thời tiết Việt Nam. Cần nói rõ ngay: dự báo thông thường lấy từ Open-Meteo, còn mô hình học sâu của nhóm dùng cho mô phỏng kịch bản giả định. Nhóm chưa làm thu dữ liệu trạm IoT, mô phỏng ba chiều hay vận hành chính thức, và kết quả không thay thế bản tin khí tượng chính thức."

---

### Slide 4. Digital Twin: hệ thống đang ở mức nào
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Tiến Đạt** · **0:45** · Nguồn: Chương 1, Bảng 1.1, 1.2; tài liệu [1], [26], [27]

**Tiêu đề:** Bản số cập nhật theo chu kỳ và mô phỏng kịch bản, chưa đồng bộ hai chiều

| Mức | Thực tế → bản số | Bản số → thực tế |
|---|---|---|
| Mô hình số | Thủ công | Không |
| Bóng số | Tự động | Không |
| Bản sao số | Tự động | Tự động |

WeatherTwin AI: **Có** bản số, cập nhật theo chu kỳ (Open-Meteo), mô phỏng kịch bản (U-Net), hỗ trợ quyết định · **Chưa** đồng bộ liên tục trạng thái mô hình, chưa đo độ trung thực theo thời gian

**Ảnh:** không. Tô sáng hàng "Bóng số".

**Lời nói:** "Theo luồng dữ liệu, một hệ thống có thể là mô hình số, bóng số hoặc bản sao số đúng nghĩa. Vì khí quyển không thể bị điều khiển, các nghiên cứu bản sao số Trái Đất nhấn mạnh mô phỏng và hỗ trợ ra quyết định. Nhóm tự đánh giá hệ thống có bản số, cập nhật theo chu kỳ và mô phỏng kịch bản, nhưng chưa đồng bộ liên tục và chưa đo độ trung thực theo thời gian."

---

## Phần B. Cơ sở và thiết kế

### Slide 5. Kiến trúc hệ thống
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Trường** · **1:15** · Nguồn: Chương 1 mục 5, Bảng 1.3; Chương 4 mục 4.1

**Tiêu đề:** Web và app dùng chung một cổng API; AI tách riêng khỏi backend

**Chữ trên slide:** sơ đồ + chú thích ngắn
- Gateway → dịch vụ nghiệp vụ: xác thực · bản đồ, cảnh báo · dự báo · **mô phỏng** · trợ lý
- Lưu trữ: MongoDB; bộ đệm: Hazelcast
- **AI engine** (FastAPI + PyTorch) chỉ được gọi từ `simulation-service`
- Hạ tầng: service-registry, config-service · Nguồn ngoài: Open-Meteo, GDACS
- Chân slide: Java 17 · Spring Boot 3.2.4 · React 18 · Flutter · Python/PyTorch

**Ảnh:** **`B2/L1810-1.png` (Hình 4.1)**: sơ đồ tổ chức triển khai, có đủ web, app Android, gateway, dịch vụ nghiệp vụ, AI engine, Hazelcast, MongoDB, hạ tầng. Phương án gọn hơn: `B2/L0918-1.png` (Hình 1.5, có thêm Ollama và nguồn bên ngoài). Gợi ý dùng Hình 4.1 và vẽ lại bằng Canva cho đồng bộ màu.

**Lời nói:** "Web React và app Flutter đều gọi qua một cổng API. Phía sau là các dịch vụ chia theo nghiệp vụ, dữ liệu lưu ở MongoDB, Hazelcast làm bộ đệm. Phần suy luận AI chạy trong một dịch vụ Python riêng, chỉ simulation-service gọi tới. Web và app không kết nối trực tiếp tới cơ sở dữ liệu hay AI engine, nên kiểm soát được quyền truy cập và tách được vòng đời mô hình khỏi phần còn lại."

---

### Slide 6. Phân tích thiết kế
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Tiến Đạt** · **0:45** · Nguồn: Chương 2

**Tiêu đề:** Một tác nhân, bốn vai trò, 14 use case

**Chữ trên slide**
- Tác nhân **Người dùng**, bốn vai trò: khách, người dùng có tài khoản, nhà nghiên cứu, quản trị viên
- 14 use case, năm nhóm: tài khoản · bản đồ, dự báo, cảnh báo · mô phỏng và đánh giá · dữ liệu và quản trị · trợ lý và thông báo
- Phân tích: use case, lớp, ERD, hoạt động, tuần tự

**Ảnh:** `B2/L0948-1.png` (Hình 2.1, biểu đồ use case). Kiểm độ rõ chữ khi phóng. Biểu đồ lớp (Hình 2.2, `L0956-1.jpg`) và ERD (Hình 2.3, `L0962-1.png`) để ở dự phòng.

**Lời nói:** "Phần phân tích xác định một tác nhân là Người dùng với bốn vai trò phân quyền khác nhau, và mười bốn use case từ đăng ký, xem bản đồ, xem dự báo đến tạo và chạy mô phỏng, quản lý dữ liệu, mô hình và trợ lý. Biểu đồ lớp, ERD, hoạt động và tuần tự có ở phần phụ lục slide."

---

## Phần C. Mô hình AI

### Slide 7. Dữ liệu ERA5 và tiền xử lý
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Trường** · **1:15** · Nguồn: Chương 3 mục 3.2, Bảng 3.1, 3.2; tài liệu [3]

**Tiêu đề:** Bốn mô hình dùng chung một kho ERA5 2018–2024, chia theo thời gian

**Chữ trên slide**
- ERA5 (ECMWF), 0,25°, miền **0–35°B, 90–130°Đ**, lưới **141 × 161**
- **17 biến**: 7 biến bề mặt (t2m, d2m, u10, v10, msl, tp, tcc) + 5 biến × 2 mực áp suất (850 và 500 hPa)
- Mốc 00, 06, 12, 18 UTC; mẫu = hai trạng thái cách 6 giờ → trạng thái kế tiếp
- Đầu vào **20 kênh** (7 biến bề mặt × 2 trạng thái + 2 trường tĩnh + 4 đặc trưng thời gian), đầu ra **7 kênh**

| Tập | Giai đoạn | Số mẫu |
|---|---|---:|
| Huấn luyện | 2018–2021 | 5.844 |
| Validation | 2022 | 1.460 |
| Test | 2023–2024 | 2.924 |

**Ảnh:** **`B2/L1339-1.png` (Hình 3.2)**, bản đồ miền ERA5, khoanh Việt Nam.

**Lời nói:** "Nhóm dùng ERA5, bộ tái phân tích của ECMWF, giai đoạn 2018 đến 2024. Miền tính toán bao phủ Việt Nam và vùng xung quanh để mô hình có ngữ cảnh không gian, còn đánh giá chỉ tổng hợp trong lãnh thổ Việt Nam. Mỗi mẫu gồm hai trạng thái cách nhau sáu giờ, mô hình dự đoán phần thay đổi để ra trạng thái kế tiếp. Dữ liệu chia theo thời gian: 2018 đến 2021 huấn luyện, 2022 để chọn mô hình, 2023–2024 đánh giá cuối."

**Lưu ý:** Báo cáo ghi test 2023–2024 nhưng mục 3.7.2 nói đánh giá cuối dùng 365 thời điểm của 2023 (xem dòng 6 ở mục 1). Chốt cách nói trước khi bảo vệ.

---

### Slide 8. Bốn kiến trúc mô hình
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Thành Đạt (U-Net, Swin U-Net) rồi Tiến Đạt (Attention U-Net, ConvLSTM)** · **1:15** · Nguồn: Chương 3 mục 3.3–3.6

**Tiêu đề:** Bốn mô hình cùng mục tiêu học, khác cách khai thác không gian và thời gian

| Mô hình | Đặc điểm | Tham số |
|---|---|---:|
| **U-Net** [5] | Mã hóa–giải mã, 3 mức hạ mẫu, kênh 32–64–128–256, kết nối ngang | 2.090.929 |
| **Attention U-Net** [18] | U-Net + 2 khối Transformer ở tầng đáy (378 vị trí, 4 đầu chú ý) | 2.337.473 |
| **Swin U-Net** [19][20] | Chú ý cửa sổ dịch chuyển, patch 2×2, 3 mức 48–96–192 kênh | 1.248.413 |
| **ConvLSTM** [21] | 2 tầng ConvLSTM, 64 kênh ẩn, xử lý hai khung theo thứ tự thời gian | 950.353 |

Dòng dưới bảng: dự đoán **một bước 6 giờ**, chạy lặp **12 bước = 72 giờ**.

**Ảnh:** `B2/L1311-1.png` (Hình 3.1, quy trình), thu nhỏ bên phải. `B2/L1375-1.png` (Hình 3.3, kiến trúc U-Net) để ở dự phòng B3.

**Lời nói:** "Nhóm xây dựng bốn kiến trúc để so sánh. U-Net là mạng mã hóa–giải mã có kết nối ngang, [Thành Đạt]. Swin U-Net dùng chú ý theo cửa sổ dịch chuyển, [Thành Đạt]. Attention U-Net giữ cấu trúc U-Net và thêm khối Transformer ở tầng đáy, [Tiến Đạt]. ConvLSTM đưa bộ nhớ thời gian vào phép tích chập, [Tiến Đạt]. Cả bốn cùng học phần thay đổi sau sáu giờ; để ra 72 giờ, kết quả mỗi bước được đưa lại vào đầu vào, tổng cộng mười hai bước."

---

### Slide 9. Huấn luyện
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Thành Đạt** · **0:45** · Nguồn: Chương 3 mục 3.7.1, Bảng 3.3, Hình 3.8

**Tiêu đề:** Hai giai đoạn huấn luyện; chọn checkpoint theo chất lượng chuỗi 12 bước

**Chữ trên slide**
- PyTorch, GPU; hàm mất mát **MSE** trên phần thay đổi đã chuẩn hóa; **AdamW**, lịch cosine, giới hạn gradient
- Giai đoạn 1: học **một bước** 6 giờ (tối đa 40 epoch) → Giai đoạn 2: **tinh chỉnh ba bước**, đưa dự đoán trở lại đầu vào (tối đa 10 epoch)
- Dừng sớm sau 6 và 4 epoch không cải thiện
- Checkpoint chọn theo sai số validation khi chạy **chuỗi 12 bước, hạn 24–72 giờ**, không chỉ theo loss một bước

**Ảnh:** **`B2/L1483-1.png` (Hình 3.8)**: đường cong loss huấn luyện và validation của 4 mô hình, có đánh dấu giai đoạn và checkpoint được chọn.

**Lời nói:** "Quá trình học gồm hai giai đoạn: học một bước sáu giờ, rồi tinh chỉnh ba bước bằng cách đưa kết quả dự đoán trở lại đầu vào để giảm sai số tích lũy. Hình cho thấy loss huấn luyện và validation của từng mô hình; vòng tròn là checkpoint được chọn, xét theo sai số trên chuỗi mười hai bước chứ không chỉ loss một bước. Phần thông số chi tiết theo từng mô hình có ở slide dự phòng."

**Lưu ý:** hình chỉ vẽ một seed cho mỗi mô hình (U-Net seed 42, Attention U-Net seed 3, Swin U-Net seed 42, ConvLSTM seed 1). Nói rõ nếu bị hỏi.

---

### Slide 10. Kết quả so sánh mô hình
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Trường** · **1:30** · Nguồn: Chương 3 mục 3.7.2, Bảng 3.5, 3.6, 3.9; Hình 3.9, 3.16

**Tiêu đề:** U-Net đạt tỉ số RMSE thấp nhất so với persistence: 0,542 ± 0,005 trên validation 2022

**Chữ trên slide (trái: Hình 3.16, phải: Hình 3.9)**
- Tỉ số = RMSE mô hình / RMSE persistence (càng thấp càng tốt), trung bình 6 chỉ số, hạn 24–72 giờ, validation 2022, vùng Việt Nam

| Mô hình | Seed | Tỉ số |
|---|---:|---:|
| **U-Net** | 3 | **0,542 ± 0,005** |
| Swin U-Net | 3 | 0,569 ± 0,008 |
| Attention U-Net | 3 | 0,570 ± 0,007 |
| ConvLSTM | 2 | 0,617 ± 0,002 |

- Trên tập test, RMSE nhiệt độ (°C), U-Net so với persistence: 1,392 / 1,820 / 2,442 / 3,294 so với 2,107 / 2,903 / 3,328 / 3,957 ở hạn 24 / 48 / 72 / 168 giờ
- Chi phí U-Net: 0,0059 s/bước, GPU đỉnh 908 MB

Chân slide, **bắt buộc có:**
- U-Net **không tốt nhất ở mọi chỉ số**: Swin U-Net thấp hơn U-Net ở khí áp (hạn 48, 72, 168 giờ), ConvLSTM thấp nhất ở khí áp 72 giờ
- Ở hạn 168 giờ, trừ tốc độ gió, RMSE cả bốn mô hình đều **lớn hơn khí hậu trung bình**
- Đường persistence dao động theo chu kỳ ngày vì giữ nguyên trạng thái ban đầu

**Ảnh:** **`B2/L1612-1.png` (Hình 3.16)**: tỉ số so với số tham số, có thanh sai số; **`B2/L1584-1.png` (Hình 3.9)**: RMSE nhiệt độ theo hạn, bốn mô hình + persistence + khí hậu. Năm biểu đồ RMSE còn lại (3.10–3.14) và ACC (3.15) để ở dự phòng B5: `L1588`, `L1592`, `L1596`, `L1600`, `L1604`, `L1608`.

**Lời nói:** "Nhóm chọn mô hình theo tỉ số RMSE so với persistence, tức là giữ nguyên trạng thái ban đầu, trên validation 2022. U-Net có tỉ số thấp nhất, 0,542, nghĩa là sai số bằng khoảng 54% so với persistence, với ba seed. Swin U-Net và Attention U-Net gần nhau, ConvLSTM cao nhất. Biểu đồ bên phải cho RMSE nhiệt độ trên tập test theo hạn dự báo: bốn mô hình đều thấp hơn persistence và khí hậu ở các hạn ngắn. Cần nói rõ U-Net không thắng ở mọi chỉ số, và ở hạn một trăm sáu mươi tám giờ phần lớn các chỉ số đều kém khí hậu trung bình, đó là hạn chế của cách chạy lặp từng bước. U-Net được chọn triển khai, mỗi bước mất khoảng sáu mili giây."

---

### Slide 11. Đầu ra U-Net so với ERA5
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Thành Đạt** · **0:45** · Nguồn: Chương 3 mục 3.3.3, Hình 3.4

**Tiêu đề:** Trường nhiệt độ U-Net tái hiện khá sát ERA5; sai số lớn dần ở hạn xa

**Chữ trên slide**
- Ba cột: ERA5 · U-Net · sai số (U-Net − ERA5), cùng thang màu
- Hạn 24 giờ: RMSE Việt Nam **0,84 °C**, sai lệch trung bình +0,09 °C
- Hạn 72 giờ: RMSE Việt Nam **1,34 °C**, sai lệch trung bình −0,88 °C (mô hình thiên về lạnh hơn)
- Chân slide: **một lần khởi tạo minh họa**, không thay cho đánh giá trên tập test (xem slide 10)

**Ảnh:** **`B2/L1389-1.png` (Hình 3.4)**. Ba mô hình còn lại: Hình 3.5–3.7 (`L1411`, `L1431`, `L1451`) để dự phòng B3.

**Lời nói:** "Đây là một ví dụ đầu ra. Cột trái là ERA5, giữa là U-Net, phải là sai số. Ở hạn hai mươi bốn giờ RMSE trên lãnh thổ Việt Nam là khoảng 0,84 độ, sai lệch trung bình gần không. Ở hạn bảy mươi hai giờ RMSE tăng lên 1,34 độ và mô hình có xu hướng lạnh hơn ERA5 khoảng 0,9 độ. Đây là một lần khởi tạo minh họa để xem vị trí sai lệch, kết luận về độ chính xác dựa vào đánh giá trên tập test ở slide trước."

**Cần xác nhận trước khi dùng:** thời điểm khởi tạo và tập dữ liệu của hình (mục 1, dòng 8). Nhãn trên hình chỉ ghi "01 giờ 25/11" và "01 giờ 27/11", không ghi năm.

---

### Slide 12. Kiểm chứng kịch bản what-if
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Trường** · **1:15** · Nguồn: Chương 3 mục 3.1 và 3.8.2

**Tiêu đề:** Mô hình phản ứng nhất quán khi can thiệp, nhưng chưa phải bằng chứng độ chính xác khí tượng

**Chữ trên slide**
- Cùng một mô hình chạy **chuỗi đối chứng** và **chuỗi có điều chỉnh**; lấy chênh lệch, cộng vào dự báo nền
- **SHOCK**: can thiệp một lần ở đầu · **SUSTAINED**: duy trì sau mỗi bước 6 giờ
- Thử nghiệm: tăng nhiệt độ Hà Nội **+2 °C**

| Phép kiểm | Kết quả |
|---|---|
| Không điều chỉnh | Trùng chuỗi nền |
| SHOCK, hạn 6 / 24 / 48 / 72 giờ | +1,04 / +0,45 / +0,31 / +0,14 °C |
| SUSTAINED | Giữ +2,00 °C ở mọi hạn; tỉnh cách 42–82 km tăng 1,88–1,99 °C |
| Kịch bản +2 so với +1 | Tỉ lệ hiệu ứng xấp xỉ 2 |

Nhãn đỏ: **Một lần chạy, một thời điểm bắt đầu. Không dùng để kết luận thống kê.**

**Ảnh:** `HA/hinh-45-ban-do-ket-qua-mo-phong-web.png`, nhãn **"Dữ liệu mẫu"**. Không đọc số từ ảnh này (số trong ảnh là số mẫu).

**Lời nói:** "Để biết mô hình có phản ứng hợp lý không, nhóm thử tăng nhiệt độ Hà Nội hai độ. Khi không can thiệp, kết quả trùng khớp chuỗi nền. Với SHOCK, tác động một lần giảm dần từ hơn một độ sau sáu giờ xuống còn 0,14 độ sau bảy mươi hai giờ. Với SUSTAINED, mức hai độ được giữ suốt, và các tỉnh lân cận cách bốn mươi đến tám mươi cây số tăng gần hai độ. Các phép kiểm này cho thấy phản ứng nhất quán, không chứng minh độ chính xác khí tượng, và mới là một lần chạy."

---

### Slide 13. Mô phỏng đợt không khí lạnh có thật
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Thành Đạt** · **1:30** · Nguồn: Chương 3 mục 3.9, Bảng 3.12, 3.13; Hình 3.19–3.22

**Tiêu đề:** Dùng diễn biến thực làm nền, đổi độ mạnh khối khí lạnh, đối chiếu với dữ liệu thực

**Chữ trên slide**
- 3 đợt: 08/11, 18/11, 24/11/2026, chọn theo mức giảm nhiệt trung bình **15 tỉnh miền Bắc** trong 48 giờ; **không huấn luyện lại**
- Dựng từ bản đồ ERA5: RMSE theo tỉnh ngày 1 / 2 / 3 = **0,9 / 2,4 / 3,4 °C** (khí hậu: 3,1 / 4,7 / 4,8)
- Bỏ khối khí: nhiệt độ sau 48 giờ +4,0 / +4,9 / +4,8 °C; tăng độ mạnh 50%: −1,25 / −2,0 / −1,95 °C
- Số tỉnh rét hại (<13 °C): ngày 25/11 thực tế 2, kịch bản mạnh hơn 50% → 5
- MAE bản tái hiện so với Open-Meteo: 2,30 / 1,89 / 1,37 °C (2.448 mẫu tỉnh–giờ mỗi đợt)

Chân slide, **bắt buộc có:** Chỉ 3 đợt cùng mùa · bản tái hiện cho **0 tỉnh rét hại cả 6 ngày** (thực tế 0–2) · sau ~60 giờ kết quả nhiễu · **là giả định của mô hình, không phải dự báo**

**Ảnh (có sẵn, thật):**
- **`B2/L1694-1.png` (Hình 3.19)**: a) ba đợt trên chuỗi nhiệt 05/10–09/12; b) bốn mức độ mạnh của đợt 24/11
- **`B2/L1698-1.png` (Hình 3.20)**: bản đồ tỉnh: thực tế, kịch bản mạnh hơn 50%, chênh lệch
- **`B2/L1702-1.png` (Hình 3.21)**: mô hình tái hiện so với Open-Meteo, ba đợt, kèm MAE
- **`B2/L1706-1.png` (Hình 3.22)**: số tỉnh rét hại theo ngày

Chọn tối đa 2 ảnh cho slide chính: Hình 3.19 (b) và Hình 3.22 là kể chuyện rõ nhất. Hình 3.20, 3.21 để dự phòng B7.

**Lời nói:** "Để thử trên tình huống có thật, nhóm chọn ba đợt không khí lạnh ở miền Bắc. Hệ thống lấy diễn biến thực tế làm nền, thay đổi độ mạnh khối khí phía Bắc và không huấn luyện lại. Hình trên cho thấy nhiệt độ trung bình mười lăm tỉnh trong đợt 24 tháng 11 theo bốn mức: không có khối khí lạnh, yếu hơn, như thật và mạnh hơn năm mươi phần trăm. Với mức mạnh hơn, số tỉnh rét hại tăng, ví dụ từ hai lên năm tỉnh ngày 25 tháng 11. Cần nêu giới hạn: chỉ ba đợt cùng mùa, bản tái hiện chưa bắt được tỉnh rét hại thực tế, và đây là kết quả giả định của mô hình, không phải dự báo."

**Cần xác nhận:** Hình 3.20 chưa ghi đợt nào (mục 1, dòng 9).

---

## Phần D. Ứng dụng

### Slide 14. Bản đồ, cảnh báo và dự báo
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Tiến Đạt** · **1:15** · Nguồn: Chương 4 mục 4.2.2, Bảng 4.4, 4.5

**Tiêu đề:** Bản đồ sáu lớp theo 34 tỉnh, cảnh báo theo khu vực, dự báo theo vị trí

**Chữ trên slide**
- Sáu lớp: nhiệt độ · mưa · gió · mây · CAPE · UV
- Chọn địa điểm → thông số hiện tại → dự báo theo giờ và ngày; app ưu tiên GPS
- Cảnh báo lọc theo mức nguy hiểm, **nguồn: Open-Meteo, GDACS**
- **Dự báo thông thường là của Open-Meteo, không phải kết quả AI**

**Ảnh:** web: `HA/hinh-39.png` (lớn), `HA/hinh-41.png`; app: `HA/hinh-40-ban-do-thoi-tiet-app.png`, `HA/hinh-43-canh-bao-app.png`, `HA/hinh-42-du-bao-app.png`. Nhãn "Web" / "App Android".

**Lời nói:** "Trang bản đồ có sáu lớp dữ liệu trên ranh giới ba mươi bốn tỉnh. Chọn một địa điểm sẽ hiện thông số hiện tại và chuyển sang dự báo theo giờ, theo ngày, app ưu tiên vị trí GPS. Cảnh báo lọc theo khu vực và mức nguy hiểm. Nhắc lại, phần dự báo này lấy từ Open-Meteo, mô hình học sâu của nhóm không thay dự báo thông thường."

---

### Slide 15. Mô phỏng what-if trên web và app
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Thành Đạt** · **1:15** · Nguồn: Chương 4 mục 4.2.3, Bảng 4.6; Bảng 4.2

**Tiêu đề:** Chọn vùng, chỉnh tham số, chạy, xem chênh lệch so với dự báo gốc

**Chữ trên slide**
- Web: tạo kịch bản, chạy phiên, bản đồ kết quả, so sánh chuỗi, đánh giá sai số, xuất Excel
- App: mô phỏng **theo tỉnh** trên bản đồ; đề xuất và xác nhận qua trợ lý
- Mỗi phiên lưu cấu hình, phiên bản mô hình, kết quả để xem lại, so sánh

**Ảnh:** `HA/hinh-44.png` (thiết lập, web); `HA/hinh-45-ban-do-ket-qua-mo-phong-web.png` và `HA/hinh-46-so-sanh-chuoi-mo-phong-web.png` (nhãn **"Dữ liệu mẫu"**); app: `HA/mo-phong-chinh-thong-so-app.png`, `HA/mo-phong-ket-qua-app.png`. Có thể rút còn hai ảnh web và hai ảnh app.

**Lời nói:** "Trên web, nhà nghiên cứu chọn vùng, điều chỉnh tham số, chạy phiên mô phỏng rồi xem bản đồ kết quả và biểu đồ so sánh với dự báo gốc, kèm đánh giá sai số và xuất Excel. App Android hỗ trợ mô phỏng theo tỉnh, và đề xuất, xác nhận kịch bản qua trợ lý, nhưng chưa có giao diện phân tích đầy đủ như web. Ảnh kết quả ở đây dùng dữ liệu mẫu để minh họa giao diện."

---

### Slide 16. Tích hợp mô hình vào hệ thống
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Trường** · **1:00** · Nguồn: Chương 4 mục 4.3, Hình 4.2, 4.3

**Tiêu đề:** Mô phỏng chạy bất đồng bộ; giao diện chỉ truy vấn trạng thái phiên

**Chữ trên slide**
1. Web hoặc trợ lý gửi kịch bản → `simulation-service` kiểm tra quyền, kịch bản, mô hình, engine (thiếu thì **từ chối kèm lý do**, trả 409)
2. Tạo phiên **chờ** → tác vụ nền chuẩn bị dữ liệu → AI engine suy luận
3. Kiểm tra, lưu kết quả → phiên **hoàn thành** hoặc **thất bại**
4. Giao diện truy vấn trạng thái và đọc kết quả từ backend

U-Net **1.0.0** triển khai từ 08/12/2026 · Đánh giá theo phiên: MAE, RMSE, bias, số mẫu hợp lệ

**Ảnh:** **`B2/L1906-1.png` (Hình 4.2)**: luồng xử lý phiên mô phỏng, đã vẽ sẵn. Hình 4.3 (giao diện đánh giá, `B2/L1924-1.png`, dữ liệu mẫu) để dự phòng.

**Lời nói:** "Khi nhận một kịch bản, simulation-service kiểm tra quyền, kiểm tra đã có mô hình triển khai và AI engine sẵn sàng chưa, nếu không thì từ chối kèm lý do. Nếu đủ, hệ thống tạo phiên chờ, chạy ở nền, gọi AI engine suy luận rồi lưu kết quả. Giao diện không giữ kết nối tới AI engine, chỉ hỏi trạng thái phiên. Gói mô hình đóng chung trọng số, thứ tự biến và thống kê chuẩn hóa để suy luận dùng đúng cấu hình đã học."

---

### Slide 17. Trợ lý, dữ liệu và quản trị
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Trường** · **1:15** · Nguồn: Chương 3 mục 3.10, Bảng 3.14–3.16, Hình 3.23; Chương 4 mục 4.2.4–4.2.5

**Tiêu đề:** Trợ lý chỉ chọn công cụ và tham số; mô phỏng chỉ chạy sau khi người dùng xác nhận

**Chữ trên slide**
- Qwen2.5-3B-Instruct tinh chỉnh **QLoRA** (Colab T4), xuất GGUF Q4_K_M, chạy bằng Ollama trên RTX 3050 4 GB
- Chọn 1 trong **6 công cụ**; số liệu luôn lấy từ dịch vụ của hệ thống; trung vị độ trễ ~0,5 giây
- Dữ liệu: 2.000 câu tổng hợp, chia theo **655 họ mẫu câu** (tránh rò rỉ); bản 2: 946 / 114 / 200 câu

| Bộ đo tổng hợp | Qwen gốc | Tinh chỉnh bản 2 |
|---|---:|---:|
| 200 câu | 113/200 (57%) | **181/200 (91%)**, Wilson 95%: 86–94% |
| 18 câu hỏi tiếp | 1/18 | **16/18**, 67–97% |

Chân slide: bộ đo **do AI sinh, nhãn do thành viên nhóm lập, tác giả tự đo**; chưa thay đánh giá trên câu hỏi thực có người độc lập gán nhãn.

**Ảnh:** **`B2/L1771-1.png` (Hình 3.23)**: tỉ lệ đúng theo 11 nhóm câu hỏi, Qwen gốc so với bản tinh chỉnh 2. Giao diện: `HA/hinh-52.png` (trợ lý web), `HA/hinh-49.png` (nguồn dữ liệu), `HA/hinh-50.png` (trạng thái mô hình). Chọn Hình 3.23 làm ảnh chính, một ảnh giao diện làm phụ.

**Điểm đáng nói trong Hình 3.23:** nhóm "Hỏi tiếp" cả hai đều chỉ 8/18, tinh chỉnh không cải thiện ở nhóm này; Qwen gốc rất kém ở "Xin lời khuyên" (1/14, bản 2 đạt 14/14) và "Cảnh báo, bão, lũ" (3/18, bản 2 đạt 16/18).

**Lời nói:** "Trợ lý dùng Qwen2.5 ba tỷ tham số, tinh chỉnh bằng QLoRA và chạy cục bộ qua Ollama. Nguyên tắc thiết kế: mô hình chỉ chọn một trong sáu công cụ và tham số, số liệu thời tiết đến từ các dịch vụ, và mô phỏng chỉ chạy sau khi người dùng xác nhận thẻ đề xuất. Trên bộ hai trăm câu, tỉ lệ chọn đúng tăng từ 57% lên 91%. Biểu đồ theo nhóm câu hỏi cho thấy cải thiện lớn ở lời khuyên và cảnh báo thiên tai, nhưng nhóm câu hỏi tiếp chưa cải thiện. Cần nói rõ bộ đo này do AI sinh và nhóm tự đo, nên đây là số liệu tham khảo."

---

## Phần E. Đánh giá và kết luận

### Slide 18. Kiểm thử
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Thành Đạt** · **1:00** · Nguồn: Chương 4 mục 4.4, Bảng 4.9, 4.10

**Tiêu đề:** 496 kiểm thử tự động, 493 đạt; năm tình huống chức năng đều đúng mong đợi

**Chữ trên slide**

*Kiểm thử tự động (chạy lại 16/12/2026): không có test lỗi; 3 test bị bỏ qua (chỉ chạy khi bật riêng)*

| Thành phần | Số test |
|---|---:|
| api-gateway | 13 |
| authen-service | 35 |
| service1 | 181 |
| service2 | 108 |
| hazelcast-service | 10 |
| simulation-service | 30 |
| chatbot-service | 52 (49 đạt, 3 bỏ qua) |
| ai-engine | 38 |
| Mã huấn luyện mô hình | 29 |
| **Tổng** | **496** |

*Kiểm thử chức năng trên hệ thống chạy đủ dịch vụ (Bảng 4.10)*
- Sai mật khẩu liên tiếp: lần 1–4 trả 401, từ lần 5 trả **429** (khóa kể cả khi nhập đúng)
- Token hết hạn: 403 · Chạy mô phỏng khi chưa có mô hình: **409**, không tạo kết quả
- Mô phỏng đợt không khí lạnh: hoàn thành sau **~4 giây**
- Mô phỏng qua trợ lý: chưa xác nhận thì không tạo phiên

Chân slide: dữ liệu bản sao và tài khoản thử nghiệm; tình huống trợ lý thử khi **LLM không hoạt động** (xử lý bằng luật). **Chưa có:** kiểm thử tải, độ trễ toàn hệ thống, kiểm thử đầu cuối trên giao diện.

**Ảnh:** không. Có thể dùng biểu đồ cột ngang cho số test theo thành phần.

**Lời nói:** "Hệ thống có bốn trăm chín mươi sáu kiểm thử tự động, chạy lại ngày mười sáu tháng mười hai, bốn trăm chín mươi ba đạt, ba bỏ qua vì chỉ chạy khi bật riêng, không có test lỗi. Ngoài ra nhóm thử năm tình huống chức năng trên hệ thống chạy đầy đủ dịch vụ: khóa đăng nhập sau năm lần sai, từ chối token hết hạn, từ chối mô phỏng khi chưa có mô hình, chạy xong đợt không khí lạnh trong khoảng bốn giây và chỉ chạy mô phỏng qua trợ lý sau khi xác nhận. Nhóm chưa kiểm thử tải và chưa đo độ trễ toàn hệ thống."

---

### Slide 19. Kết luận, hạn chế, hướng phát triển
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **Tiến Đạt** · **1:00** · Nguồn: Kết luận và hướng phát triển (đã cập nhật số theo Chương 3–4, xem mục 1)

**Tiêu đề:** Đã xây dựng hệ thống chạy được; các hạn chế chính được nêu rõ

| Kết quả | Hạn chế | Hướng phát triển |
|---|---|---|
| Web React, app Flutter, backend Spring Boot, AI engine Python | Chỉ 3 đợt không khí lạnh, cùng mùa; chưa dùng số đo trạm | Quan trắc độc lập; so sánh mô hình cùng điều kiện |
| Quy trình ERA5; 4 mô hình, 3 seed (trừ ConvLSTM 2); U-Net triển khai, tỉ số 0,542 | Ở hạn 168 giờ phần lớn chỉ số kém khí hậu trung bình | Khảo sát tích hợp trạm IoT |
| Mô phỏng what-if, đánh giá theo phiên | Bộ đo trợ lý do AI sinh | Mô phỏng trên di động đầy đủ, thông báo đẩy |
| 496 kiểm thử tự động (493 đạt), 5 tình huống chức năng đúng | App chưa có mô phỏng như web; chưa kiểm thử tải, đầu cuối, phục hồi tác vụ | Xác thực email, phục hồi tác vụ, kiểm thử tải |

Chân slide: **Kết quả mô phỏng không thay thế bản tin dự báo, cảnh báo khí tượng chính thức.**

**Lời nói:** "Tóm lại, nhóm đã xây dựng hệ thống WeatherTwin AI gồm web, app, backend và phân hệ AI, có quy trình xử lý ERA5, huấn luyện bốn mô hình và triển khai U-Net cho mô phỏng what-if, kèm bốn trăm chín mươi sáu kiểm thử tự động. Hạn chế chính là số đợt không khí lạnh còn ít, chưa dùng số đo trạm, ở hạn dài nhiều chỉ số kém khí hậu trung bình, bộ đo trợ lý do AI sinh, app chưa có mô phỏng đầy đủ và chưa kiểm thử tải. Hướng tiếp theo là bổ sung quan trắc độc lập, khảo sát tích hợp trạm IoT, hoàn thiện kiểm thử và vận hành."

---

### Slide 20. Cảm ơn và hỏi đáp
**Ghi chú diễn giả** (đưa vào phần Notes, không ghi lên slide): người nói **cả nhóm** · **0:15**

**Chữ trên slide:** Xin cảm ơn quý thầy cô đã lắng nghe · Nhóm xin được nhận câu hỏi

---

## Slide dự phòng (không trình bày, mở khi bị hỏi)

| Mã | Tiêu đề | Chữ và ảnh | Phục vụ câu hỏi |
|---|---|---|---|
| B1 | Mô hình dữ liệu | `B2/L0956-1.jpg` (Hình 2.2, biểu đồ lớp), `B2/L0962-1.png` (Hình 2.3, ERD) | Cấu trúc dữ liệu |
| B2 | Luồng xử lý chi tiết | Hình 2.4–2.10 (hoạt động): `L1181`, `L1187`, `L1191`, `L1197`, `L1201`, `L1207`, `L1213`; Hình 2.11–2.21 (tuần tự): `L1223` … `L1293` | Luồng nghiệp vụ |
| B3 | Kiến trúc và đầu ra từng mô hình | Hình 3.3 `L1375`; Hình 3.5 `L1411`, 3.6 `L1431`, 3.7 `L1451` (đầu ra Attention, Swin, ConvLSTM) | Vì sao chọn U-Net |
| B4 | Thiết lập huấn luyện chi tiết | Bảng 3.3: U-Net và Swin: batch 8 / 4, lr 0,001 / 0,0003, wd 0,0001. Attention U-Net: batch 16 / 8, lr 0,00127, wd 0,001. ConvLSTM: batch 16 / 8, lr 0,00088, wd 0,00001. Cùng: AdamW, 40 + 10 epoch tối đa, dừng sớm 6 và 4. Độ đo MAE, RMSE, ACC, CSI, bias, tỉ số so với persistence | Cách huấn luyện, độ đo |
| B5 | **Kết quả đầy đủ trên tập test** | Bảng 3.6 (RMSE 6 biến × 4 hạn × 4 mô hình + persistence + khí hậu), Bảng 3.7 (ACC), Bảng 3.8 (CSI mưa), Bảng 3.9 (chi phí). Biểu đồ `L1588` (độ ẩm), `L1592` (mưa), `L1596` (khí áp), `L1600` (gió), `L1604` (mây), `L1608` (ACC nhiệt độ) | Số liệu các biến khác |
| B6 | Hiệu chỉnh nội suy tối ưu (OI) | Bảng 3.10: t2m, d2m L = 200 km, nhiễu 0,1; u10, v10 125 km, 0,2; msl 400 km, 0,003; tp 100 km, 0,3; tcc 150 km, 0,2. RMSE dựng lại giá trị tỉnh giảm 1–12% so với tham số đặt tay. Hình 3.17 `B2/L1640-1.png`, Hình 3.18 `B2/L1644-1.png` (**chưa mở xem**). Phương pháp: Hollingsworth–Lönnberg, kiểm chứng chéo bỏ một tỉnh, kiểm tra Desroziers | Phần đồng hóa dữ liệu |
| B7 | Đợt không khí lạnh: chi tiết | Hình 3.20 `L1698`, 3.21 `L1702`; Bảng 3.12, 3.13 đầy đủ | Chi tiết đợt lạnh |
| B8 | Cập nhật dự báo theo dữ liệu hiện tại | Bảng 3.11: U-Net giảm MAE 10–16% ở hạn 1–6 giờ (tuổi dự báo 1 giờ: 0,495 → 0,447; 12 giờ: 0,598 → 0,506; 24 giờ: 0,660 → 0,554) **nhưng không vượt** "độ lệch nhạt dần" (0,422; 0,496; 0,530). Ở hạn 7–24 giờ gần như không khác dự báo gốc. Open-Meteo Archive, không phải số đo trạm, 11–13 ngày. **Kết luận: chưa chứng minh AI cải thiện dự báo** | "AI có cải thiện dự báo không?" |
| B9 | Trợ lý: bộ câu hỏi và tham số | Bảng 3.14 (phân bố 11 nhóm câu hỏi), Bảng 3.15 (QLoRA: r = 16, α = 16, 238 bước, 2 epoch, loss validation 0,0066 → 0,0015, bản 1 mất ~57 phút); Bảng 3.16 đầy đủ (bản 1: 183/200, 92%; Groq gpt-oss-120b: 157/183, 86%). Hai bản tinh chỉnh chênh 2 câu, chưa đủ kết luận bản nào tốt hơn | Độ tin cậy trợ lý |
| B10 | Chức năng phụ | `HA/hinh-35.png`, `hinh-36…`, `hinh-37…`, `hinh-38…` (tài khoản, hồ sơ, tùy chọn); `hinh-48…` (xuất Excel); `hinh-51.png` (quản lý người dùng); `hinh-54…`, `hinh-55…` (thông báo) | Chức năng phụ |
| B11 | Phân công | Bảng phân công ba thành viên (xem phần đầu file) | Ai làm gì |

---

## Bảng cắt xuống 15 phút

| Thay đổi | Tiết kiệm |
|---|---|
| Gộp slide 2 và 3 (bài toán + mục tiêu) | 0:45 |
| Bỏ slide 4 (Digital Twin), chuyển một dòng sang slide 3 | 0:45 |
| Gộp slide 9 và 11 vào slide 10 (loss và đầu ra chuyển sang dự báo B3) | 1:30 |
| Rút slide 14 còn 0:45 (chỉ bản đồ và dự báo web) | 0:30 |
| Chuyển slide 17 sang dự báo, giữ một dòng về trợ lý ở slide 16 | 1:15 |
| Rút slide 13 còn 1:00; rút slide 6 còn 0:30 | 0:45 |
| **Tổng** | khoảng **5:30 → còn 14:30** |

---

## Bảng đối chiếu số liệu

| Con số trên slide | Nguồn trong docVer2 | Ghi chú |
|---|---|---|
| Bìa: tên, mã sinh viên, GVHD, Học viện, Khoa, 12/2026 | Trang bìa, lời cảm ơn | |
| Phân công | Phần mở đầu, mục 6 | Khớp với ảnh bạn gửi |
| 17 biến; lưới 141×161; 0,25°; 0–35°B, 90–130°Đ | Mục 3.2.1 | |
| 5.844 / 1.460 / 2.924 mẫu; 2018–2021 / 2022 / 2023–2024 | Bảng 3.2 | Mâu thuẫn với "365 thời điểm của 2023" ở mục 3.7.2 |
| 20 kênh vào, 7 kênh ra | Mục 3.2.3 | |
| Số tham số 4 mô hình | Bảng 3.5, 3.9 | |
| Tỉ số 0,542 ± 0,005 / 0,569 ± 0,008 / 0,570 ± 0,007 / 0,617 ± 0,002; seed 3 / 3 / 3 / 2 | Bảng 3.5 | Bản 1 ghi 0,545 và 1 seed, đã lỗi thời |
| RMSE t2m test: 1,392 / 1,820 / 2,442 / 3,294 (U-Net); 2,107 / 2,903 / 3,328 / 3,957 (persistence) | Bảng 3.6 | Bản 1 ghi 1,417 / 1,851 / 2,419 / 3,202, đã lỗi thời |
| 0,0059 s/bước; 908 MB (U-Net) | Bảng 3.9 | Bản 1 ghi 0,0058 |
| Hình 3.4: RMSE Việt Nam 0,84 °C và sai lệch +0,09 °C (24 giờ); 1,34 °C và −0,88 °C (72 giờ) | Nhãn trong Hình 3.4 | Đọc từ ảnh, không có trong văn bản |
| SHOCK +1,04 / +0,45 / +0,31 / +0,14 °C; SUSTAINED +2,00 °C; 42–82 km, 1,88–1,99 °C | Mục 3.8.2 | |
| ERA5 14,0 / 16,4 / 14,4; dựng 34 tỉnh 20,4 / 20,2 / 18,7; dựng bản đồ ERA5 18,2 / 17,7 / 15,0 | Bảng 3.12 | |
| RMSE ngày 1–3: 0,9 / 2,4 / 3,4; 2,1 / 4,4 / 5,1; 3,1 / 4,7 / 4,8 | Mục 3.9 | Dựng từ bản đồ ERA5 / từ 34 tỉnh / khí hậu |
| +4,0 / +4,9 / +4,8; −1,25 / −2,0 / −1,95; MAE 2,30 / 1,89 / 1,37; 2.448 mẫu | Mục 3.9 | |
| Số tỉnh rét hại 25/11: 2 → 5 | Bảng 3.13, Hình 3.22 | |
| 2.000 câu, 655 họ mẫu, 946 / 114 / 200; 6 công cụ | Mục 3.10.1 | |
| 113/200 (57%), 181/200 (91%), 1/18, 16/18; Wilson 86–94%, 67–97%; Groq 157/183 | Bảng 3.16, mục 3.10.3 | Bản 1 ghi 110/200 và 55%, đã lỗi thời |
| 496 test, 493 đạt, 3 bỏ qua; theo thành phần | Bảng 4.9 | Chạy lại 16/12/2026; bản 1 ghi 429 ngày 10/12 |
| 5 tình huống: 401×4 rồi 429; 403; 409; ~4 giây; trợ lý theo xác nhận | Bảng 4.10 | Tình huống trợ lý thử khi LLM tắt |
| U-Net 1.0.0 triển khai 08/12/2026 | Mục 3.3.2 | |

---

## Việc còn lại cho bạn

1. **Sửa 10 điểm ở mục 1** (đặc biệt 1, 2, 3, 5, 6) trong báo cáo, hoặc quyết định slide nói theo số nào nếu bị hỏi.
2. **Xác nhận Hình 3.4** (khởi tạo lúc nào, tập nào) và **Hình 3.20** (đợt nào) trước khi chiếu.
3. Tôi chưa mở xem từng ảnh ở `anh-bao-cao-v2`; mới kiểm các hình 3.4, 3.8, 3.9, 3.16, 3.19–3.23, 4.1, 4.2 và 1.5. Các hình còn lại (3.10–3.15, 3.17, 3.18, 3.1–3.3, 3.5–3.7, sơ đồ chương 2) chưa mở.
4. Quyết định nhãn "Dữ liệu mẫu" cho bốn ảnh web (45, 46, 47, 57), hoặc chạy phiên thật và chụp lại.
5. Chốt phân bổ người nói (Trường đang nhiều nhất, ~7 phút).

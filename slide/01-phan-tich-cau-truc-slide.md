# Phân tích cấu trúc và nội dung bài trình chiếu bảo vệ đồ án

> **Cập nhật sau khi đọc báo cáo hoàn thiện `docVer2.md`:** cấu trúc chung bên dưới vẫn đúng, nhưng **số liệu và tình trạng ảnh đã cũ**. Báo cáo mới đã có đủ ảnh thật cho phần AI (benchmark, đường cong loss, đợt không khí lạnh), U-Net và Swin U-Net đã chạy 3 seed (tỉ số 0,542, không còn 0,545), kiểm thử 496 ca ngày 16/12/2026. Xem [02-noi-dung-slide.md](02-noi-dung-slide.md) làm bản chuẩn, các mục 4, 5 và phần "một seed" trong file này không còn áp dụng.

**Đề tài:** Xây dựng ứng dụng Digital Twin dự báo thời tiết và mô phỏng kịch bản bằng học sâu (WeatherTwin AI)
**Trạng thái tài liệu:** bản nháp để duyệt, chưa dựng slide. Mọi số liệu lấy từ `design-note/report/`. Chỗ nào chưa chắc tôi ghi rõ "cần xác nhận".

---

## 0. Cần bạn quyết trước (ảnh hưởng toàn bộ cấu trúc)

| # | Câu hỏi | Tôi đang giả định | Vì sao quan trọng |
|---|---|---|---|
| 1 | Thời lượng bảo vệ | 15–20 phút, khoảng 18–19 slide chính + slide dự phòng | Quyết định phải cắt bao nhiêu. Có bảng cắt ở mục 6 |
| 2 | Có trình bày demo trực tiếp không | Không, chỉ ảnh chụp | Nếu có demo thì bớt ảnh ở phần ứng dụng |
| 3 | Ai nói phần nào | Chưa phân | Báo cáo chia 3 mảng (máy chủ / giao diện / AI-dữ liệu), slide nên ghi rõ để hội đồng hỏi đúng người |
| 4 | Ảnh dùng dữ liệu mẫu có được đưa lên slide không | Được, nhưng gắn nhãn "dữ liệu mẫu" | Xem mục 4, có 4 ảnh web chụp từ API mẫu |

---

## 1. Nguyên tắc dựng slide (hướng học thuật, chỉ show cái đã làm được)

1. **Một slide, một thông điệp.** Tiêu đề là câu khẳng định kết quả ("U-Net đạt tỉ số RMSE 0,545 so với persistence"), không để tiêu đề chỉ là nhãn ("Kết quả").
2. **Chỉ trình bày thứ có bằng chứng trong báo cáo.** Mỗi slide kết quả phải chỉ được về một bảng/hình/mục của báo cáo. Không có bằng chứng thì không lên slide chính.
3. **Ghi rõ phạm vi của từng con số.** Tập validation hay test, một seed hay nhiều seed, dữ liệu thật hay mẫu. Báo cáo của bạn đã làm tốt việc này, slide phải giữ đúng như vậy, đừng làm gọn đến mức mất giới hạn.
4. **Ảnh thật trước, sơ đồ sau, chữ ít nhất.** Slide ứng dụng dùng ảnh chụp giao diện. Slide mô hình dùng biểu đồ/bảng số. Chữ chỉ là chú thích.
5. **Mỗi slide có nguồn nhỏ ở chân:** "Báo cáo, Bảng 3.5" hoặc "Hình 4.3". Hội thoại phản biện sẽ dễ tra ngược.
6. **Không nhắc đến thứ chưa làm** trong phần nội dung chính. Những thứ đó chỉ xuất hiện một lần, ở slide Hạn chế, đúng như báo cáo viết.

---

## 2. Điều chỉnh bắt buộc so với đề cương ban đầu

File `Mô tả dự án.md` (đề cương đầu tiên) mô tả khác với những gì đã làm. **Slide phải theo báo cáo, không theo đề cương.** Nếu hội thoại hỏi "đề cương nói A sao làm B", bạn cần có sẵn câu trả lời.

| Đề cương ban đầu | Thực tế trong báo cáo | Xử lý trên slide |
|---|---|---|
| Web dùng Vue 3 | Web dùng **React 18 + Vite** | Ghi React |
| Transformer đa mô thức học từ **ảnh vệ tinh** | Học sâu trên **lưới ERA5** (U-Net, Attention U-Net, Swin U-Net, ConvLSTM); không dùng ảnh vệ tinh | Không nhắc ảnh vệ tinh, không gọi là "đa mô thức" |
| Thu dữ liệu **trạm IoT qua MQTT** | Chưa làm (báo cáo mục 4.3 nói rõ) | Chỉ nêu ở hướng phát triển |
| Dự báo 10 ngày, bản đồ dự báo 24 giờ do AI sinh | Dự báo thường lấy từ **Open-Meteo**; AI chỉ phục vụ **mô phỏng what-if** | Nói rõ phân vai: dự báo = Open-Meteo, AI = mô phỏng kịch bản |
| Vòng phản hồi tự điều chỉnh trọng số | Chưa có; chỉ đánh giá theo phiên/đợt | Không nhắc, hoặc nêu ở hướng phát triển |
| Chatbot điều khiển mô phỏng | Có, nhưng LLM chỉ chọn công cụ và tham số, **chỉ chạy sau khi người dùng xác nhận** | Giữ đúng ràng buộc này |

---

## 3. Bản kiểm kê: cái gì đã làm, bằng chứng mạnh đến đâu

Cột cuối quyết định chỗ đặt trên slide.

| Hạng mục | Mức hoàn thành | Bằng chứng | Chỗ đặt |
|---|---|---|---|
| Kiến trúc microservice, gateway, JWT | Đã làm | Bảng 1.3, 4.1; Hình 1.5 | Chính |
| Phân tích thiết kế (use case, lớp, hoạt động, tuần tự) | Đã làm; 14 use case (Bảng 2.2–2.15) | Chương 2; `imgs/UC-tong-quat.jpg`, `bieu-do-lop-*.jpg` | Chính (1 slide) + dự phòng |
| Tiền xử lý ERA5 2018–2024, lưới 141×161, 0,25° | Đã làm | Bảng 3.1, 3.2 | Chính |
| Huấn luyện 4 mô hình | Đã làm; U-Net và Swin chỉ 1 seed | Bảng 3.5 | Chính |
| U-Net chọn triển khai, tỉ số 0,545 so persistence (validation 2022) | Đã làm | Bảng 3.5 | Chính |
| RMSE nhiệt độ trên tập test (U-Net 1,417 / 1,851 / 2,419 / 3,202 °C ở 24/48/72/168 h, persistence 2,107 / 2,903 / 3,328 / 3,957) | **Có số trong văn bản, thiếu file nguồn trên máy** | Báo cáo trích `benchmark_all/report/results.md`, báo cáo ghi file này chưa có trong máy biên soạn | Chính, nhưng cần xác minh (mục 5) |
| Kiểm chứng SHOCK/SUSTAINED (+2 °C Hà Nội) | Đã làm, **một lần chạy** | Mục 3.8.2 | Chính, nói rõ "minh họa phản ứng, không phải độ chính xác" |
| Hiệu chỉnh tham số nội suy tối ưu (OI) | Đã làm | Bảng 3.10 | Dự phòng |
| Đợt không khí lạnh có thật (3 đợt) | Đã làm, **3 đợt cùng mùa** | Bảng 3.12, 3.13 | Chính |
| Cập nhật dự báo theo dữ liệu hiện tại | Đã làm, **không vượt đường cơ sở** | Mục 3.8.3 | Chỉ dự phòng. Kết quả âm, nhưng hội thoại có thể hỏi |
| Trợ lý Qwen2.5-3B tinh chỉnh QLoRA | Đã làm, bộ đo **do AI sinh, tự đo** | Bảng 3.14 | Chính (nửa slide), kèm giới hạn |
| Ứng dụng web: bản đồ, dự báo, cảnh báo, mô phỏng, dữ liệu, quản trị | Đã làm | Chương 4; ảnh ở mục 4 | Chính |
| App Flutter: tài khoản, bản đồ, dự báo, cảnh báo, thông báo, trợ lý | Đã làm; mô phỏng chỉ theo tỉnh | Bảng 4.2 | Chính |
| 429 kiểm thử backend (JUnit), 38 ai-engine, 29 ai-training | Số ghi nhận ngày 10/12/2026, **chưa chạy lại** | Bảng 4.4 | Chính (1 dòng), ghi ngày |
| Kiểm thử chức năng đầu-cuối trên giao diện | **Chưa có kết quả** | Bảng 4.5, 4.6 | Không đưa kết quả. Nêu là hạn chế |
| Đo tải, độ trễ, thời gian suy luận cả hệ thống | **Chưa có** | Mục 4.4.4 | Chỉ nêu là hạn chế. Có riêng: một bước U-Net 0,0058 s, GPU đỉnh 908 MB |
| Thông báo đẩy trên app | Backend có, app chưa hoàn thiện | Bảng 4.2 | Không đưa lên slide chính |
| IoT/MQTT, mô phỏng 3D, vận hành chính thức | Chưa làm | Mục 4.3 | Hướng phát triển |

---

## 4. Kho ảnh: ảnh nào dùng được, ảnh nào không

### 4.1. Dùng được ngay (ảnh chụp giao diện thật, đã có trong thư mục)

Đường dẫn gốc: `design-note/report/3.12-Chuong-4-Phat-trien-ung-dung/hinh-anh/`

| Ảnh | Nội dung | Slide |
|---|---|---|
| `hinh-39.png` | Bản đồ thời tiết web (lớp nhiệt độ, cảnh báo, Hà Nội, thanh thời gian) | 12 |
| `hinh-40-ban-do-thoi-tiet-app.png` | Bản đồ trên app | 12 |
| `hinh-43-canh-bao-app.png` | Danh sách cảnh báo trên app | 12 |
| `hinh-41.png`, `hinh-42-du-bao-app.png` | Dự báo theo vị trí, web và app | 13 |
| `hinh-44.png` | Thiết lập kịch bản mô phỏng trên web | 14 |
| `mo-phong-chinh-thong-so-app.png`, `mo-phong-ket-qua-app.png` | Mô phỏng trên app | 14 |
| `hinh-49.png`, `hinh-50.png`, `hinh-51.png` | Nguồn dữ liệu, trạng thái mô hình/AI engine, quản lý người dùng | 16 |
| `hinh-52.png`, `hinh-53-de-xuat-mo-phong-app.png` | Trợ lý trên web, đề xuất mô phỏng trên app | 16 |
| `hinh-35.png`, `hinh-36…`, `hinh-37…`, `hinh-38…` | Tài khoản, hồ sơ, tùy chọn | Dự phòng |
| `hinh-48-tac-vu-xuat-excel-app.png`, `hinh-54…`, `hinh-55…` | Xuất Excel, thông báo | Dự phòng |

Tôi mới xem trực tiếp `hinh-39.png` và `hinh-45`. Các ảnh còn lại tôi dựa theo chú thích trong báo cáo, chưa mở từng ảnh để kiểm chất lượng. Cần kiểm trước khi dựng.

### 4.2. Dùng được nhưng PHẢI gắn nhãn "dữ liệu mẫu"

Theo `ghi-chu-anh-web-du-lieu-mau.md`, bốn ảnh này chụp từ giao diện thật nhưng dữ liệu là **phản hồi API mẫu**, không phải kết quả chạy thực:

- `hinh-45-ban-do-ket-qua-mo-phong-web.png`: bản đồ kết quả mô phỏng (Hà Nội +2 °C, U-Net 1.0.0)
- `hinh-46-so-sanh-chuoi-mo-phong-web.png`: biểu đồ so sánh chuỗi
- `hinh-47-tra-cuu-du-lieu-web.png`: tra cứu dữ liệu
- `hinh-57-danh-gia-mo-phong-web.png`: bảng đánh giá sai số

Đề xuất: ghi góc ảnh "Giao diện minh họa, dữ liệu mẫu". Tốt hơn: **chạy lại một phiên thật rồi chụp lại** (xem mục 5), để bỏ nhãn này.

### 4.3. KHÔNG dùng

| Ảnh | Lý do |
|---|---|
| `3.11-…/anh/3.4.png` đến `3.8.png` | Sinh từ dữ liệu giả lập (file `HUONG-DAN.txt` ghi: "KHÔNG phải ERA5, đầu ra mạng hoặc log huấn luyện thật"), báo cáo cũng cấm dùng. Đưa lên slide bảo vệ là rủi ro nghiêm trọng |
| `imgs/final.jpg` | Biểu đồ lớp tổng thể quá dày (hơn 40 lớp, 1107×2668), không đọc được trên slide. Chỉ dùng bản chia nhỏ `bieu-do-lop-1/2/3.jpg` ở phần dự phòng |

### 4.4. Sơ đồ có nội dung nhưng chưa có ảnh, phải vẽ

| Hình trong báo cáo | Trạng thái | Việc cần làm |
|---|---|---|
| Hình 1.5 Kiến trúc tổng thể | Mới là mã Mermaid trong `3-kien-truc-ung-dung.md` | Render hoặc vẽ lại đẹp (khuyên: vẽ trong Canva cho đồng bộ phong cách) |
| Hình 4.1 Sơ đồ triển khai | Có `hinh-34-to-chuc-trien-khai.puml` | Render PlantUML ra ảnh |
| Hình 4.8 Luồng tích hợp mô hình | Có `hinh-56-luong-xu-ly-mo-phong.puml` | Render PlantUML ra ảnh |
| Hình 3.1, 3.2, 3.3 (quy trình, miền ERA5, kiến trúc U-Net) | Đã có bản PNG/SVG sơ đồ trong `3.11-…/anh/3.1–3.3` (ba hình đầu là sơ đồ/bản đồ, không phải dữ liệu giả) | Dùng được, nên vẽ lại cho thống nhất màu |
| Use case tổng quát, lớp (3 phần) | Có `imgs/UC-tong-quat.jpg`, `bieu-do-lop-1/2/3.jpg` | Kiểm độ rõ chữ khi phóng |

---

## 5. Việc phải làm để có ảnh và số liệu "thật" cho phần AI

Phần AI là phần học thuật nhất nhưng đang thiếu ảnh thật nhất. Đây là điểm yếu lớn nhất của bài trình chiếu hiện tại.

| Cần | Lấy ở đâu | Tình trạng |
|---|---|---|
| Biểu đồ RMSE từng biến theo hạn dự báo (6 hình), ACC, chi phí–chất lượng | `Back_End/ai-engine/artifacts/benchmark_all/report/` (`rmse_temp.png`, `rmse_humidity.png`, `rmse_precipitation.png`, `rmse_pressure.png`, `rmse_windSpeed.png`, `rmse_cloudCover.png`, `acc_t2m.png`, `cost_vs_skill.png`, `results.md`, `results.json`) | Báo cáo ghi các file này **chưa có trên máy biên soạn**. Chưa kiểm trên máy khác. Nếu mất thì phải chạy lại benchmark |
| Ảnh ERA5 / dự đoán / sai số cạnh nhau (Hình 3.4–3.7) | Cần sinh từ checkpoint thật | Chưa có. Ảnh hiện có là giả lập (không dùng) |
| Đường cong loss (Hình 3.8) | `history.json` của lần huấn luyện | Chưa có log thật |
| Tương quan sai số, kiểm chứng chéo OI (Hình 3.17, 3.18) | `ai-engine/artifacts/calibration_in/calibration/correlation.png`, `cv.png` | Chưa có trên máy biên soạn |
| Ảnh mô phỏng đợt không khí lạnh (Hình 3.19–3.22) | Chạy lại một phiên trên trang Mô phỏng, tab "Đợt thời tiết có thật" rồi chụp | Chưa chụp |
| Ảnh kết quả đánh giá thật thay cho bốn ảnh dữ liệu mẫu | Chạy một phiên thật rồi chụp | Chưa làm |

**Đề xuất thứ tự:** (1) tìm lại thư mục `benchmark_all` và `calibration_in`; (2) chạy một phiên mô phỏng thật, chụp 6 ảnh; (3) nếu không có (1) thì slide kết quả mô hình chỉ dùng bảng số và tôi sẽ vẽ biểu đồ từ bảng, ghi rõ nguồn số liệu.

---

## 6. Cấu trúc đề xuất: 19 slide chính

Chia theo mạch học thuật: bài toán → cơ sở → thiết kế → mô hình (đóng góp chính) → ứng dụng → đánh giá → hạn chế. Tỉ trọng nghiêng về phần mô hình (slide 7–11), vì đó là phần có giá trị nghiên cứu.

### Phần A. Đặt vấn đề (3 slide, khoảng 2 phút)

**1. Trang bìa.** Tên đề tài, tên thành viên, giảng viên hướng dẫn, đơn vị. Không ảnh minh họa phức tạp, có thể dùng một ảnh bản đồ Việt Nam từ `hinh-45` làm nền mờ.

**2. Bài toán.** Thông điệp: *người dùng cần dự báo gắn vị trí và thời gian; nhà nghiên cứu cần thử kịch bản và truy vết kết quả.* Hai cột: người dùng phổ thông / nhà nghiên cứu. Nguồn: Phần mở đầu mục 1–2. Ảnh: không cần, hoặc hai biểu tượng.

**3. Mục tiêu và phạm vi.** Thông điệp: *làm gì và không làm gì.* Bên trái 5 mục tiêu cụ thể (mục 3.2 phần mở đầu), bên phải khung "Ngoài phạm vi": IoT/MQTT, mô phỏng 3D, vận hành chính thức. Nói rõ ngay: *dự báo lấy từ Open-Meteo, AI phục vụ mô phỏng giả định, không thay bản tin chính thức.* Đây là điểm chặn trước nhiều câu hỏi phản biện.

### Phần B. Cơ sở và thiết kế (3 slide, khoảng 3 phút)

**4. Digital Twin: hệ thống đang ở mức nào.** Thông điệp: *WeatherTwin AI là bản số có cập nhật theo chu kỳ và mô phỏng kịch bản, chưa đồng bộ hai chiều.* Bảng 1.1 (mô hình số / bóng số / bản sao số) và Bảng 1.2 rút gọn. Việc tự nhận mức độ trung thực là điểm cộng với hội đồng học thuật.

**5. Kiến trúc hệ thống.** Thông điệp: *web và app dùng chung một cổng API; AI tách riêng khỏi backend.* Hình 1.5 hoặc 4.1 (vẽ lại). Chú thích 10 thành phần rút xuống 5 nhóm: giao diện, gateway/xác thực, dịch vụ nghiệp vụ (service1, service2, simulation, chatbot), lưu trữ (MongoDB, Hazelcast), AI engine (FastAPI, PyTorch). Ảnh: sơ đồ cần vẽ (mục 4.4).

**6. Phân tích thiết kế.** Thông điệp: *một tác nhân "Người dùng" với bốn vai trò (khách, người dùng có tài khoản, nhà nghiên cứu, quản trị viên), 14 use case.* Hình 2.1 `UC-tong-quat.jpg`. Bên cạnh: danh sách use case gom theo nhóm (Bảng 2.2–2.15). Biểu đồ lớp, hoạt động, tuần tự để ở dự phòng.

### Phần C. Mô hình AI (5 slide, khoảng 6 phút, phần nặng nhất)

**7. Dữ liệu ERA5.** Thông điệp: *bốn mô hình dùng chung một kho ERA5 2018–2024, chia theo thời gian.* Hình 3.2 (miền 0–35°B, 90–130°Đ, lưới 141×161). Bảng nhỏ: 7 biến bề mặt (Bảng 3.1) và chia train 2018–2021 / validation 2022 / test 2023–2024 (Bảng 3.2). Ghi: 20 kênh vào, 7 kênh ra.

**8. Bài toán mô phỏng và bốn kiến trúc.** Thông điệp: *mạng học phần thay đổi sau 6 giờ, chạy lặp 12 bước để ra 72 giờ.* Trái: Hình 3.1 (quy trình) rút gọn thành sơ đồ hai trạng thái → trạng thái kế. Phải: bảng bốn mô hình với số tham số (U-Net 2.090.929; Swin U-Net 1.248.413; Attention U-Net 2.337.473; ConvLSTM 950.353) và một dòng đặc trưng mỗi mô hình. Hình 3.3 kiến trúc U-Net nằm ở dự phòng.

**9. Kết quả so sánh mô hình.** Thông điệp: *U-Net đạt tỉ số RMSE thấp nhất, 0,545 so với persistence trên validation 2022.* Bảng 3.5 làm trung tâm, kèm cột "số seed". Cạnh đó 1 biểu đồ RMSE nhiệt độ theo hạn (Hình 3.9) nếu có file thật; nếu không, vẽ từ số: U-Net 1,417 / 1,851 / 2,419 / 3,202 °C so với persistence 2,107 / 2,903 / 3,328 / 3,957 °C. **Dòng bắt buộc ở chân slide:** "U-Net và Swin U-Net mới huấn luyện 1 seed; chênh lệch chưa đủ kết luận có ý nghĩa thống kê. Ở hạn 168 giờ nhiều mô hình kém khí hậu trung bình." Chi phí: 0,0058 s/bước, GPU đỉnh 908 MB.

**10. Kiểm chứng kịch bản what-if.** Thông điệp: *mô hình phản ứng nhất quán khi áp can thiệp, nhưng đây chưa phải bằng chứng độ chính xác khí tượng.* Bảng nhỏ: không điều chỉnh → trùng baseline; SHOCK +1,04 / +0,45 / +0,31 / +0,14 °C tại 6/24/48/72 giờ; SUSTAINED giữ +2,00 °C; tỉ lệ kịch bản +2 so với +1 xấp xỉ 2. Ghi rõ "một lần chạy". Ảnh: Hình 4.8 là luồng xử lý, hoặc `hinh-45` (nhãn dữ liệu mẫu). Tốt nhất chụp lại phiên thật.

**11. Mô phỏng đợt không khí lạnh có thật.** Thông điệp: *dùng diễn biến thực làm nền, đổi độ mạnh khối khí lạnh, đo lại bằng dữ liệu thực.* Bảng 3.12 rút gọn (ERA5 14,0 / 16,4 / 14,4 °C; dựng từ bản đồ ERA5 18,2 / 17,7 / 15,0 °C). RMSE theo tỉnh ngày 1–3: 0,9 / 2,4 / 3,4 °C. Kịch bản mạnh hơn 50%: số tỉnh rét hại tăng (ví dụ ngày 25/11: 2 → 5). **Giới hạn đi kèm:** chỉ 3 đợt cùng mùa, bản tái hiện cho 0 tỉnh rét hại trong cả 6 ngày trong khi thực tế 0–2 tỉnh, sau khoảng 60 giờ kết quả nhiễu. Ảnh: Hình 3.19–3.22 cần chụp lại (mục 5).

### Phần D. Ứng dụng (5 slide, khoảng 5 phút, chủ yếu ảnh)

**12. Bản đồ và cảnh báo.** Thông điệp: *bản đồ sáu lớp dữ liệu, ranh giới 34 tỉnh, cảnh báo theo khu vực.* `hinh-39` (web) lớn bên trái; `hinh-40` và `hinh-43` (app) bên phải. Ghi nguồn dữ liệu: Open-Meteo, GDACS.

**13. Dự báo theo vị trí.** Thông điệp: *dự báo theo giờ và ngày tại địa điểm chọn, trên cả web và app.* `hinh-41` và `hinh-42`. Một dòng: dự báo từ Open-Meteo, không phải do AI sinh.

**14. Mô phỏng what-if trên ứng dụng.** Thông điệp: *chọn vùng, chỉnh tham số, chạy, xem chênh lệch so với dự báo gốc.* Web: `hinh-44` (thiết lập) và `hinh-45` (kết quả, nhãn dữ liệu mẫu hoặc ảnh chụp lại). App: `mo-phong-chinh-thong-so-app`, `mo-phong-ket-qua-app`. Nói rõ phạm vi: app chỉ mô phỏng theo tỉnh, web đầy đủ.

**15. Tích hợp mô hình vào hệ thống.** Thông điệp: *mô phỏng chạy bất đồng bộ, backend không giữ kết nối trực tiếp tới AI engine.* Hình 4.8 (render từ `hinh-56-luong-xu-ly-mo-phong.puml`): kiểm tra quyền → kiểm tra mô hình → tạo phiên → tác vụ nền → AI engine → lưu kết quả. Bốn trạng thái phiên: chờ / đang chạy / hoàn thành / thất bại. Nhánh từ chối khi thiếu mô hình (409).

**16. Dữ liệu, quản trị và trợ lý.** Thông điệp: *truy vết nguồn dữ liệu và phiên bản mô hình; trợ lý chỉ chạy mô phỏng sau khi người dùng xác nhận.* Lưới 3 ảnh: `hinh-49` (nguồn dữ liệu), `hinh-50` (trạng thái mô hình/AI engine), `hinh-52` (trợ lý). Văn bản: Qwen2.5-3B tinh chỉnh QLoRA, 181/200 (91%) trên bộ đo tổng hợp so với 110/200 (55%) của mô hình gốc; **ghi rõ bộ đo do AI sinh, chưa có người độc lập gán nhãn**.

### Phần E. Đánh giá và kết luận (3 slide, khoảng 3 phút)

**17. Kiểm thử và mức độ hoàn thành.** Thông điệp: *kiểm thử tự động có kết quả, kiểm thử đầu-cuối còn thiếu.* Bảng 4.4 (429 kiểm thử backend, ngày 10/12/2026: gateway 13, authen 35, hazelcast 10, service1 181, service2 108, simulation 30, chatbot 52) và 38 + 29 kiểm thử pytest. Ghi thẳng: "kết quả lịch sử, cần chạy lại trên phiên bản hiện tại". Bên phải: ma trận web/app theo Bảng 4.2 (đã có / một phần / chưa có).

**18. Kết luận, hạn chế, hướng phát triển.** Ba cột:
- *Kết quả:* hệ thống 4 thành phần chạy được; 4 mô hình huấn luyện, U-Net triển khai; 3 đợt không khí lạnh được khảo sát.
- *Hạn chế (tự nêu):* hai mô hình 1 seed; 3 đợt cùng mùa; chưa dùng số đo trạm; bộ đo trợ lý tự sinh; app chưa có giao diện mô phỏng đầy đủ; chưa đo tải.
- *Hướng phát triển:* quan trắc độc lập, trạm IoT, kiểm thử đầu-cuối, phục hồi tác vụ, thông báo đẩy.

**19. Cảm ơn và hỏi đáp.** Giữ trang trống, thêm mã QR nếu có sản phẩm trực tuyến (chưa có thông tin, bỏ qua nếu không).

### Slide dự phòng (để trả lời phản biện, không trình bày)

| Mã | Nội dung | Phục vụ câu hỏi |
|---|---|---|
| B1 | Biểu đồ lớp (3 hình `bieu-do-lop-1/2/3`) | "Mô hình dữ liệu thế nào?" |
| B2 | Biểu đồ hoạt động và tuần tự (Hình 2.3–2.10, từ `imgs/3-xx`, `4-xx`) | "Luồng xử lý chi tiết?" |
| B3 | Hình 3.3 U-Net và mô tả Attention/Swin/ConvLSTM | "Vì sao chọn các kiến trúc này?" |
| B4 | Bảng 3.3 thiết lập huấn luyện; Bảng 3.4 chỉ số MAE/RMSE/ACC | "Huấn luyện thế nào, đo bằng gì?" |
| B5 | Bảng 3.6–3.9 (RMSE đủ biến, ACC, CSI mưa, chi phí) | "Số liệu các biến khác?" (cần có file benchmark) |
| B6 | Bảng 3.10 và Hình 3.17–3.18 (hiệu chỉnh OI) | "Phần đồng hóa dữ liệu làm gì?" |
| B7 | Thí nghiệm cập nhật dự báo (mục 3.8.3): U-Net giảm MAE 10–16% hạn 1–6 giờ nhưng **không vượt** công thức làm nhạt dần độ lệch | "AI có thực sự cải thiện không?" Phải trả lời thẳng: chưa chứng minh |
| B8 | Bảng 3.14 đầy đủ, khoảng tin cậy Wilson 95% (86–94% và 67–97%) | "Đánh giá trợ lý có tin cậy không?" |
| B9 | Ảnh tài khoản, hồ sơ, thông báo, xuất Excel | Chức năng phụ |
| B10 | Bảng phân công ba mảng | "Ai làm gì?" |

### Bảng cắt khi thời lượng ngắn

| Thời lượng | Giữ | Gộp/cắt |
|---|---|---|
| 20 phút | Cả 19 slide | Không |
| 15 phút | 15 slide | Gộp 12+13 (bản đồ và dự báo), bỏ 16 (đưa sang dự phòng), gộp 2+3 |
| 10 phút | 11 slide | Giữ 1, 3, 5, 7, 9, 10, 11, 14, 15, 17, 18; còn lại dự phòng |

---

## 7. Phân bổ thời lượng và trọng tâm

| Phần | Slide | Phút (20 phút) | Tỉ trọng |
|---|---|---|---|
| A. Đặt vấn đề | 1–3 | 2 | 10% |
| B. Cơ sở và thiết kế | 4–6 | 3 | 15% |
| C. Mô hình AI | 7–11 | 7 | 35% |
| D. Ứng dụng | 12–16 | 5 | 25% |
| E. Đánh giá, kết luận | 17–19 | 3 | 15% |

Vì sao nghiêng về phần C: đề tài ghi "mô phỏng bằng học sâu", hội đồng sẽ chấm trọng tâm ở đó. Phần ứng dụng dài nhưng nên chiếu nhanh, ảnh nói thay lời.

---

## 8. Câu hỏi phản biện nhiều khả năng bị hỏi (và câu trả lời có căn cứ trong báo cáo)

| Câu hỏi | Trả lời dựa trên báo cáo |
|---|---|
| AI của em có dự báo thời tiết không? | Không. Dự báo thường lấy từ Open-Meteo. AI dùng cho mô phỏng giả định (what-if). |
| U-Net hơn các mô hình khác bao nhiêu, có ý nghĩa thống kê không? | Tỉ số 0,545 so với 0,561 (Swin), 0,570 (Attention), 0,617 (ConvLSTM). U-Net và Swin chỉ 1 seed nên chưa kết luận có ý nghĩa thống kê. |
| Sao hạn 168 giờ lại tệ? | RMSE nhiều mô hình lớn hơn khí hậu trung bình ở hạn đó; sai số tích lũy khi chạy nhiều bước. Đã ghi là hạn chế. |
| Kết quả what-if có đúng về khí tượng không? | Chưa chứng minh. SHOCK/SUSTAINED chỉ kiểm tra phản ứng nhất quán, không phải độ chính xác. |
| Đánh giá bằng số đo trạm chưa? | Chưa. Đối chiếu dùng Open-Meteo Archive và ERA5, không phải số đo trạm. |
| Vì sao chỉ 3 đợt không khí lạnh? | Dữ liệu 04/10–09/12/2026, chọn theo mức giảm nhiệt 15 tỉnh miền Bắc trong 48 giờ. Số đợt ít, cùng mùa. Ghi là hạn chế. |
| Chatbot đánh giá thế nào? | Bộ 200 câu do AI sinh, tác giả tự đo, chưa có người độc lập duyệt nhãn. 91% là kết quả trên bộ tổng hợp, không phải câu hỏi thực. |
| Ảnh mô phỏng trên slide có phải kết quả thật không? | (Phụ thuộc quyết định ở mục 0 và 5) Nếu dùng ảnh dữ liệu mẫu thì nói rõ là minh họa giao diện. |
| Đề cương nói Transformer, ảnh vệ tinh, Vue 3, IoT; sao khác? | Xem mục 2. Cần chuẩn bị lý do chuyển hướng (ví dụ dữ liệu ERA5 sẵn có, độ phủ lưới đồng nhất). **Lý do thật cần bạn xác nhận, báo cáo không giải thích điều này.** |

---

## 9. Quy ước thiết kế (đề xuất, chờ bạn duyệt)

- **Khổ:** 16:9, 1920×1080 (cùng khổ với thiết kế DATN đã tạo trên Canva).
- **Bảng màu:** nền navy `#0f2a4a`, nhấn xanh `#38bdf8` (đã dùng ở slide Hello), chữ trắng/xám nhạt. Giao diện web của bạn có nền tối nên ảnh chụp hòa hợp. Slide có nhiều bảng số nên đổi sang nền sáng để dễ đọc khi chiếu.
- **Font:** một họ sans-serif cho cả bài, tiêu đề 40–48 pt, nội dung không dưới 24 pt, chú thích nguồn 16–18 pt. Bảng tối đa 5 dòng × 4 cột trên slide chính.
- **Màu theo mô hình:** mỗi mô hình một màu cố định xuyên suốt biểu đồ (U-Net xanh dương, Attention cam, Swin xanh lá, ConvLSTM tím); đường persistence và climatology màu xám nét đứt.
- **Chân slide:** số slide + nguồn "Báo cáo, Bảng/Hình …".
- **Nhãn:** dải nhỏ "Dữ liệu mẫu" cho ảnh trong mục 4.2; dải "Một lần chạy" cho slide 10.
- **Trích dẫn:** dùng số trích dẫn như báo cáo ([3] ERA5, [5] U-Net,...). Cần tôi đọc `3.14-Tai-lieu-tham-khao` để chép đúng khi dựng slide.

---

## 10. Bước tiếp theo đề xuất

1. Bạn đọc file này, trả lời bốn câu ở mục 0 và các điểm bạn muốn đổi.
2. Tìm lại `benchmark_all` và `calibration_in` (mục 5), hoặc cho tôi biết chúng nằm ở đâu để tôi đọc số thật.
3. Chạy một phiên mô phỏng thật và chụp lại ảnh (hoặc xác nhận chấp nhận ảnh dữ liệu mẫu có nhãn).
4. Sau khi chốt, tôi tạo file kịch bản chi tiết từng slide (nội dung chữ chính xác, ghi chú người nói), rồi dựng trên Canva (thiết kế "DATN" đã kết nối).

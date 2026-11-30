# Digital Twin Weather — Tài liệu BA Tổng hợp duy nhất

> **Trạng thái**: 📝 **DRAFT** — phiên bản 1.0
> **Phiên bản**: 1.0-draft · **Ngày**: 2026-08-20
> **Nguồn tổng hợp**:
> - Đặc tả chức năng chi tiết — Ứng dụng Web Digital Twin – Dự báo & Mô phỏng thời tiết theo thời gian thực bằng AI đa mô thức.
> **Quy ước**: ID artifact: `OBJ-`, `FR-`, `NFR-`, `RULE-`, `DEC-`, `OPEN-`, `M-` (Module). Ngôn ngữ mặc định: Tiếng Việt.

---

## Mục lục

1. [Tầm nhìn & Mục tiêu](#1-tầm-nhìn--mục-tiêu)
2. [Thị trường & Định vị](#2-thị-trường--định-vị)
3. [Actor & Đề xuất giá trị](#3-actor--đề-xuất-giá-trị)
4. [Phạm vi sản phẩm](#4-phạm-vi-sản-phẩm)
5. [Kiến trúc nền tảng & Tech Stack](#5-kiến-trúc-nền-tảng--tech-stack)
6. [Modules & Phân bố trách nhiệm](#6-modules--phân-bố-trách-nhiệm)
7. [Feature areas chi tiết](#7-feature-areas-chi-tiết)
8. [Business Rules & Bảng quyết định](#8-business-rules--bảng-quyết-định)
9. [State Machines & Luồng chính](#9-state-machines--luồng-chính)
10. [Mô hình dữ liệu](#10-mô-hình-dữ-liệu)
11. [Non-Functional Requirements](#11-non-functional-requirements)
12. [Bảo mật, Quyền riêng tư & Tuân thủ](#12-bảo-mật-quyền-riêng-tư--tuân-thủ)
13. [Roadmap & Chiến lược](#13-roadmap--chiến-lược)
14. [Quyết định: đã chốt & còn mở](#14-quyết-định-đã-chốt--còn-mở)
15. [Rủi ro](#15-rủi-ro)
16. [Glossary](#16-glossary)
17. [Phụ lục A: Nguồn & trạng thái](#17-phụ-lục-a-nguồn--trạng-thái)
18. [Changelog](#18-changelog)

---

## 1. Tầm nhìn & Mục tiêu

### 1.1 Vision

Digital Twin Weather là **ứng dụng Web Digital Twin – Dự báo & Mô phỏng thời tiết theo thời gian thực bằng AI đa mô thức**, phục vụ thị trường **Việt Nam**, cho phép người dùng quan sát, dự báo và mô phỏng giả định (what-if) thời tiết trên bản đồ trực quan.

- **Cho Người dùng phổ thông**: xem bản đồ thời tiết thời gian thực toàn quốc, dự báo theo giờ/ngày tại vị trí bất kỳ, đối chiếu dữ liệu ngày trước.
- **Cho Nhà nghiên cứu khí tượng**: tạo kịch bản mô phỏng "what-if", vẽ vùng trực tiếp trên bản đồ, so sánh kết quả AI với quan trắc thực tế, tra cứu & xuất dữ liệu.
- **Cho Quản trị viên**: quản lý model AI, quản lý nguồn dữ liệu khí tượng, quản lý vai trò người dùng, theo dõi lịch sử thao tác toàn hệ thống.
- **Cho Hệ thống AI**: xử lý dữ liệu đa mô thức (bảng, văn bản, hình ảnh), dự báo & mô phỏng kịch bản thời tiết 24h.

### 1.2 Mục tiêu chiến lược (KPI)

| ID | Mục tiêu | KPI | Ghi chú |
| --- | --- | --- | --- |
| OBJ-001 | Phủ sóng toàn quốc | Số đơn vị hành chính cấp tỉnh có dữ liệu thời tiết | **34 đơn vị hành chính cấp tỉnh** (28 tỉnh, 6 thành phố — theo Nghị quyết 202/2025/QH15, hiệu lực 12/06/2025; chính quyền sau sắp xếp hoạt động từ 01/07/2025) |
| OBJ-002 | Dữ liệu thời gian thực | Tần suất cập nhật dữ liệu nguồn | **10–15 phút** (chu kỳ vệ tinh/radar) |
| OBJ-003 | Dự báo chính xác | Sai số MAE/RMSE mô hình AI | Cần đo lường qua M3.5 |
| OBJ-004 | Trải nghiệm người dùng | Thời gian tải bản đồ | ≤ 3 giây |
| OBJ-005 | Mô phỏng what-if | Thời gian xử lý mô phỏng AI | Cần thống nhất với đội AI |

### 1.3 Chỉ số vận hành (OPS)

| ID | Chỉ số | Mục tiêu |
| --- | --- | --- |
| OPS-001 | Tần suất đồng bộ dữ liệu thời tiết tới client | **1–5 phút** (hoặc theo push event) |
| OPS-002 | Thời gian load/chuyển lớp bản đồ | ≤ 2 giây |
| OPS-003 | Thời gian chạy mô phỏng AI (24h) | Cần benchmark |
| OPS-004 | Thời gian xuất Excel | ≤ 10 giây (đồng bộ), async cho dữ liệu lớn |
| OPS-005 | Uptime hệ thống | ≥ 99% |

---

## 2. Thị trường & Định vị

- **Thị trường**: Việt Nam, phạm vi toàn lãnh thổ, dữ liệu khí tượng theo đơn vị hành chính & vùng khí tượng.
- **Tham khảo nguồn dữ liệu**: OpenWeather API (tạm thời), các nguồn quan trắc mặt đất, ảnh vệ tinh, mô hình khí tượng số.
- **Đối tượng phục vụ**: người dùng phổ thông (xem thời tiết), nhà nghiên cứu khí tượng (mô phỏng/phân tích), quản trị viên hệ thống.

### Positioning statement

> "Ứng dụng Web Digital Twin cho phép mọi người dùng Việt Nam quan sát thời tiết thời gian thực trên bản đồ trực quan, tra cứu dự báo theo vị trí, và cung cấp cho nhà nghiên cứu khí tượng khả năng mô phỏng giả định (what-if) bằng AI đa mô thức — phục vụ nghiên cứu, dự báo và ứng phó thiên tai."

### UVP (5)

1. **Bản đồ thời tiết thời gian thực** — heatmap, overlay, đa lớp (mây, gió, nhiệt độ, lượng mưa).
2. **Dự báo đa mức** — theo giờ (24–72h), theo ngày (7–10 ngày), đối chiếu ngày trước.
3. **Mô phỏng what-if bằng AI** — điều chỉnh tham số khí tượng, vẽ vùng trực tiếp trên bản đồ, xem diễn biến 24h.
4. **Quản lý dữ liệu khí tượng & AI** — theo dõi nguồn dữ liệu, phiên bản model AI, truy vết kết quả.
5. **Dữ liệu đa mô thức** — bảng số, văn bản bản tin, hình ảnh vệ tinh/radar.

---

## 3. Actor & Đề xuất giá trị

| Actor | Mô tả | Kênh | Kỳ vọng then chốt |
| --- | --- | --- | --- |
| **Người dùng phổ thông** | Người dùng xem thời tiết (kể cả khách chưa đăng nhập cho M1, M2) | Web responsive | Xem bản đồ thời tiết real-time; dự báo theo giờ/ngày; đối chiếu ngày trước |
| **Nhà nghiên cứu khí tượng** | Nhà nghiên cứu, cán bộ khí tượng | Web desktop-first | Mô phỏng what-if; tra cứu/xuất dữ liệu; so sánh AI vs thực tế |
| **Quản trị viên** | Admin nội bộ hệ thống | Web internal portal | Quản lý model AI; quản lý nguồn dữ liệu; quản lý vai trò; audit log |

### Ma trận quyền hạn (tóm tắt)

| Hành động | Người dùng phổ thông | Nhà nghiên cứu | Quản trị viên |
| --- | --- | --- | --- |
| Xem bản đồ thời tiết (M1.x) | ✅ | ✅ | ✅ |
| Xem dự báo theo vị trí (M2.x) | ✅ | ✅ | ✅ |
| Thiết lập/chạy mô phỏng what-if (M3.x) | — | ✅ | ✅ |
| Xem dữ liệu & model AI (M5.1–M5.4 xem) | — | ✅ | ✅ |
| Xuất dữ liệu Excel (M5.3) | — | ✅ | ✅ |
| Quản lý model AI (M5.4 quản lý) | — | — | ✅ |
| Quản lý nguồn dữ liệu (M5.5) | — | — | ✅ |
| Quản lý vai trò người dùng (M6.3) | — | — | ✅ |
| Quản lý tài khoản & cài đặt cá nhân (M6.1, M6.2, M6.4, M6.5) | ✅ | ✅ | ✅ |
| Xem lịch sử thao tác toàn hệ thống (M6.6) | Chỉ của mình | Chỉ của mình | ✅ Toàn hệ thống |

### RACI chính

| Hoạt động | R | A | C |
| --- | --- | --- | --- |
| Cập nhật dữ liệu thời tiết | Hệ thống (ETL) | Quản trị viên | Nhà nghiên cứu |
| Chạy mô phỏng what-if | Nhà nghiên cứu | Nhà nghiên cứu | — |
| Quản lý model AI | Quản trị viên | Quản trị viên | Nhà nghiên cứu |
| Quản lý nguồn dữ liệu | Quản trị viên | Quản trị viên | — |
| Quản lý vai trò | Quản trị viên | Quản trị viên | — |

---

## 4. Phạm vi sản phẩm

### 4.1 Trong phạm vi MVP — Phase 1

| Nhóm | Nội dung chính |
| --- | --- |
| **Module 1 – Trang chủ** | Bản đồ thời tiết thời gian thực toàn quốc (M1.1); Chuyển đổi lớp bản đồ (M1.2); Thu phóng theo đơn vị hành chính (M1.3); Bộ chỉ số theo vùng chọn (M1.4); Heatmap thời tiết (M1.5) |
| **Module 2 – Dự báo theo vị trí** | Xác định vị trí (GPS/thủ công) (M2.1); Tra cứu dự báo theo địa điểm (M2.2); Dự báo theo giờ (M2.3); Dự báo 7–10 ngày (M2.4); Đối chiếu dữ liệu ngày trước (M2.5) |
| **Module 3 – Mô phỏng what-if** | Thiết lập kịch bản giả định (M3.1); Phân vùng khí tượng (M3.2); Hiển thị bản đồ kết quả (M3.3); Lưu & đánh số phiên (M3.4); So sánh với quan trắc thực tế (M3.5); Vẽ vùng & điều chỉnh chỉ số trực tiếp (M3.6) |
| **Module 5 – Quản lý dữ liệu & AI** | Theo dõi dữ liệu đầu vào (M5.1); Tra cứu theo khoảng thời gian & khu vực (M5.2); Xuất Excel (M5.3); Quản lý phiên bản model AI (M5.4); Quản lý nguồn dữ liệu (M5.5) |
| **Module 6 – Quản lý người dùng** | Cập nhật thông tin tài khoản (M6.1); Cập nhật mật khẩu (M6.2); Quản lý vai trò (M6.3); Thiết lập tùy chọn cá nhân (M6.4); Cấu hình thông báo (M6.5); Lịch sử thao tác (M6.6) |

### 4.2 Tạm hoãn / Ngoài phạm vi

| Nhóm | Ghi chú |
| --- | --- |
| **Module 4 – Chatbot** | **Tạm hoãn** — chưa chốt ý tưởng nghiệp vụ. Sẽ bổ sung đặc tả khi có yêu cầu cụ thể. |

### 4.3 Ngoài phạm vi — Future

Multi-language UI đầy đủ · Mobile native app · API mở cho bên thứ ba · Mô phỏng đa vùng phức tạp (cross-region) · Tích hợp nguồn dữ liệu nước ngoài · Dự báo dài hạn (>10 ngày) · Cảnh báo thiên tai tự động qua SMS · Tích hợp IoT sensor.

### 4.4 Constraints (CN-001..010)

| ID | Ràng buộc |
| --- | --- |
| CN-001 | Phạm vi: chỉ lãnh thổ Việt Nam |
| CN-002 | Nguồn dữ liệu tạm: OpenWeather API |
| CN-003 | Múi giờ: GMT+7 (Asia/Ho_Chi_Minh) cho toàn bộ hiển thị |
| CN-004 | Dữ liệu lưu trữ ở 1 đơn vị chuẩn, quy đổi đơn vị ở tầng hiển thị |
| CN-005 | Bản đồ chỉ hiển thị 1 lớp overlay tại 1 thời điểm (không chồng nhiều lớp) |
| CN-006 | Ranh giới hành chính dùng bộ dữ liệu GeoJSON/Shapefile chuẩn theo mô hình hành chính Việt Nam mới: **34 đơn vị hành chính cấp tỉnh** và cấp xã/phường/thị trấn sau sắp xếp |
| CN-007 | Thông tin kết nối nguồn dữ liệu (API key) không hiển thị plain text |
| CN-008 | Phiên mô phỏng bất biến (immutable) sau khi hoàn tất |
| CN-009 | Audit log bất biến — không cho sửa/xóa qua giao diện nghiệp vụ |
| CN-010 | Không sử dụng cấu hình cũ 63 tỉnh/thành cho bản đồ, tìm kiếm, dashboard, export hoặc bộ lọc dữ liệu |

### 4.5 Assumptions (AS-001..006)

| ID | Giả định |
| --- | --- |
| AS-001 | OpenWeather API cung cấp đủ dữ liệu cho phạm vi toàn quốc Việt Nam |
| AS-002 | Dịch vụ AI mô phỏng có thể xử lý kịch bản 24h trong thời gian chấp nhận được |
| AS-003 | Có bộ dữ liệu ranh giới hành chính chuẩn và cập nhật theo Nghị quyết 202/2025/QH15 và các nghị quyết sắp xếp đơn vị hành chính cấp xã liên quan |
| AS-004 | Có bộ dữ liệu ranh giới vùng khí tượng do đội chuyên môn cung cấp |
| AS-005 | Người dùng có thiết bị với trình duyệt hiện đại (Chrome/Edge/Firefox) |
| AS-006 | Nguồn dữ liệu quan trắc có lưu lịch sử theo vùng để đối chiếu mô phỏng |

---

## 5. Kiến trúc nền tảng & Tech Stack

> **Ghi chú**: Tech stack cụ thể cần được xác nhận và chốt với đội kỹ thuật. Dưới đây là kiến trúc logic.

### 5.1 Kiến trúc logic

```text
┌────────────────────────────────────────────────────────────────────┐
│  WEB APP (Frontend)                                                │
│  Bản đồ thời tiết · Dự báo · Mô phỏng what-if                    │
│  Quản lý dữ liệu & AI · Quản lý người dùng                       │
└──────────────────────────────┬─────────────────────────────────────┘
                               │  HTTPS / WS / SSE
                               ▼
                      API BACKEND (Server)
                      Auth · RBAC · Business Logic
                               │
              ┌────────────────┼────────────────┐
              ▼                ▼                ▼
      AI SERVICE        DATABASE          DATA PIPELINE (ETL)
      Mô phỏng          PostgreSQL        Ingestion từ
      Dự báo             + Cache          OpenWeather / Quan trắc
      What-if                             Vệ tinh / Radar
              │                ▼
              └──────► Object Storage (S3-compatible)
                       Ảnh vệ tinh/radar · Export files
```

### 5.2 Nguyên tắc kiến trúc

- **Frontend là điểm truy cập duy nhất** — người dùng tương tác qua Web App.
- **Backend dùng chung** — toàn bộ logic nghiệp vụ, auth, RBAC.
- **AI Service tách riêng** — xử lý mô phỏng what-if và dự báo bằng model AI đa mô thức.
- **Data Pipeline (ETL)** — thu thập dữ liệu từ nhiều nguồn (API, quan trắc, vệ tinh, radar), ghi log trạng thái.
- **Realtime** — WebSocket/SSE cho cập nhật bản đồ thời gian thực; polling fallback.
- **Bản đồ** — Map tiles + overlay (canvas/raster), nội suy không gian (IDW/Kriging) cho heatmap.

---

## 6. Modules & Phân bố trách nhiệm

### 6.1 Danh sách Module

| Module | Chức năng | Actor chính |
| --- | --- | --- |
| **M1 – Trang chủ (Bản đồ thời tiết)** | Bản đồ real-time, chuyển lớp, zoom hành chính, chỉ số vùng, heatmap | Tất cả người dùng |
| **M2 – Dự báo theo vị trí** | Xác định vị trí, tra cứu dự báo, theo giờ, theo ngày, đối chiếu | Tất cả người dùng |
| **M3 – Mô phỏng what-if** | Thiết lập kịch bản, phân vùng khí tượng, bản đồ kết quả, lưu phiên, so sánh, vẽ vùng | Nhà nghiên cứu, Quản trị viên |
| **M4 – Chatbot** | **Tạm hoãn** | — |
| **M5 – Quản lý dữ liệu & AI** | Theo dõi dữ liệu đầu vào, tra cứu, xuất Excel, quản lý model AI, quản lý nguồn | Quản trị viên, Nhà nghiên cứu |
| **M6 – Quản lý người dùng & cài đặt** | Tài khoản, mật khẩu, vai trò, tùy chọn cá nhân, thông báo, audit log | Tất cả (quản lý vai trò: chỉ Admin) |

---

## 7. Feature areas chi tiết

> Đây là phần lõi — mỗi module có bảng yêu cầu chính (FR + rules liên quan).

### 7.1 Module 1 — Trang chủ hệ thống (Bản đồ thời tiết thời gian thực)

| FR | Yêu cầu | Pri | Ghi chú |
| --- | --- | --- | --- |
| FR-M1-001 | Quan sát bản đồ thời tiết thời gian thực toàn quốc (M1.1) | P0 | Gọi API OpenWeather; render map tiles + overlay lớp mặc định (mây); cập nhật định kỳ (polling/WS/SSE); hiển thị timestamp "cập nhật lần cuối" |
| FR-M1-002 | Chuyển đổi lớp bản đồ thời tiết (M1.2) | P0 | 4 lớp: Mây, Gió, Nhiệt độ, Lượng mưa; chỉ 1 lớp tại 1 thời điểm; mỗi lớp có thang màu (color scale) + legend riêng; trạng thái lớp lưu session |
| FR-M1-003 | Thu phóng bản đồ theo đơn vị hành chính (M1.3) | P0 | Zoom scroll/pinch/nút; click chọn đơn vị hành chính cấp tỉnh → fit bounds; load ranh giới hành chính mới (GeoJSON) + dữ liệu thời tiết theo cấp tương ứng |
| FR-M1-004 | Hiển thị bộ chỉ số thời tiết theo vùng được chọn (M1.4) | P0 | Click vùng → panel/popup 7 chỉ số: nhiệt độ, độ ẩm, ánh sáng (bức xạ/UV), áp suất, tốc độ gió, hướng gió, lượng mưa; kèm đơn vị đo + timestamp |
| FR-M1-005 | Biểu diễn Heatmap thời tiết (M1.5) | P0 | Nội suy không gian (IDW/Kriging) hoặc dữ liệu lưới; ánh xạ giá trị → thang màu theo `WeatherLayerConfig`; render canvas/raster overlay; tự cập nhật khi đổi lớp/dữ liệu mới/pan-zoom |

**Quy tắc nghiệp vụ M1:**

| Rule | Nội dung | Pri |
| --- | --- | --- |
| RULE-MAP-001 | "Thời gian thực" = tần suất cập nhật nguồn 10–15 phút + đồng bộ client 1–5 phút; hiển thị timestamp cập nhật cuối | P0 |
| RULE-MAP-002 | Mất kết nối realtime → auto retry/backoff + hiển thị trạng thái "mất kết nối" | P0 |
| RULE-MAP-003 | Mỗi lớp có thang màu (color scale) theo ngưỡng cấu hình — không hardcode | P0 |
| RULE-MAP-004 | Chỉ 1 lớp overlay tại 1 thời điểm trên bản đồ | P0 |
| RULE-MAP-005 | Chuyển lớp không mất vị trí/zoom hiện tại | P0 |
| RULE-MAP-006 | Ngưỡng zoom ↔ cấp hành chính phải được định nghĩa rõ theo mô hình mới (toàn quốc/cấp tỉnh/cấp xã; không mặc định theo cấp huyện cũ) | P0 |
| RULE-MAP-007 | Chỉ số thiếu dữ liệu hiển thị "—" hoặc "chưa có dữ liệu", không để trống | P0 |
| RULE-MAP-008 | Ngưỡng màu heatmap theo thang cảnh báo khí tượng chuẩn VN/quốc tế | P0 |
| RULE-MAP-009 | Vùng không đủ điểm quan trắc → đánh dấu "độ tin cậy thấp" (mờ/trắng) | P1 |
| RULE-MAP-010 | Tối ưu hiệu năng heatmap: độ phân giải lưới theo mức zoom | P1 |

**Luồng ngoại lệ M1:**

- API lỗi/timeout → hiển thị bản đồ nền, toast/banner lỗi, cho phép tải lại.
- Khu vực thiếu dữ liệu → trạng thái "không có dữ liệu" thay vì hiển thị sai.
- Lớp chọn không có dữ liệu ở khu vực/thời điểm hiện tại → thông báo.
- Đơn vị hành chính cấp tỉnh/cấp xã không đủ dữ liệu chi tiết → hiển thị mức khái quát gần nhất + cảnh báo.

---

### 7.2 Module 2 — Dự báo thời tiết theo vị trí cụ thể

| FR | Yêu cầu | Pri | Ghi chú |
| --- | --- | --- | --- |
| FR-M2-001 | Xác định vị trí dự báo (M2.1) | P0 | Geolocation hoặc chọn thủ công; reverse-geocoding; ánh xạ về đơn vị hành chính mới (cấp xã/phường/thị trấn thuộc 34 đơn vị cấp tỉnh); ưu tiên vị trí mặc định (M6.4) |
| FR-M2-002 | Tra cứu dự báo theo địa điểm (M2.2) | P0 | Autocomplete/suggestion; phân biệt cấp hành chính; lưu lịch sử tìm kiếm gần đây (5–10 mục); cập nhật "vị trí đang xem" không đổi vị trí mặc định |
| FR-M2-003 | Hiển thị dự báo theo giờ trong ngày (M2.3) | P0 | Timeline theo giờ: nhiệt độ, độ ẩm, lượng mưa/xác suất mưa, trạng thái mây, tốc độ gió, hướng gió, áp suất, UV, tầm nhìn; khung giờ hiện tại nổi bật |
| FR-M2-004 | Hiển thị dự báo 7–10 ngày (M2.4) | P0 | Danh sách theo ngày: icon thời tiết, nhiệt độ max/min, xác suất mưa, độ ẩm, gió; click xem chi tiết; ghi chú sai số tăng theo khoảng cách |
| FR-M2-005 | Đối chiếu dữ liệu thời tiết ngày trước đó (M2.5) | P1 | So sánh dữ liệu quan trắc thực tế ngày trước vs hiện tại/dự báo; hiển thị chênh lệch (delta) + xu hướng (tăng/giảm) |

**Quy tắc nghiệp vụ M2:**

| Rule | Nội dung | Pri |
| --- | --- | --- |
| RULE-FC-001 | Vị trí GPS cần ánh xạ về đơn vị hành chính mới gần nhất (cấp xã/phường/thị trấn, kèm đơn vị cấp tỉnh cha) để khớp dữ liệu dự báo | P0 |
| RULE-FC-002 | Múi giờ hiển thị theo GMT+7 (địa phương VN) | P0 |
| RULE-FC-003 | UV ban đêm hiển thị "—", không hiển thị 0 | P0 |
| RULE-FC-004 | Dữ liệu "ngày trước đó" phải là quan trắc thực tế, không phải dự báo cũ | P0 |
| RULE-FC-005 | Độ dài dự báo theo giờ cần xác nhận (24h/48h/72h) — `[OPEN]` | P0 |
| RULE-FC-006 | Trạng thái thời tiết đại diện trong ngày: quy tắc tổng hợp rõ ràng từ dữ liệu giờ | P0 |
| RULE-FC-007 | Kết quả tìm kiếm phân biệt rõ cấp hành chính (tránh chọn nhầm trùng tên) | P0 |

**Luồng ngoại lệ M2:**

- Từ chối quyền định vị/lỗi GPS → yêu cầu chọn thủ công, không to trắng/lỗi.
- Vị trí ngoài lãnh thổ VN → thông báo "Hệ thống chỉ hỗ trợ Việt Nam".
- Không có dữ liệu dự báo giờ → gợi ý xem dự báo ngày (M2.4).
- Không có dữ liệu quan trắc ngày hôm trước → ẩn phần đối chiếu + ghi chú.
- Không tìm thấy địa điểm → "Không tìm thấy địa điểm phù hợp".

---

### 7.3 Module 3 — Dự báo thời tiết theo thiết lập cá nhân (Mô phỏng "what-if")

> Module dành chủ yếu cho vai trò **nhà nghiên cứu khí tượng** (và quản trị viên).

| FR | Yêu cầu | Pri | Ghi chú |
| --- | --- | --- | --- |
| FR-M3-001 | Thiết lập kịch bản thời tiết giả định (M3.1) | P0 | Chọn vùng + điều chỉnh chỉ số (slider/input) + đặt tên + "Chạy mô phỏng"; gửi baseline + tham số + vùng + thời điểm tới AI; trả về dự đoán 24h; lưu phiên |
| FR-M3-002 | Phân vùng khí tượng trên bản đồ mô phỏng (M3.2) | P0 | Lớp ranh giới vùng khí tượng (Bắc Bộ, Trung Bộ, Nam Trung Bộ, miền núi, trung du, ven biển...); chọn 1+ vùng làm phạm vi kịch bản |
| FR-M3-003 | Hiển thị bản đồ kết quả mô phỏng (M3.3) | P0 | Heatmap/overlay kết quả AI; timeline slider tua 24h; click xem chi tiết số liệu; phân biệt rõ "kết quả mô phỏng" vs "dữ liệu thực" |
| FR-M3-004 | Lưu và đánh số phiên mô phỏng (M3.4) | P0 | Tự sinh mã phiên (VD: `SIM-2026-0001`); lưu tham số + baseline + kết quả + người thực hiện; danh sách phiên tra cứu/mở lại; phiên bất biến sau hoàn tất |
| FR-M3-005 | So sánh kết quả mô phỏng với quan trắc thực tế (M3.5) | P1 | Hiển thị song song dự đoán vs thực đo; sai số (MAE, RMSE); chỉ khả dụng khi đủ dữ liệu quan trắc (qua 24h) |
| FR-M3-006 | Vẽ vùng và điều chỉnh chỉ số trực tiếp trên bản đồ (M3.6) | P0 | Polygon tự do / chọn nhiều tỉnh / marker + bán kính; panel điều chỉnh inline; nhiều vùng + tham số riêng trong 1 kịch bản; undo/xóa |

**Quy tắc nghiệp vụ M3:**

| Rule | Nội dung | Pri |
| --- | --- | --- |
| RULE-SIM-001 | Danh sách chỉ số được phép điều chỉnh + khoảng giá trị hợp lệ (VD: độ ẩm ≤ 100%) | P0 |
| RULE-SIM-002 | AI xử lý bất đồng bộ: hiển thị "đang xử lý", khóa khi hoàn tất, không chặn UI | P0 |
| RULE-SIM-003 | Giới hạn số kịch bản chạy đồng thời/người dùng — `[OPEN]` | P1 |
| RULE-SIM-004 | Danh mục + ranh giới vùng khí tượng = dữ liệu tham chiếu chuẩn (đội khí tượng cung cấp) | P0 |
| RULE-SIM-005 | Phiên mô phỏng bất biến (immutable) — muốn thử biến thể tạo phiên mới | P0 |
| RULE-SIM-006 | Chính sách lưu trữ/dọn dẹp phiên mô phỏng (retention policy) — `[OPEN]` | P1 |
| RULE-SIM-007 | Quyền xem phiên: của mình hay chung nhóm/hệ thống — `[OPEN]` | P1 |
| RULE-SIM-008 | Phân biệt trực quan rõ ràng bản đồ "dữ liệu thực" vs "kết quả mô phỏng" | P0 |
| RULE-SIM-009 | Kết quả gắn: thuộc kịch bản nào, chạy lúc nào, bởi ai | P0 |
| RULE-SIM-010 | So sánh chỉ khả dụng khi đủ dữ liệu quan trắc thực tế; đánh dấu trạng thái "sẵn sàng so sánh" | P0 |
| RULE-SIM-011 | Kết quả so sánh lưu liên kết phiên bản model AI (phục vụ đánh giá khi đổi model) | P1 |
| RULE-SIM-012 | Polygon vẽ phải hợp lệ (không tự cắt, không rỗng, nằm trong lãnh thổ VN) | P0 |
| RULE-SIM-013 | Giới hạn số đỉnh polygon tối đa — `[OPEN]` | P1 |
| RULE-SIM-014 | Nếu nhiều vùng + tham số riêng: cấu trúc gửi AI rõ ràng (danh sách vùng + tham số) | P0 |

**Luồng ngoại lệ M3:**

- AI lỗi/timeout → thông báo rõ, cho thử lại, không mất dữ liệu đầu vào.
- Tham số vượt ngưỡng → chặn submit, lỗi validate tại input.
- Mô phỏng đang xử lý → loading/tiến trình, không hiển thị bản đồ trống.
- Mô phỏng lỗi → thông báo lỗi, không hiển thị bản đồ kết quả rỗng.
- Lưu phiên thất bại → cảnh báo "không lưu được, kết quả sẽ mất sau khi rời trang".
- Chưa đủ dữ liệu thực tế để so sánh → "Vui lòng quay lại sau".
- Vùng mô phỏng không có trạm quan trắc → không thể đối chiếu.
- Polygon không hợp lệ → chặn submit, hiển thị lỗi trên bản đồ.

---

### 7.4 Module 4 — Chatbot

**Trạng thái**: **Tạm hoãn** — chưa chốt ý tưởng nghiệp vụ. Không đưa vào phạm vi triển khai ở giai đoạn hiện tại. Sẽ bổ sung đặc tả khi có yêu cầu cụ thể.

---

### 7.5 Module 5 — Quản lý dữ liệu và AI

| FR | Yêu cầu | Pri | Ghi chú |
| --- | --- | --- | --- |
| FR-M5-001 | Theo dõi dữ liệu khí tượng đầu vào (M5.1) | P0 | Liệt kê bản ghi dữ liệu (bảng/văn bản/hình ảnh); metadata: nguồn, thời điểm, khu vực, trạng thái (nạp thành công/lỗi/chờ); xem chi tiết |
| FR-M5-002 | Tra cứu dữ liệu theo khoảng thời gian & khu vực (M5.2) | P0 | Bộ lọc: khoảng thời gian, khu vực (hành chính/khí tượng), nguồn, loại chỉ số; phân trang; giới hạn kết quả |
| FR-M5-003 | Xuất dữ liệu khí tượng ra Excel (M5.3) | P0 | Xuất .xlsx theo phạm vi đang xem/lọc; cấu trúc cột rõ ràng; giới hạn số dòng; async + thông báo cho dữ liệu lớn |
| FR-M5-004 | Quản lý & hiển thị phiên bản model AI (M5.4) | P0 | Danh sách model (tên, mục đích, trạng thái, thời điểm triển khai); lịch sử phiên bản + changelog; chuyển đổi model active (Admin only, confirm + log); kết quả dự báo/mô phỏng lưu `modelVersionId` |
| FR-M5-005 | Quản lý nguồn dữ liệu khí tượng (M5.5) | P0 | Danh sách nguồn + trạng thái kết nối; thêm/sửa/tạm ngừng; lịch sử đồng bộ; test connection; mỗi `RawWeatherIngestion` gắn `sourceId` |

**Quy tắc nghiệp vụ M5:**

| Rule | Nội dung | Pri |
| --- | --- | --- |
| RULE-DATA-001 | Pipeline ETL ghi log trạng thái từng lần thu thập (thành công/thất bại/một phần) | P0 |
| RULE-DATA-002 | Ảnh vệ tinh/radar: thumbnail/ảnh nén cho hiển thị, ảnh gốc cho phân tích | P0 |
| RULE-DATA-003 | Nguồn lỗi: bản ghi đánh dấu trạng thái lỗi kèm lý do, không ẩn | P0 |
| RULE-DATA-004 | Giới hạn khoảng thời gian/số bản ghi tối đa tra cứu 1 lần | P0 |
| RULE-DATA-005 | Bộ lọc hỗ trợ cả đơn vị hành chính lẫn vùng khí tượng | P0 |
| RULE-DATA-006 | File Excel: tiêu đề cột dễ hiểu, đơn vị đo, sheet ghi điều kiện lọc | P0 |
| RULE-DATA-007 | Vượt ngưỡng xuất → xử lý async (job + thông báo khi xong) | P1 |
| RULE-DATA-008 | Đổi model active là thao tác nhạy cảm: chỉ Admin, confirm + log | P0 |
| RULE-DATA-009 | Phân biệt model dự báo (M1/M2) và model mô phỏng (M3) nếu khác nhau | P0 |
| RULE-DATA-010 | Mỗi kết quả dự báo/mô phỏng lưu kèm `modelVersionId` | P0 |
| RULE-DATA-011 | Mỗi bản ghi dữ liệu (`RawWeatherIngestion`) gắn `sourceId` để truy vết | P0 |
| RULE-DATA-012 | Tạm ngừng nguồn → cảnh báo tác động (khu vực/chỉ số bị thiếu) | P0 |
| RULE-DATA-013 | Thông tin kết nối nhạy cảm (API key) lưu + hiển thị an toàn (ẩn/che) | P0 |

---

### 7.6 Module 6 — Quản lý người dùng và cài đặt

| FR | Yêu cầu | Pri | Ghi chú |
| --- | --- | --- | --- |
| FR-M6-001 | Cập nhật thông tin tài khoản (M6.1) | P0 | Họ tên, email, SĐT, đơn vị công tác; validate email unique + định dạng; đổi email cần xác thực bổ sung; ghi log |
| FR-M6-002 | Cập nhật mật khẩu (M6.2) | P0 | Nhập mật khẩu cũ + mới (2 lần); validate chính sách bảo mật; lưu dạng hash; có thể yêu cầu đăng nhập lại phiên khác; ghi log (không ghi giá trị mật khẩu) |
| FR-M6-003 | Quản lý vai trò người dùng (M6.3) | P0 | Admin gán/đổi vai trò; 3 vai trò: Người dùng phổ thông, Nhà nghiên cứu, Quản trị viên; phân quyền backend + UI; không cho xóa admin cuối cùng |
| FR-M6-004 | Thiết lập tùy chọn sử dụng (M6.4) | P0 | Vị trí mặc định, đơn vị đo (°C/°F, km/h, mm...), ngôn ngữ, danh sách vị trí thường theo dõi (giới hạn tối đa); quy đổi đơn vị ở tầng hiển thị |
| FR-M6-005 | Cấu hình & nhận thông báo (M6.5) | P1 | Bật/tắt từng loại: cảnh báo thời tiết bất thường, mô phỏng hoàn tất/lỗi, cập nhật model AI, trạng thái nguồn dữ liệu; chọn kênh (in-app/email); loại thông báo khả dụng theo vai trò |
| FR-M6-006 | Theo dõi lịch sử thao tác tài khoản (M6.6) | P0 | Audit log: đăng nhập/xuất, đổi thông tin, đổi mật khẩu, đổi vai trò, chạy mô phỏng, đổi model AI, thêm/sửa nguồn dữ liệu, xuất Excel; log immutable; Admin xem toàn hệ thống |

**Quy tắc nghiệp vụ M6:**

| Rule | Nội dung | Pri |
| --- | --- | --- |
| RULE-USR-001 | Email là định danh duy nhất — validate trùng lặp khi đổi | P0 |
| RULE-USR-002 | Đổi mật khẩu sai quá số lần → tạm khóa hoặc xác thực bổ sung (chống brute-force) | P0 |
| RULE-USR-003 | Chính sách độ mạnh mật khẩu tối thiểu, đặc biệt Admin/Nhà nghiên cứu | P0 |
| RULE-USR-004 | Mô hình vai trò: đơn hay đa vai trò — `[OPEN]` | P0 |
| RULE-USR-005 | Quy trình cấp vai trò Nhà nghiên cứu/Admin (tự đăng ký + duyệt hay Admin gán) — `[OPEN]` | P0 |
| RULE-USR-006 | Không cho xóa/hạ quyền quản trị viên cuối cùng | P0 |
| RULE-USR-007 | Thay đổi đơn vị đo không ảnh hưởng dữ liệu gốc (quy đổi ở tầng hiển thị) | P0 |
| RULE-USR-008 | Danh sách vị trí theo dõi: giới hạn tối đa, sắp xếp/xóa được | P1 |
| RULE-USR-009 | Ngưỡng cảnh báo thời tiết bất thường: đội chuyên môn khí tượng xác nhận | P0 |
| RULE-USR-010 | Thông báo liên kết vị trí người dùng quan tâm (M6.4 watchedLocations), tránh tràn lan | P1 |
| RULE-USR-011 | Log không chứa dữ liệu nhạy cảm plain text; log bất biến | P0 |
| RULE-USR-012 | Chính sách retention log — `[OPEN]` | P1 |

---

## 8. Business Rules & Bảng quyết định

### 8.1 Hệ thống phân cấp ưu tiên rule

```text
1. Bảo mật & Dữ liệu nhạy cảm (P0)   — không thể ghi đè
2. Tính toàn vẹn dữ liệu (P0)         — không thể ghi đè
3. Phân quyền & Vai trò (P0)           — Admin có thể ghi đè (gán vai trò)
4. Hiển thị & Trải nghiệm (P1)         — Người dùng có thể cấu hình (đơn vị đo, vị trí mặc định)
5. Thông báo & Tùy chọn (P2)           — Người dùng có thể bật/tắt
```

Quy tắc P0 luôn thắng. Cùng mức: rule cụ thể hơn thắng.

### 8.2 Quy tắc quan trọng nhất (executive summary)

| Rule | Nội dung | Pri |
| --- | --- | --- |
| RULE-MAP-001 | Thời gian thực = nguồn 10–15 phút + client 1–5 phút; timestamp cập nhật cuối | P0 |
| RULE-MAP-003 | Thang màu lớp bản đồ theo cấu hình, không hardcode | P0 |
| RULE-MAP-004 | 1 lớp overlay tại 1 thời điểm | P0 |
| RULE-FC-001 | GPS → ánh xạ đơn vị hành chính mới gần nhất, kèm cấp tỉnh cha | P0 |
| RULE-FC-004 | Dữ liệu "ngày trước" = quan trắc thực tế, không phải dự báo cũ | P0 |
| RULE-SIM-005 | Phiên mô phỏng bất biến sau hoàn tất | P0 |
| RULE-SIM-008 | Phân biệt trực quan bản đồ "thực tế" vs "mô phỏng" | P0 |
| RULE-SIM-012 | Polygon hợp lệ, nằm trong lãnh thổ VN | P0 |
| RULE-DATA-008 | Đổi model AI: chỉ Admin, confirm + log | P0 |
| RULE-DATA-011 | Mỗi bản ghi dữ liệu gắn sourceId | P0 |
| RULE-DATA-013 | API key ẩn/che, không hiển thị plain text | P0 |
| RULE-USR-006 | Không xóa/hạ quyền admin cuối cùng | P0 |
| RULE-USR-011 | Log immutable, không chứa mật khẩu/token | P0 |

### 8.3 Naming convention rule

| Prefix | Domain |
| --- | --- |
| MAP | Bản đồ & Heatmap |
| FC | Forecast (Dự báo) |
| SIM | Simulation (Mô phỏng what-if) |
| DATA | Dữ liệu & AI |
| USR | Người dùng & Cài đặt |

---

## 9. State Machines & Luồng chính

### 9.1 Simulation Session Lifecycle

```mermaid
stateDiagram-v2
    [*] --> CONFIGURING : Nhà nghiên cứu tạo kịch bản mới
    CONFIGURING --> SUBMITTED : Nhấn "Chạy mô phỏng"
    SUBMITTED --> PROCESSING : AI Service nhận yêu cầu
    PROCESSING --> COMPLETED : AI trả về kết quả thành công
    PROCESSING --> FAILED : AI lỗi/timeout
    FAILED --> CONFIGURING : Thử lại (giữ tham số)
    COMPLETED --> COMPARISON_READY : Đủ 24h dữ liệu quan trắc thực tế
    COMPLETED --> [*]
    COMPARISON_READY --> [*]
    FAILED --> [*]
```

### 9.2 Data Ingestion Lifecycle

```mermaid
stateDiagram-v2
    [*] --> SCHEDULED : Cron / trigger
    SCHEDULED --> FETCHING : Gọi API nguồn / đọc file
    FETCHING --> SUCCESS : Dữ liệu hợp lệ, nạp DB
    FETCHING --> PARTIAL : Một số khu vực thiếu dữ liệu
    FETCHING --> FAILED : API lỗi / timeout / dữ liệu rỗng
    SUCCESS --> [*]
    PARTIAL --> [*]
    FAILED --> RETRY : Retry/backoff
    RETRY --> FETCHING
    RETRY --> ABANDONED : Hết retry
    ABANDONED --> [*]
```

### 9.3 AI Model Version Lifecycle

```mermaid
stateDiagram-v2
    [*] --> TESTING : Model mới được upload/deploy
    TESTING --> ACTIVE : Admin kích hoạt (confirm + log)
    ACTIVE --> DEPRECATED : Có model mới active thay thế
    ACTIVE --> FAILED : Model lỗi khi chuyển
    FAILED --> ACTIVE : Giữ nguyên model cũ
    DEPRECATED --> [*]
```

### 9.4 Weather Data Flow (sequence)

```mermaid
sequenceDiagram
    participant ETL as Data Pipeline (ETL)
    participant SRC as Nguồn dữ liệu (OpenWeather / Quan trắc)
    participant DB as Database + Cache
    participant BE as Backend
    participant FE as Web App (Frontend)
    participant User as Người dùng

    ETL->>SRC: Gọi API / đọc nguồn (cron 10-15 phút)
    SRC-->>ETL: Dữ liệu thô (bảng/text/image)
    ETL->>ETL: Validate + transform + ghi log trạng thái
    ETL->>DB: Lưu RawWeatherIngestion + WeatherSnapshot
    BE->>DB: Query dữ liệu mới
    BE-->>FE: Push qua WebSocket/SSE (hoặc polling 1-5 phút)
    FE->>FE: Render overlay/heatmap trên bản đồ
    User->>FE: Xem bản đồ / chọn vùng / chọn lớp
    FE->>BE: GET /weather/metrics?region=...
    BE->>DB: Query chỉ số theo vùng
    BE-->>FE: RegionWeatherMetrics (7 chỉ số + timestamp)
    FE->>User: Panel/popup hiển thị chỉ số
```

### 9.5 Simulation Flow (sequence)

```mermaid
sequenceDiagram
    participant R as Nhà nghiên cứu
    participant FE as Web App
    participant BE as Backend
    participant AI as AI Service
    participant DB as Database

    R->>FE: Chọn vùng + điều chỉnh chỉ số + "Chạy mô phỏng"
    FE->>BE: POST /simulations (baseline + params + area + timestamp)
    BE->>BE: Validate params (range, polygon hợp lệ, limit concurrent)
    BE->>DB: Tạo SimulationSession (status=SUBMITTED)
    BE->>AI: Gửi yêu cầu mô phỏng (async)
    AI->>AI: Xử lý mô hình 24h
    AI-->>BE: SimulationResult (kết quả theo mốc giờ + vùng)
    BE->>DB: Lưu SimulationResult + status=COMPLETED
    BE-->>FE: Thông báo hoàn tất
    FE->>FE: Render bản đồ kết quả + timeline slider
    R->>FE: Tua theo mốc giờ / click xem chi tiết vùng
```

---

## 10. Mô hình dữ liệu

> Mô hình tổng hợp từ các Data Entity được mô tả trong đặc tả chức năng.

### 10.1 Entities chính

| Entity | Mô tả | Module liên quan |
| --- | --- | --- |
| `WeatherSnapshot` | Dữ liệu thời tiết mới nhất (khu vực, loại chỉ số, giá trị, thời điểm, nguồn) | M1.1 |
| `WeatherLayerConfig` | Cấu hình lớp bản đồ (loại lớp, đơn vị đo, thang màu, ngưỡng giá trị) | M1.2, M1.5 |
| `AdministrativeBoundary` | Ranh giới hành chính mới (cấp, mã vùng, tên, hình học GeoJSON, cấp cha, phiên bản dữ liệu, ngày hiệu lực) | M1.3, M2.2 |
| `RegionWeatherMetrics` | Bộ chỉ số khí tượng theo vùng (mã vùng, thời điểm, 7 chỉ số) | M1.4 |
| `WeatherGridData` | Dữ liệu lưới cho heatmap (tọa độ, giá trị, thời điểm, chỉ số) | M1.5 |
| `UserLocationContext` | Ngữ cảnh vị trí người dùng (userId/sessionId, mã vùng, tọa độ, nguồn: GPS/thủ công) | M2.1 |
| `UserSearchHistory` | Lịch sử tìm kiếm địa điểm (userId, mã vùng, thời điểm) | M2.2 |
| `HourlyForecast` | Dự báo theo giờ (mã vùng, thời điểm giờ, các chỉ số khí tượng) | M2.3 |
| `DailyForecast` | Dự báo theo ngày (mã vùng, ngày, nhiệt độ max/min, xác suất mưa, gió, trạng thái) | M2.4 |
| `ObservedWeatherHistory` | Dữ liệu quan trắc thực tế lịch sử (mã vùng, ngày, các chỉ số thực đo) | M2.5, M3.5 |
| `SimulationScenario` | Kịch bản mô phỏng (id, tên, người tạo, vùng, tham số, baseline, thời điểm, trạng thái) | M3.1 |
| `SimulationResult` | Kết quả mô phỏng (simulationId, mốc giờ, vùng, chỉ số dự đoán) | M3.1, M3.3 |
| `MeteorologicalZone` | Vùng khí tượng (mã vùng, tên, hình học, mô tả đặc trưng) | M3.2 |
| `SimulationSession` | Phiên mô phỏng (sessionCode, scenarioId, createdBy, createdAt, status, note) | M3.4 |
| `SimulationEvaluation` | Đánh giá mô phỏng (simulationId, chỉ số, giờ, giá trị dự đoán, thực tế, sai số) | M3.5 |
| `CustomDrawnArea` | Vùng vẽ tùy chỉnh (polygon hoặc danh sách mã tỉnh, tham số gắn kèm) | M3.6 |
| `RawWeatherIngestion` | Dữ liệu thô thu thập (id, nguồn, loại, thời điểm, khu vực, trạng thái, nội dung) | M5.1 |
| `ExportJob` | Job xuất Excel (id, người yêu cầu, trạng thái, đường dẫn file) | M5.3 |
| `AIModelVersion` | Phiên bản model AI (id, tên, mục đích, trạng thái, thời điểm triển khai, changelog) | M5.4 |
| `WeatherDataSource` | Nguồn dữ liệu khí tượng (id, tên, loại, phương thức kết nối, phạm vi, trạng thái, lịch sử đồng bộ) | M5.5 |
| `UserProfile` | Thông tin tài khoản (userId, họ tên, email, SĐT, đơn vị công tác) | M6.1 |
| `UserCredential` | Thông tin đăng nhập (userId, password hash, thời điểm đổi) | M6.2 |
| `UserRole` | Vai trò người dùng (userId, role, ngày gán, người gán) | M6.3 |
| `UserPreference` | Tùy chọn cá nhân (userId, vị trí mặc định, đơn vị đo, ngôn ngữ, vị trí theo dõi) | M6.4 |
| `NotificationSetting` | Cấu hình thông báo (userId, loại, bật/tắt, kênh nhận) | M6.5 |
| `NotificationEvent` | Sự kiện thông báo (loại, nội dung, đối tượng, thời điểm) | M6.5 |
| `AuditLog` | Lịch sử thao tác (id, userId, action, targetEntity, targetId, timestamp, result, before/after) | M6.6 |

### 10.2 Quy ước DB

- UUID cho id nghiệp vụ.
- Timestamps `created_at`/`updated_at`.
- Hình học địa lý: GeoJSON/PostGIS.
- Dữ liệu thời tiết: lưu ở đơn vị chuẩn, quy đổi ở tầng hiển thị.
- Mật khẩu: hash (bcrypt/scrypt), không lưu plain text.
- Audit log: bất biến (append-only).

---

## 11. Non-Functional Requirements

### 11.1 Hiệu năng

| Chỉ số | Mục tiêu |
| --- | --- |
| Tải trang chủ (bản đồ) | ≤ 3 giây |
| Chuyển lớp bản đồ | ≤ 2 giây |
| Heatmap render (toàn quốc) | ≤ 5 giây |
| Click vùng → panel chỉ số | ≤ 1 giây |
| Load dự báo theo giờ/ngày | ≤ 2 giây |
| Mô phỏng AI 24h | Benchmark cần đo (mục tiêu < 30 giây) |
| Xuất Excel (đồng bộ) | ≤ 10 giây |
| Cập nhật realtime | 1–5 phút (client) |

### 11.2 Độ tin cậy & Toàn vẹn

- Dữ liệu thời tiết phải có timestamp + trạng thái nguồn rõ ràng.
- Mất kết nối realtime → auto retry/backoff + hiển thị trạng thái.
- Pipeline ETL ghi log mọi lần thu thập.
- Audit log bất biến.
- Phiên mô phỏng bất biến sau hoàn tất.

### 11.3 Khả dụng & Mở rộng

- Uptime: MVP ≥ 99%.
- Tối ưu heatmap: độ phân giải theo zoom level.
- Cache dữ liệu thời tiết đã load.
- Async job cho xuất Excel / chạy mô phỏng lớn.

### 11.4 Kiểm thử

- Unit test cho logic AI integration, data pipeline, phân quyền.
- E2E test: luồng xem bản đồ → chọn vùng → xem chỉ số; luồng mô phỏng.
- Load test: bản đồ + heatmap với nhiều concurrent user.
- Test trường hợp mất kết nối / API lỗi.

---

## 12. Bảo mật, Quyền riêng tư & Tuân thủ

- **Mật khẩu**: hash (bcrypt/scrypt), không lưu plain text; chính sách độ mạnh tối thiểu; chống brute-force (lock sau N lần sai).
- **API key / thông tin kết nối nguồn**: lưu mã hóa, hiển thị ẩn/che trên UI.
- **Phân quyền**: kiểm tra vai trò ở backend (không chỉ ẩn/hiện UI); RBAC: 3 vai trò rõ ràng.
- **Audit log**: ghi mọi thao tác quan trọng; bất biến (append-only); không chứa dữ liệu nhạy cảm plain text; chính sách retention.
- **HTTPS**: toàn bộ giao tiếp qua HTTPS.
- **Dữ liệu người dùng**: email unique, validate trùng; đổi email cần xác thực bổ sung.
- **Đổi mật khẩu**: có thể yêu cầu đăng nhập lại phiên khác.

### Sở hữu dữ liệu

| Dữ liệu | Chủ sở hữu |
| --- | --- |
| Dữ liệu thời tiết (thô + xử lý) | Hệ thống / Nguồn cung cấp |
| Kịch bản & kết quả mô phỏng | Nhà nghiên cứu (người tạo) |
| Model AI & cấu hình | Hệ thống (Admin quản lý) |
| Thông tin tài khoản | Người dùng |
| Audit log | Hệ thống |

---

## 13. Roadmap & Chiến lược

### 13.1 Các phase (đề xuất)

| Phase | Thời gian | Tên | Mục tiêu |
| --- | --- | --- | --- |
| 1 | M1-3 | **Foundation — MVP** | Module 1 (bản đồ) + Module 2 (dự báo) + Module 6 (user management) + Data Pipeline cơ bản |
| 2 | M4-6 | **Mô phỏng & Quản lý AI** | Module 3 (mô phỏng what-if) + Module 5 (quản lý dữ liệu & AI) |
| 3 | M7-9 | **Hoàn thiện & Mở rộng** | Module 4 (chatbot — nếu có nhu cầu) + thêm nguồn dữ liệu + tối ưu hiệu năng |
| 4 | M10-12 | **Nâng cao** | Multi-language, Mobile, API mở, mô phỏng đa vùng phức tạp |

### 13.2 Phase 1 — MVP (chi tiết)

- **Sprint 1-2**: Setup hạ tầng + Auth/User Management (M6.1–M6.3, M6.6) + Data Pipeline cơ bản (OpenWeather API).
- **Sprint 3-4**: Bản đồ thời tiết real-time (M1.1–M1.5) — render, overlay, lớp, heatmap, chỉ số vùng.
- **Sprint 5-6**: Dự báo theo vị trí (M2.1–M2.5) — xác định vị trí, dự báo giờ/ngày, đối chiếu.
- **Sprint 7-8**: Cài đặt cá nhân (M6.4–M6.5) + hardening + testing.
- **Exit criteria**: xem bản đồ toàn quốc + chuyển lớp + zoom + chỉ số vùng; xem dự báo giờ/ngày tại vị trí; đăng ký/đăng nhập + phân quyền + audit log.

### 13.3 Phase 2 — Mô phỏng & AI

- Module 3 (mô phỏng what-if) + Module 5 (quản lý dữ liệu & AI).
- Tích hợp AI Service.
- **Exit criteria**: chạy mô phỏng + xem kết quả trên bản đồ + so sánh với thực tế; quản lý model AI + quản lý nguồn dữ liệu.

---

## 14. Quyết định: đã chốt & còn mở

### 14.1 ĐÃ CHỐT

| ID | Quyết định | Giá trị chốt |
| --- | --- | --- |
| DEC-001 | Phạm vi địa lý | Chỉ Việt Nam |
| DEC-002 | Nguồn dữ liệu tạm | OpenWeather API |
| DEC-003 | Múi giờ hiển thị | GMT+7 (Asia/Ho_Chi_Minh) |
| DEC-004 | Số lớp bản đồ overlay | 1 lớp tại 1 thời điểm |
| DEC-005 | 4 lớp bản đồ MVP | Mây, Gió, Nhiệt độ, Lượng mưa |
| DEC-006 | Module 4 (Chatbot) | Tạm hoãn |
| DEC-007 | Phiên mô phỏng | Bất biến (immutable) sau hoàn tất |
| DEC-008 | Audit log | Bất biến (append-only) |
| DEC-009 | 3 vai trò | Người dùng phổ thông, Nhà nghiên cứu, Quản trị viên |
| DEC-010 | Đơn vị lưu trữ | 1 đơn vị chuẩn, quy đổi ở tầng hiển thị |
| DEC-011 | Mô hình hành chính Việt Nam | Dùng 34 đơn vị hành chính cấp tỉnh (28 tỉnh, 6 thành phố) theo Nghị quyết 202/2025/QH15; không dùng danh mục 63 tỉnh/thành cũ |

### 14.2 CÒN MỞ — cần xác nhận với sản phẩm/nghiệp vụ

| ID | Vấn đề | Tác động |
| --- | --- | --- |
| OPEN-001 | Có thêm lớp bản đồ ngoài 4 lớp (độ ẩm, áp suất, UV) ở tổng quan không? | Ảnh hưởng M1.2, WeatherLayerConfig |
| OPEN-002 | Cho phép chồng nhiều lớp overlay cùng lúc trong tương lai không? | Ảnh hưởng CN-005, RULE-MAP-004 |
| OPEN-003 | Nguồn GeoJSON/Shapefile chính thức cho bộ ranh giới hành chính mới lấy từ đâu và cập nhật theo chu kỳ nào? | Ảnh hưởng M1.3, `AdministrativeBoundary` |
| OPEN-004 | Độ dài dự báo theo giờ: 24h / 48h / 72h? | Ảnh hưởng M2.3, RULE-FC-005 |
| OPEN-005 | Số ngày dự báo: 7 hay 10 ngày? (Tài liệu ghi cả 2) | Ảnh hưởng M2.4 |
| OPEN-006 | Giới hạn số kịch bản mô phỏng chạy đồng thời/người dùng | Ảnh hưởng M3.1, RULE-SIM-003 |
| OPEN-007 | Chính sách lưu trữ/dọn dẹp phiên mô phỏng (retention) | Ảnh hưởng RULE-SIM-006 |
| OPEN-008 | Quyền xem phiên mô phỏng: chỉ của mình hay chung nhóm/hệ thống? | Ảnh hưởng M3.4, RULE-SIM-007 |
| OPEN-009 | Số đỉnh polygon tối đa khi vẽ vùng mô phỏng | Ảnh hưởng M3.6, RULE-SIM-013 |
| OPEN-010 | Mô hình vai trò: đơn hay đa vai trò (1 user có nhiều vai trò)? | Ảnh hưởng M6.3, RULE-USR-004 |
| OPEN-011 | Quy trình cấp vai trò: tự đăng ký + duyệt hay Admin gán thủ công? | Ảnh hưởng M6.3, RULE-USR-005 |
| OPEN-012 | Chính sách retention audit log | Ảnh hưởng M6.6, RULE-USR-012 |
| OPEN-013 | Ngưỡng cảnh báo thời tiết bất thường cụ thể (mưa > X mm/giờ, nhiệt > Y°C) | Ảnh hưởng M6.5, RULE-USR-009 |
| OPEN-014 | Phạm vi chia sẻ kết quả mô phỏng cho người dùng khác | Ảnh hưởng M3.3 |
| OPEN-015 | Cần cơ chế migration dữ liệu thời tiết/lịch sử từ mã tỉnh cũ sang đơn vị hành chính mới như thế nào? | Ảnh hưởng M1.3, M2.2, M5.2, export dữ liệu |

### 14.3 Decision escalation path

Vấn đề mở cần được xác nhận với Product Owner / đội sản phẩm trước khi triển khai Sprint liên quan. Nếu không có quyết định, dùng giá trị mặc định hợp lý (`[ASSUMPTION]`), ghi chú rõ, đổi sau qua Change Request.

---

## 15. Rủi ro

| ID | Rủi ro | Giảm thiểu |
| --- | --- | --- |
| RISK-001 | Nguồn dữ liệu OpenWeather API không ổn định/giới hạn rate | Abstract nguồn dữ liệu; cache; fallback nhiều nguồn |
| RISK-002 | AI model xử lý mô phỏng chậm/timeout | Async processing; giới hạn concurrent; loading indicator |
| RISK-003 | Heatmap render chậm ở phạm vi rộng | Tối ưu độ phân giải theo zoom; canvas optimization |
| RISK-004 | Dữ liệu ranh giới hành chính lỗi thời hoặc còn dùng danh mục 63 tỉnh/thành cũ | Cập nhật GeoJSON từ nguồn chuẩn theo Nghị quyết 202/2025/QH15; versioning dữ liệu ranh giới; migration mã vùng cũ → mới; monitoring |
| RISK-005 | Thiếu dữ liệu quan trắc ở vùng hẻo lánh | Hiển thị "không có dữ liệu" thay vì sai; nội suy có đánh dấu "độ tin cậy thấp" |
| RISK-006 | Data breach (API key / thông tin kết nối) | Mã hóa; ẩn/che trên UI; audit log |
| RISK-007 | Người dùng nhầm kết quả mô phỏng là dữ liệu thật | Phân biệt trực quan rõ ràng; nhãn/khung viền/màu riêng |
| RISK-008 | Phình dữ liệu phiên mô phỏng | Retention policy; dọn dẹp phiên cũ |
| RISK-009 | Mất kết nối realtime | Auto retry/backoff; hiển thị trạng thái mất kết nối |
| RISK-010 | Brute-force mật khẩu | Lock sau N lần sai; chính sách mật khẩu mạnh |

---

## 16. Glossary

| Thuật ngữ | Định nghĩa |
| --- | --- |
| Digital Twin | Bản sao số (digital replica) của hệ thống thời tiết, cho phép mô phỏng và dự báo |
| Heatmap | Lớp phủ màu trên bản đồ thể hiện phân bố không gian của chỉ số khí tượng |
| Overlay | Lớp dữ liệu phủ lên bản đồ nền (map tiles) |
| What-if | Kịch bản giả định: "Nếu thay đổi chỉ số X thì thời tiết sẽ ra sao?" |
| IDW | Inverse Distance Weighting — phương pháp nội suy không gian |
| Kriging | Phương pháp nội suy không gian dựa trên biến trình (variogram) |
| WeatherLayerConfig | Cấu hình lớp bản đồ: loại lớp, đơn vị, thang màu, ngưỡng |
| MeteorologicalZone | Vùng khí tượng (Bắc Bộ, Trung Bộ, Nam Trung Bộ...) — khác ranh giới hành chính |
| SimulationSession | Phiên mô phỏng — bất biến sau hoàn tất, có mã phiên duy nhất |
| RawWeatherIngestion | Bản ghi dữ liệu thô thu thập từ nguồn khí tượng |
| AIModelVersion | Phiên bản model AI đang/đã sử dụng trong hệ thống |
| WeatherDataSource | Nguồn dữ liệu khí tượng được cấu hình trong hệ thống |
| GeoJSON | Định dạng mã hóa dữ liệu địa lý dựa trên JSON |
| Baseline | Dữ liệu gốc (hiện tại) làm mốc tham chiếu cho mô phỏng |
| MAE | Mean Absolute Error — sai số trung bình tuyệt đối |
| RMSE | Root Mean Square Error — căn bậc hai sai số bình phương trung bình |
| ETL | Extract, Transform, Load — quy trình thu thập và xử lý dữ liệu |
| Retention Policy | Chính sách lưu trữ/dọn dẹp dữ liệu theo thời gian |
| RBAC | Role-Based Access Control — kiểm soát truy cập theo vai trò |
| SSE | Server-Sent Events — kênh push dữ liệu từ server tới client |

---

## 17. Phụ lục A: Nguồn & trạng thái

| Nguồn | Đường dẫn | Trạng thái |
| --- | --- | --- |
| Đặc tả chức năng chi tiết | `design-note/progress/Báo cáo tiến độ nghiệp vụ.md` | Nguồn gốc — đã tổng hợp vào tài liệu BA này |
| Nghị quyết 202/2025/QH15 | Nguồn Chính phủ về sắp xếp đơn vị hành chính cấp tỉnh năm 2025 | Xác nhận Việt Nam có 34 đơn vị hành chính cấp tỉnh, gồm 28 tỉnh và 6 thành phố; hiệu lực 12/06/2025, chính quyền sau sắp xếp hoạt động từ 01/07/2025 |

**Nguyên tắc**: Tài liệu BA tổng hợp này là **nguồn duy nhất** để triển khai. Mọi thay đổi sau chốt đi qua Change Request.

---

### 17.1 Traceability map

| Nguồn trong báo cáo gốc | Đã tổng hợp vào tài liệu này | Ghi chú triển khai |
| --- | --- | --- |
| Module 1 - Trang chủ hệ thống | §7.1, §8.2 `RULE-MAP-*`, §9.4, §10.1 | Bao gồm bản đồ realtime, layer switcher, zoom theo hành chính, panel chỉ số vùng, heatmap |
| Module 2 - Dự báo theo vị trí | §7.2, §8.2 `RULE-FC-*`, §9.4, §10.1 | Bao gồm geolocation, tìm kiếm địa điểm, dự báo theo giờ, dự báo 7-10 ngày, đối chiếu ngày trước |
| Module 3 - Mô phỏng what-if | §7.3, §8.2 `RULE-SIM-*`, §9.1, §9.5, §10.1 | Bao gồm thiết lập kịch bản, vùng khí tượng, bản đồ kết quả, lưu phiên, so sánh quan trắc, vẽ polygon |
| Module 4 - Chatbot | §4.2, §7.4, §14.1 `DEC-006` | Ghi nhận trạng thái tạm hoãn, không đưa vào MVP triển khai |
| Module 5 - Quản lý dữ liệu và AI | §7.5, §8.2 `RULE-DATA-*`, §9.2, §9.3, §10.1 | Bao gồm ingestion, tra cứu dữ liệu, xuất Excel, model version, data source |
| Module 6 - Người dùng và cài đặt | §7.6, §8.2 `RULE-USR-*`, §10.1, §12 | Bao gồm profile, mật khẩu, vai trò, preference, notification, audit log |
| Data Entities tổng hợp | §10.1, §10.2 | Chuẩn hóa thành danh sách entity chính và quy ước DB |
| Roles tổng hợp | §3, §6.1, §14.1 | Chuẩn hóa thành 3 actor/role chính và ma trận quyền |
| Vấn đề cần chốt thêm | §14.2 | Chuẩn hóa thành danh sách `OPEN-*` có tác động rõ tới module/rule liên quan |

---

## 18. Changelog

| Phiên bản | Ngày | Thay đổi |
| --- | --- | --- |
| 1.0-draft | 2026-08-20 | Bản tổng hợp đầu tiên — chuyển đổi từ "Báo cáo tiến độ nghiệp vụ" sang cấu trúc BA tổng hợp theo mẫu ba-mayticket-tong-hop.md. Bao gồm: 6 Modules (M1–M6), Feature areas chi tiết, Business Rules, State Machines, Mô hình dữ liệu (27 entities), NFR, Bảo mật, Roadmap, 10 quyết định đã chốt, 15 vấn đề còn mở, 10 rủi ro, Glossary. |
| 1.0.1-draft | 2026-08-20 | Bổ sung traceability map tại §17.1 để truy vết từng module/vấn đề trong báo cáo gốc sang các section BA tương ứng. |
| 1.0.2-draft | 2026-08-20 | Cập nhật mô hình hành chính Việt Nam mới: thay mục tiêu 63 tỉnh/thành bằng 34 đơn vị hành chính cấp tỉnh; cập nhật constraint, rule, entity `AdministrativeBoundary`, decision `DEC-011`, open item migration và risk ranh giới hành chính. |

# 08 - M3 Kết quả mô phỏng

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Hiển thị kết quả AI dự đoán 24h theo kịch bản what-if dưới dạng bản đồ heatmap và timeline.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M3 / Desktop / Mô phỏng / Đang xử lý` | 1440 x 1024 |
| `M3 / Desktop / Kết quả mô phỏng` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Mô phỏng |
| Topbar title | Mô phỏng what-if |
| Topbar search | Tìm phiên mô phỏng hoặc khu vực |
| Content subnav | Tabs: Tạo kịch bản, Kết quả active, Danh sách phiên, So sánh thực tế |
| Liên kết chính | Tab Tạo kịch bản mở `M3 / Desktop / Tạo kịch bản / Empty`; tab Danh sách phiên mở `M3 / Desktop / Danh sách phiên`; nút So sánh mở `M3 / Desktop / So sánh thực tế` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header và tabs trong content | Mã phiên, tên kịch bản, nút so sánh, tabs module Mô phỏng |
| Badge cảnh báo | Kết quả mô phỏng giả định |
| Panel trái trong content | Metadata phiên, tham số đầu vào; đây là panel nghiệp vụ, không phải sidebar app |
| Map phải trong content | Heatmap kết quả AI |
| Timeline | Slider 0h đến 24h |
| Popup | Chỉ số dự đoán theo vùng |

## Badge bắt buộc

```text
Kết quả mô phỏng giả định - không phải dữ liệu quan trắc thực tế
```

## Metadata phiên

| Trường | Dữ liệu mẫu |
| --- | --- |
| Mã phiên | SIM-2026-0001 |
| Người tạo | Nguyễn An |
| Thời điểm chạy | 24/08/2026 10:00 |
| Model AI | SimAI v1.4 |
| Vùng áp dụng | Bắc Bộ |
| Trạng thái | Hoàn tất |

## States

| State | Copy |
| --- | --- |
| Đang xử lý | Mô phỏng đang được xử lý |
| Hoàn tất | Kết quả mô phỏng đã sẵn sàng |
| Lỗi | Mô phỏng thất bại. Vui lòng thử lại. |
| Lưu phiên lỗi | Không lưu được phiên, kết quả sẽ mất sau khi rời trang |

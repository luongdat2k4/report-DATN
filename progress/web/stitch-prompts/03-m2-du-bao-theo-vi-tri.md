# 03 - Stitch prompt: M2 Dự báo theo vị trí

## Prompt dán vào Stitch

```text
Dựa trên brief UI/UX Digital Twin Thời tiết, chỉ thiết kế màn hình M2 "Dự báo theo vị trí".
Không thiết kế bản đồ realtime, mô phỏng, dữ liệu AI hoặc cài đặt.

Frame desktop 1440x1024.
Ngôn ngữ UI: tiếng Việt.
Tone sáng, rõ ràng, dễ đọc số liệu.

Bố cục:
- Header 64px, sidebar 248px.
- Content area có padding 24px.
- Location header ở đầu content: "Hà Nội" + nguồn vị trí "GPS" + nút "Đặt làm mặc định".
- Today summary row gồm 4-5 metric card: Nhiệt độ, Mưa, Gió, Độ ẩm, UV.
- Tabs: "Theo giờ", "7 ngày", "Đối chiếu hôm qua".
- Chỉ hiển thị nội dung của tab active, không render tất cả tab content cùng lúc.

Frame 1: Tab Theo giờ.
- Timeline ngang, tối đa 8 item mẫu.
- Mỗi item có giờ, icon thời tiết, nhiệt độ, mưa, độ ẩm, gió.
- Mốc giờ hiện tại được highlight.

Frame 2: Tab 7 ngày.
- Danh sách/bảng 7 ngày.
- Mỗi ngày có thứ/ngày, trạng thái, nhiệt độ cao/thấp, xác suất mưa, độ ẩm, gió, độ tin cậy.

Frame 3: Đối chiếu hôm qua.
- Bảng so sánh Hôm qua / Hôm nay / Xu hướng.
- Có mini chart hoặc delta badge.

Frame 4: Chọn vị trí thủ công.
- Card "Chọn vị trí dự báo".
- Button "Dùng vị trí hiện tại".
- Search input "Nhập tên tỉnh, thành phố, xã/phường".
- Suggestion list 5 dòng.

Bắt buộc không để card, tab, timeline, bảng hoặc text overlap.
Nếu không đủ chỗ, giảm số item mẫu và dùng scroll ngang cho timeline.
```

## Frame cần tạo

| Frame | Kích thước |
| --- | --- |
| `M2 / Desktop / Dự báo / Chọn vị trí thủ công` | 1440 x 1024 |
| `M2 / Desktop / Dự báo / Tab theo giờ` | 1440 x 1024 |
| `M2 / Desktop / Dự báo / Tab 7 ngày` | 1440 x 1024 |
| `M2 / Desktop / Dự báo / Đối chiếu hôm qua` | 1440 x 1024 |

## Dữ liệu mẫu

| Thành phần | Nội dung |
| --- | --- |
| Vị trí | Hà Nội |
| Nhiệt độ hiện tại | 32°C |
| Trạng thái | Có mưa rải rác |
| Gió | 18 km/h |
| Độ ẩm | 76% |
| UV | 6 |

## Microcopy

| Ngữ cảnh | Copy |
| --- | --- |
| Chọn vị trí | Chọn vị trí dự báo |
| GPS | Dùng vị trí hiện tại |
| Search | Nhập tên tỉnh, thành phố, xã/phường |
| Ngoài phạm vi | Hệ thống hiện chỉ hỗ trợ dự báo trong phạm vi Việt Nam |
| Không có dữ liệu | Chưa có dữ liệu dự báo cho vị trí này |
| Không có đối chiếu | Chưa có dữ liệu đối chiếu cho khu vực này |


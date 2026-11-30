# 04 - Stitch prompt: M3 Mô phỏng what-if

## Prompt dán vào Stitch

```text
Dựa trên brief UI/UX Digital Twin Thời tiết, chỉ thiết kế module M3 "Mô phỏng what-if".
Đây là màn hình cho Nhà nghiên cứu khí tượng và Quản trị viên.
Không thiết kế module bản đồ realtime, dự báo, dữ liệu AI hoặc tài khoản.

Frame desktop 1440x1024.
Ngôn ngữ UI: tiếng Việt.
Tone sáng nhưng có nhãn rõ để phân biệt dữ liệu mô phỏng với dữ liệu thực tế.

Bố cục màn hình Tạo kịch bản:
- Header 64px, sidebar 248px.
- Content chia 2 cột:
  - Panel thiết lập bên trái rộng 360px.
  - MapCanvas bên phải chiếm phần còn lại.
- Panel và map không được overlap.
- Panel có scroll nội bộ nếu nội dung dài.

Panel thiết lập gồm:
- Title: "Tạo kịch bản giả định"
- Tên kịch bản
- Ghi chú
- Thời điểm bắt đầu
- Chọn vùng khí tượng
- Baseline: nhiệt độ, độ ẩm, áp suất, gió, mưa
- Điều chỉnh chỉ số bằng slider + input số
- Button primary "Chạy mô phỏng"

MapCanvas simulation edit gồm:
- DrawingToolbar: chọn vùng khí tượng, chọn tỉnh/thành, vẽ polygon, marker bán kính, undo, xóa vùng.
- Vùng đang chọn được highlight.
- Popup chỉnh nhanh chỉ số trên vùng nếu có.

Thiết kế các frame riêng:
1. Tạo kịch bản / Empty: chưa chọn vùng.
2. Tạo kịch bản / Đã chọn vùng: có baseline và slider.
3. Tạo kịch bản / Validate lỗi.
4. Mô phỏng / Đang xử lý.
5. Kết quả mô phỏng.
6. Danh sách phiên mô phỏng.
7. So sánh thực tế.

Kết quả mô phỏng:
- Có badge cố định: "Kết quả mô phỏng giả định - không phải dữ liệu quan trắc thực tế".
- Có thông tin phiên SIM-2026-0001.
- Có timeline slider 0h -> 24h.
- Có map heatmap kết quả AI.
- Có legend và popup chỉ số dự đoán.

Bảng danh sách phiên chỉ dùng tối đa 5 dòng mẫu, có pagination.
Bắt buộc không để panel, map, popup, slider, bảng hoặc badge overlap.
```

## Frame cần tạo

| Frame | Kích thước |
| --- | --- |
| `M3 / Desktop / Tạo kịch bản / Empty` | 1440 x 1024 |
| `M3 / Desktop / Tạo kịch bản / Đã chọn vùng` | 1440 x 1024 |
| `M3 / Desktop / Tạo kịch bản / Validate lỗi` | 1440 x 1024 |
| `M3 / Desktop / Mô phỏng / Đang xử lý` | 1440 x 1024 |
| `M3 / Desktop / Kết quả mô phỏng` | 1440 x 1024 |
| `M3 / Desktop / Danh sách phiên` | 1440 x 1024 |
| `M3 / Desktop / So sánh thực tế` | 1440 x 1024 |

## Validation copy

| Trường | Lỗi |
| --- | --- |
| Độ ẩm | Độ ẩm không được vượt quá 100% |
| Tốc độ gió | Tốc độ gió không hợp lệ |
| Polygon | Vùng vẽ chưa hợp lệ |
| Ngoài phạm vi | Vùng mô phỏng nằm ngoài phạm vi hỗ trợ |
| Chưa chọn vùng | Vui lòng chọn vùng áp dụng kịch bản |

## Prototype

```text
Tạo kịch bản / Empty
-> Click vẽ polygon
-> Tạo kịch bản / Đã chọn vùng
-> Click Chạy mô phỏng
-> Mô phỏng / Đang xử lý
-> Kết quả mô phỏng
-> Click So sánh
-> So sánh thực tế
```


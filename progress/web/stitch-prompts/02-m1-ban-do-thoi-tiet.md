# 02 - Stitch prompt: M1 Bản đồ thời tiết realtime

## Prompt dán vào Stitch

```text
Dựa trên brief UI/UX Digital Twin Thời tiết, chỉ thiết kế màn hình M1 "Bản đồ thời tiết realtime".
Không thiết kế các module khác.

Frame desktop 1440x1024.
Ngôn ngữ UI: tiếng Việt.
Tone sáng, dashboard nghiệp vụ.

Bố cục bắt buộc:
- Header cao 64px.
- Sidebar trái rộng 248px.
- Content area còn lại là MapCanvas, không bị sidebar hoặc header đè lên.
- MapCanvas chiếm toàn bộ chiều cao còn lại dưới header.
- Panel "Lớp thời tiết" nằm trong sidebar, không đè lên bản đồ.
- WeatherLegend nổi ở góc dưới trái của map, kích thước gọn.
- MapToolbar nổi ở góc phải của map, gồm zoom in, zoom out, định vị, reset.
- Popup chỉ số chỉ xuất hiện khi click vùng, nằm trên map nhưng không che legend và toolbar.

Nội dung sidebar:
- Tiêu đề: "Lớp thời tiết"
- Radio/segmented options: Mây, Gió, Nhiệt độ, Lượng mưa
- Text: "Cập nhật lần cuối: 10:00, 24/08/2026"

Header:
- Title: "Bản đồ thời tiết"
- Search: "Tìm tỉnh, thành phố hoặc khu vực"
- Badge: "Dữ liệu đang đồng bộ"
- Chuông thông báo
- Avatar người dùng

Popup chỉ số vùng:
- Tên vùng: "Quận Ba Đình, Hà Nội"
- Dữ liệu lúc 10:00, 24/08/2026
- Nhiệt độ 32°C
- Độ ẩm 76%
- UV 6
- Áp suất 1008 hPa
- Gió 18 km/h, hướng Đông Bắc
- Lượng mưa 2.4 mm

Thiết kế thêm các state nhỏ trong cùng page nhưng tách frame:
1. Normal
2. Popup chỉ số
3. Mất kết nối dữ liệu
4. Thiếu dữ liệu vùng

Bắt buộc không để text, sidebar, popup, legend, toolbar hoặc map overlay chồng chéo nhau.
Dùng grid/auto-layout, spacing tối thiểu 16px.
```

## Frame cần tạo

| Frame | Kích thước |
| --- | --- |
| `M1 / Desktop / Bản đồ realtime / Normal` | 1440 x 1024 |
| `M1 / Desktop / Bản đồ realtime / Popup chỉ số` | 1440 x 1024 |
| `M1 / Desktop / Bản đồ realtime / Mất kết nối dữ liệu` | 1440 x 1024 |
| `M1 / Desktop / Bản đồ realtime / Thiếu dữ liệu vùng` | 1440 x 1024 |

## Microcopy

| Ngữ cảnh | Copy |
| --- | --- |
| Loading | Đang tải dữ liệu thời tiết... |
| Realtime live | Dữ liệu đang đồng bộ |
| Realtime lost | Mất kết nối dữ liệu |
| Retry | Thử lại |
| No layer data | Không có dữ liệu cho lớp này tại khu vực hiện tại |
| Partial data | Một số chỉ số chưa có dữ liệu |

## Prototype

```text
Normal
-> Click "Gió"
-> Normal với legend Gió
-> Click Hà Nội trên map
-> Popup chỉ số
-> Click "Thử lại" ở state mất kết nối
-> Normal
```


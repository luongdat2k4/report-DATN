# 07 - M3 Tạo kịch bản mô phỏng what-if

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Cho Nhà nghiên cứu khí tượng hoặc Quản trị viên tạo kịch bản giả định bằng cách chọn/vẽ vùng và điều chỉnh chỉ số khí tượng.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M3 / Desktop / Tạo kịch bản / Empty` | 1440 x 1024 |
| `M3 / Desktop / Tạo kịch bản / Đã chọn vùng` | 1440 x 1024 |
| `M3 / Desktop / Tạo kịch bản / Validate lỗi` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Mô phỏng |
| Topbar title | Mô phỏng what-if |
| Topbar search | Tìm phiên mô phỏng hoặc khu vực |
| Content subnav | Tabs: Tạo kịch bản active, Kết quả, Danh sách phiên, So sánh thực tế |
| Liên kết chính | Tab Danh sách phiên mở `M3 / Desktop / Danh sách phiên`; khi chạy xong chuyển tới `M3 / Desktop / Kết quả mô phỏng` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header và tabs trong content | Tạo kịch bản, Kết quả, Danh sách phiên, So sánh thực tế |
| Panel trái trong content | Form kịch bản, baseline, slider điều chỉnh; đây là panel nghiệp vụ, không phải sidebar app |
| Map phải trong content | Vùng khí tượng, ranh giới hành chính, drawing toolbar |
| Popup map | Chỉnh nhanh chỉ số trên vùng đã chọn |
| Action bar | Chạy mô phỏng |

## Form

| Field | UI |
| --- | --- |
| Tên kịch bản | Text input |
| Ghi chú | Textarea |
| Thời điểm bắt đầu | Date time picker |
| Vùng áp dụng | Select vùng khí tượng hoặc vùng vẽ |
| Nhiệt độ | Slider + input số |
| Độ ẩm | Slider + input số |
| Áp suất | Input/stepper |
| Tốc độ gió | Slider + input số |
| Hướng gió | Select/compass |
| Lượng mưa | Slider + input số |

## Copy

```text
Tạo kịch bản giả định
Chọn hoặc vẽ một vùng trên bản đồ để bắt đầu
Giá trị hiện tại
Điều chỉnh chỉ số
Chạy mô phỏng
```

## Validation

| Trường | Lỗi |
| --- | --- |
| Chưa chọn vùng | Vui lòng chọn vùng áp dụng kịch bản |
| Độ ẩm > 100% | Độ ẩm không được vượt quá 100% |
| Gió âm | Tốc độ gió không hợp lệ |
| Polygon lỗi | Vùng vẽ chưa hợp lệ |
| Ngoài phạm vi | Vùng mô phỏng nằm ngoài phạm vi hỗ trợ |

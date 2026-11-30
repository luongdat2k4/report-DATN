# 05 - Stitch prompt: M5 Dữ liệu & AI

## Prompt dán vào Stitch

```text
Dựa trên brief UI/UX Digital Twin Thời tiết, chỉ thiết kế module M5 "Dữ liệu & AI".
Không thiết kế bản đồ realtime, dự báo, mô phỏng hoặc cài đặt tài khoản.

Frame desktop 1440x1024.
Ngôn ngữ UI: tiếng Việt.
Tone sáng, nghiệp vụ, ưu tiên bảng dễ đọc.

Bố cục chung:
- Header 64px, sidebar 248px.
- Content padding 24px.
- Page header có title và action nếu cần.
- Filter bar nằm trên bảng.
- Bảng nằm trong container riêng có chiều cao cố định, tối đa 5 dòng mẫu, có pagination.
- Drawer chi tiết rộng 420px nếu cần xem bản ghi.

Thiết kế các frame riêng:
1. Dữ liệu đầu vào.
2. Chi tiết dữ liệu ảnh bằng drawer.
3. Tra cứu dữ liệu.
4. Xuất Excel / Không có dữ liệu.
5. Xuất Excel / Đang tạo file.
6. Model AI / Researcher chỉ xem.
7. Model AI / Admin có nút kích hoạt.
8. Nguồn dữ liệu.
9. Modal xác nhận tạm ngừng nguồn.

Dữ liệu đầu vào:
- Metric row: Bản ghi mới, Lỗi đồng bộ, Nguồn hoạt động, Đang chờ xử lý.
- Filter: Nguồn, Loại dữ liệu, Trạng thái.
- Table columns: Nguồn, Loại dữ liệu, Khu vực, Thu thập lúc, Trạng thái, Thao tác.

Tra cứu dữ liệu:
- Filter: Khoảng thời gian, Khu vực, Nguồn dữ liệu, Loại chỉ số, Trạng thái.
- Button "Tra cứu", button "Xuất Excel".
- States: chưa lọc, loading, có dữ liệu, không có dữ liệu, query quá rộng.

Model AI:
- Table columns: Tên model, Mục đích, Phiên bản, Trạng thái, Triển khai, Changelog, Thao tác.
- Admin có action "Kích hoạt".
- Researcher chỉ có "Xem".

Nguồn dữ liệu:
- Table columns: Nguồn, Loại, Kết nối, Tần suất, Phạm vi, Trạng thái, Đồng bộ cuối, Thao tác.
- Actions: Thêm nguồn dữ liệu, Sửa cấu hình, Kiểm tra kết nối, Tạm ngừng.
- API key phải che dạng "••••••89".

Bắt buộc không để bảng, filter, drawer, modal hoặc toast overlap.
Text dài trong table phải truncate + tooltip.
```

## Frame cần tạo

| Frame | Kích thước |
| --- | --- |
| `M5 / Desktop / Dữ liệu đầu vào` | 1440 x 1024 |
| `M5 / Desktop / Chi tiết dữ liệu ảnh` | 1440 x 1024 |
| `M5 / Desktop / Tra cứu dữ liệu` | 1440 x 1024 |
| `M5 / Desktop / Xuất Excel / Empty` | 1440 x 1024 |
| `M5 / Desktop / Xuất Excel / Đang tạo file` | 1440 x 1024 |
| `M5 / Desktop / Model AI / Researcher` | 1440 x 1024 |
| `M5 / Desktop / Model AI / Admin` | 1440 x 1024 |
| `M5 / Desktop / Nguồn dữ liệu` | 1440 x 1024 |
| `M5 / Desktop / Tạm ngừng nguồn / Confirm` | 560 x auto |

## Microcopy

| Ngữ cảnh | Copy |
| --- | --- |
| Chưa lọc | Thiết lập bộ lọc để tra cứu dữ liệu |
| Không có dữ liệu | Không có dữ liệu phù hợp với điều kiện tra cứu |
| Query rộng | Bộ lọc hiện tại có thể trả về quá nhiều dữ liệu |
| Export empty | Không có dữ liệu để xuất |
| Export processing | File đang được tạo. Bạn sẽ nhận thông báo khi hoàn tất. |
| Export ready | File Excel đã sẵn sàng |
| Activate model | Kích hoạt model AI? |
| Pause source | Tạm ngừng nguồn dữ liệu? |


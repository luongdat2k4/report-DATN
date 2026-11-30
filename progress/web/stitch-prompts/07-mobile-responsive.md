# 07 - Stitch prompt: Mobile responsive

## Prompt dán vào Stitch

```text
Dựa trên brief UI/UX Digital Twin Thời tiết, chỉ thiết kế responsive mobile cho các màn hình chính.
Không dùng sidebar desktop trên mobile.

Frame mobile 390x844.
Ngôn ngữ UI: tiếng Việt.
Tone sáng, thao tác dễ bằng ngón tay.

Bố cục mobile chung:
- Top bar cao 56px.
- Bottom navigation cao 64px.
- Content một cột, padding 16px.
- Card cách nhau 12-16px.
- Không có component nào overlap.
- Không ép bảng desktop vào mobile; chuyển bảng thành list card.
- Các filter/layer dùng bottom sheet hoặc drawer.
- Text tiếng Việt dài wrap tối đa 2 dòng hoặc truncate.

Thiết kế các frame:
1. Mobile / Bản đồ realtime.
2. Mobile / Bản đồ realtime / Layer bottom sheet.
3. Mobile / Dự báo theo vị trí.
4. Mobile / Dự báo / Tab theo giờ.
5. Mobile / Danh sách phiên mô phỏng.
6. Mobile / Kết quả mô phỏng.
7. Mobile / Tra cứu dữ liệu dạng list.
8. Mobile / Filter bottom sheet.
9. Mobile / Tài khoản & cài đặt.

Mobile bản đồ:
- Map fullscreen dưới top bar.
- Button layer mở bottom sheet.
- Legend gọn trong bottom sheet hoặc chip nổi.
- Popup chỉ số dạng bottom sheet, không đè lên toolbar.

Mobile dự báo:
- Summary card trên cùng.
- Tabs horizontal.
- Timeline cuộn ngang.
- Daily forecast dạng card dọc.

Mobile mô phỏng:
- Ưu tiên danh sách phiên và xem kết quả.
- Với vẽ polygon, hiển thị gợi ý "Nên dùng desktop để vẽ vùng chính xác hơn".

Mobile dữ liệu:
- Filter mở bằng bottom sheet.
- Kết quả dạng list card, không dùng table nhiều cột.

Bắt buộc kiểm tra không có text, card, bottom nav, top bar, sheet hoặc popup overlap.
```

## Frame cần tạo

| Frame | Kích thước |
| --- | --- |
| `Mobile / Bản đồ realtime` | 390 x 844 |
| `Mobile / Bản đồ realtime / Layer bottom sheet` | 390 x 844 |
| `Mobile / Dự báo theo vị trí` | 390 x 844 |
| `Mobile / Dự báo / Tab theo giờ` | 390 x 844 |
| `Mobile / Danh sách phiên mô phỏng` | 390 x 844 |
| `Mobile / Kết quả mô phỏng` | 390 x 844 |
| `Mobile / Tra cứu dữ liệu dạng list` | 390 x 844 |
| `Mobile / Filter bottom sheet` | 390 x 844 |
| `Mobile / Tài khoản & cài đặt` | 390 x 844 |


# 01 - Stitch prompt: App Shell và Design System

## Prompt dán vào Stitch

```text
Thiết kế UI/UX cho web app dashboard tiếng Việt tên "Digital Twin Thời tiết".
Chỉ thiết kế App Shell và Design System, không thiết kế màn hình nghiệp vụ chi tiết.

Frame desktop 1440x1024.
Tone màu sáng, sạch, hiện đại, phù hợp hệ thống dữ liệu khí tượng.

Bố cục desktop:
- Header cao 64px, nằm trên cùng, full width.
- Sidebar trái rộng 248px, nằm dưới header hoặc full height tùy thiết kế nhưng không chồng lên content.
- Content area bắt đầu sau sidebar và sau header.
- Nền app #F7FAFC, panel trắng #FFFFFF, viền #DCE7EF.

Header gồm:
- Tên màn hình bên trái.
- Ô tìm kiếm ở giữa: "Tìm địa điểm, dữ liệu hoặc phiên mô phỏng".
- Bên phải: badge trạng thái dữ liệu, chuông thông báo, avatar người dùng.

Sidebar gồm menu:
- Bản đồ
- Dự báo
- Mô phỏng
- Dữ liệu & AI
- Thông báo
- Tài khoản
- Quản trị

Tạo component variants:
- Button: primary, secondary, ghost, danger, disabled, loading.
- Text input: default, focus, error, disabled.
- Search input: default, suggestion-open, no-result.
- Status badge: success, warning, danger, info, neutral.
- Tabs: desktop và mobile.
- Data table: default, loading, empty, paginated.
- Modal xác nhận.
- Toast.
- Empty state.

Bắt buộc không để bất kỳ component nào overlap.
Dùng Auto Layout hoặc grid rõ ràng.
Spacing tối thiểu 16px giữa các section.
Text tiếng Việt dài phải wrap hoặc truncate.
```

## Design tokens

| Token | Hex |
| --- | --- |
| Nền ứng dụng | `#F7FAFC` |
| Bề mặt chính | `#FFFFFF` |
| Nền phụ | `#EEF6F8` |
| Viền | `#DCE7EF` |
| Chữ chính | `#102A43` |
| Chữ phụ | `#627D98` |
| Primary | `#0EA5A4` |
| Secondary | `#2563EB` |
| Success | `#16A34A` |
| Warning | `#F59E0B` |
| Danger | `#DC2626` |

## Frame cần tạo

| Frame | Kích thước |
| --- | --- |
| `App Shell / Desktop / Default` | 1440 x 1024 |
| `App Shell / Desktop / Realtime warning` | 1440 x 1024 |
| `App Shell / Desktop / Realtime error` | 1440 x 1024 |
| `Components / Desktop / Library` | 1440 x auto |


# 00 - Danh sách màn hình UI/UX

Thư mục này chứa nội dung cần thiết cho từng màn hình để đưa vào Stitch hoặc Figma khi thiết kế chi tiết.

## Quy chuẩn màu và font dùng chung

Luôn dán phần này kèm mỗi prompt màn hình để Stitch giữ cùng một visual style.

```text
Tone giao diện: sáng, sạch, hiện đại, kiểu dashboard nghiệp vụ khí tượng.
Không dùng nền tối, không dùng gradient tím/xanh đậm làm theme chính, không dùng màu quá rực cho UI nền.

Font chính: Be Vietnam Pro. Nếu không có thì dùng Inter hoặc system-ui.
Toàn bộ text UI là tiếng Việt.

Màu nền ứng dụng: #F7FAFC.
Màu panel/card/form: #FFFFFF.
Màu nền phụ/hover nhẹ: #EEF6F8.
Màu viền: #DCE7EF.
Màu chữ chính: #102A43.
Màu chữ phụ: #627D98.
Màu chữ muted/placeholder: #9FB3C8.
Màu primary: #0EA5A4.
Màu secondary/link: #2563EB.
Màu success: #16A34A.
Màu warning: #F59E0B.
Màu danger/error: #DC2626.
Màu info: #0284C7.

Radius card/panel/input/button: 8px hoặc nhỏ hơn.
Spacing theo hệ 4px, ưu tiên 16px giữa các component và 24px giữa các section.
Không để layout dùng nhiều palette khác nhau giữa các màn.
```

## Quy chuẩn App Shell dùng chung

Luôn dán phần này kèm mỗi prompt màn hình để Stitch hiểu rằng các màn hình là những trạng thái khác nhau của **cùng một web app**, không phải các landing page hay dashboard rời rạc.

```text
Tất cả màn desktop phải dùng chung App Shell:
- Frame desktop 1440x1024.
- Topbar cố định cao 64px ở trên cùng.
- Sidebar cố định rộng 248px ở bên trái, bắt đầu dưới topbar.
- Content area bắt đầu tại x=248, y=64, chiếm phần còn lại của viewport.
- Không tạo sidebar riêng, drawer trái riêng, menu trái riêng hoặc layout navigation khác cho từng màn.
- Sidebar luôn dùng cùng danh sách menu chính: Bản đồ, Dự báo, Mô phỏng, Dữ liệu & AI, Thông báo, Tài khoản, Quản trị.
- Chỉ đổi trạng thái active của menu theo màn hiện tại; vị trí, kích thước, icon và style sidebar giữ nguyên.
- Topbar luôn giữ cùng cấu trúc: tên màn hình hiện tại, search toàn cục, badge realtime, chuông thông báo, avatar.
- Nội dung riêng của từng màn chỉ được đặt trong content area. Nếu cần điều hướng cấp con, dùng tabs hoặc breadcrumb trong PageHeader của content area.
- Các màn trong cùng module phải liên kết bằng tabs/subnav trong content area, không tạo sidebar phụ độc lập.
- Modal, drawer phải là state phủ lên App Shell hiện tại, không thay thế toàn bộ layout.
```

### Active menu và liên kết màn hình

| Nhóm màn hình | Active sidebar item | Điều hướng cấp con trong content |
| --- | --- | --- |
| M1 Bản đồ realtime | Bản đồ | Layer switcher nằm trong content/map overlay, không phải sidebar app |
| M2 Dự báo | Dự báo | Tabs: Chọn vị trí, Theo giờ, 7 ngày, Đối chiếu hôm qua |
| M3 Mô phỏng | Mô phỏng | Tabs/subnav: Tạo kịch bản, Kết quả, Danh sách phiên, So sánh thực tế |
| M5 Dữ liệu & AI | Dữ liệu & AI | Tabs/subnav: Dữ liệu đầu vào, Tra cứu, Model AI, Nguồn dữ liệu |
| M6 Tài khoản | Tài khoản | Tabs/subnav: Thông tin, Đổi mật khẩu, Tùy chọn, Thông báo |
| M6 Quản trị | Quản trị | Tabs/subnav: Người dùng, Lịch sử thao tác hệ thống |

## Cách dùng

1. Chọn đúng file màn hình cần gen.
2. Copy phần mục tiêu, layout, thành phần UI, dữ liệu mẫu và state vào Stitch.
3. Dán kèm quy chuẩn màu/font và quy chuẩn App Shell dùng chung ở trên.
4. Kiểm tra file màn hình đã ghi đúng active sidebar item và tabs/subnav cấp con.
5. Dán thêm guardrails chống overlap từ `../stitch-prompts/00-huong-dan-su-dung-stitch.md`.
6. Chỉ gen một màn hoặc một state trong mỗi lượt.

## Danh sách file

| File | Màn hình |
| --- | --- |
| `01-app-shell.md` | Khung ứng dụng: sidebar, topbar, navigation |
| `02-m1-ban-do-realtime.md` | Bản đồ thời tiết realtime |
| `03-m2-chon-vi-tri.md` | Chọn và tìm vị trí dự báo |
| `04-m2-du-bao-theo-gio.md` | Dự báo theo giờ |
| `05-m2-du-bao-7-ngay.md` | Dự báo 7/10 ngày |
| `06-m2-doi-chieu-hom-qua.md` | Đối chiếu dữ liệu hôm qua |
| `07-m3-tao-kich-ban.md` | Tạo kịch bản mô phỏng what-if |
| `08-m3-ket-qua-mo-phong.md` | Kết quả mô phỏng |
| `09-m3-danh-sach-phien.md` | Danh sách phiên mô phỏng |
| `10-m3-so-sanh-thuc-te.md` | So sánh mô phỏng với thực tế |
| `11-m5-du-lieu-dau-vao.md` | Theo dõi dữ liệu đầu vào |
| `12-m5-tra-cuu-xuat-excel.md` | Tra cứu dữ liệu và xuất Excel |
| `13-m5-model-ai.md` | Quản lý phiên bản model AI |
| `14-m5-nguon-du-lieu.md` | Quản lý nguồn dữ liệu khí tượng |
| `15-m6-tai-khoan-mat-khau.md` | Thông tin tài khoản và đổi mật khẩu |
| `16-m6-tuy-chon-thong-bao.md` | Tùy chọn cá nhân và thông báo |
| `17-m6-quan-tri-nguoi-dung-audit.md` | Quản lý người dùng và audit log |

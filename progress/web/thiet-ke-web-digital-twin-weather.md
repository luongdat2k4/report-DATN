# Tài liệu thiết kế UI/UX cho Figma - Web Digital Twin thời tiết

## 1. Mục đích tài liệu

Tài liệu này dùng làm brief để dựng thiết kế trên Figma cho ứng dụng web **Digital Twin - Dự báo & Mô phỏng thời tiết theo thời gian thực bằng AI đa mô thức**.

Thiết kế cần thể hiện đầy đủ chức năng trong tài liệu nghiệp vụ:

| Module | Phạm vi trong Figma |
| --- | --- |
| Module 1 | Bản đồ thời tiết realtime, đổi lớp, zoom theo hành chính, popup chỉ số, heatmap |
| Module 2 | Dự báo theo vị trí, tìm địa điểm, dự báo theo giờ, dự báo ngày, đối chiếu hôm qua |
| Module 3 | Mô phỏng what-if, chọn/vẽ vùng, chỉnh chỉ số, kết quả mô phỏng, lưu phiên, so sánh thực tế |
| Module 4 | Chatbot tạm hoãn, chỉ tạo frame placeholder nếu cần |
| Module 5 | Theo dõi dữ liệu đầu vào, tra cứu dữ liệu, xuất Excel, model AI, nguồn dữ liệu |
| Module 6 | Tài khoản, mật khẩu, vai trò, cài đặt cá nhân, thông báo, lịch sử thao tác |

Ngôn ngữ chính trên toàn bộ UI là **tiếng Việt**. Tone màu tổng thể là **sáng, sạch, hiện đại, thiên về dashboard nghiệp vụ**.

## 2. Cấu trúc file Figma đề xuất

Tạo các page trong Figma như sau:

```text
01 - Design Tokens
02 - Components
03 - App Shell
04 - Bản đồ thời tiết
05 - Dự báo theo vị trí
06 - Mô phỏng what-if
07 - Dữ liệu & AI
08 - Người dùng & Cài đặt
09 - Prototype Flows
10 - Responsive Mobile
```

Mỗi page nên có frame ghi chú ngắn ở đầu trang để giải thích phạm vi. Các frame màn hình chính đặt tên theo format:

```text
[Module] / [Desktop|Mobile] / [Tên màn hình] / [State nếu có]
```

Ví dụ:

```text
M1 / Desktop / Bản đồ realtime / Normal
M1 / Desktop / Bản đồ realtime / Mất kết nối dữ liệu
M3 / Desktop / Tạo kịch bản / Đang chạy mô phỏng
M5 / Desktop / Xuất Excel / Job đang xử lý
```

## 3. Frame và breakpoint

| Loại frame | Kích thước Figma | Ghi chú |
| --- | --- | --- |
| Desktop chính | 1440 x 1024 | Dùng cho toàn bộ màn hình nghiệp vụ chính |
| Desktop rộng | 1728 x 1117 | Kiểm tra bản đồ/dashboard nhiều cột |
| Mobile | 390 x 844 | Mobile phổ biến |
| Mobile nhỏ | 360 x 800 | Kiểm tra text tiếng Việt dài |
| Modal | 560 x auto | Xác nhận, form nhỏ, cảnh báo |
| Drawer phải | 420 x 1024 | Chi tiết bản ghi, bộ lọc |
| Bottom sheet | 390 x auto | Layer switcher, filter, chọn vùng |

Layout grid desktop: 12 cột, margin 24px, gutter 16px, header 64px, sidebar 248px expanded hoặc 72px collapsed.

Layout grid mobile: 4 cột, margin 16px, gutter 12px, top bar 56px, bottom nav 64px.

## 3.1. App shell thống nhất giữa các màn hình

Toàn bộ màn desktop phải là các trạng thái khác nhau của **cùng một App Shell**, không phải các layout độc lập. Khi dựng Figma hoặc gen bằng Stitch, cần tạo `03 - App Shell` trước rồi dùng lại shell đó cho từng frame nghiệp vụ.

| Thành phần | Quy tắc thống nhất |
| --- | --- |
| Topbar | Luôn cao 64px, full width, giữ cùng vị trí và cấu trúc: title màn hình, search toàn cục, badge realtime, chuông, avatar |
| Sidebar | Luôn rộng 248px ở desktop, bắt đầu dưới topbar, dùng cùng danh sách menu chính và chỉ đổi item active |
| Content area | Bắt đầu sau sidebar và sau topbar; mọi nội dung riêng của từng màn chỉ đặt trong vùng này |
| Navigation cấp con | Dùng tabs, breadcrumb hoặc subnav trong content area; không tạo thêm sidebar riêng cho từng màn |
| Panel nghiệp vụ | Panel lớp bản đồ, panel tham số mô phỏng, filter drawer là nội dung nghiệp vụ; không được dùng như navigation app |
| Modal/drawer | Là state phủ lên App Shell hiện tại, không thay thế toàn bộ layout |

Danh sách menu chính dùng chung:

```text
Bản đồ
Dự báo
Mô phỏng
Dữ liệu & AI
Thông báo
Tài khoản
Quản trị
```

Active menu theo module:

| Module/màn hình | Active sidebar item | Điều hướng cấp con |
| --- | --- | --- |
| M1 Bản đồ realtime | Bản đồ | Layer switcher trong map/content |
| M2 Dự báo | Dự báo | Chọn vị trí, Theo giờ, 7 ngày, Đối chiếu hôm qua |
| M3 Mô phỏng | Mô phỏng | Tạo kịch bản, Kết quả, Danh sách phiên, So sánh thực tế |
| M5 Dữ liệu & AI | Dữ liệu & AI | Dữ liệu đầu vào, Tra cứu, Model AI, Nguồn dữ liệu |
| M6 Tài khoản/Thông báo | Tài khoản hoặc Thông báo | Thông tin, Đổi mật khẩu, Tùy chọn, Thông báo |
| M6 Quản trị | Quản trị | Người dùng, Lịch sử thao tác hệ thống |

## 3.4. Guardrails riêng khi gen bằng Stitch

Khi đưa tài liệu này vào Stitch, cần thêm các ràng buộc sau vào prompt để tránh lỗi layout bị trồng chéo, ghi đè chữ, panel đè lên bản đồ hoặc bảng vượt khỏi frame.

### Prompt bổ sung nên dán vào Stitch

```text
Hãy tạo UI/UX dạng dashboard web app tiếng Việt, tone sáng. Bắt buộc tuân thủ các ràng buộc layout sau:

1. Không để bất kỳ text, card, bảng, popup, button, header, sidebar hoặc panel nào chồng lên nhau.
2. Tất cả frame desktop dùng kích thước 1440x1024, header cao 64px, sidebar rộng 248px, content bắt đầu sau sidebar và sau header.
3. Tất cả màn hình dùng cùng một sidebar menu chính; không tạo sidebar riêng, menu trái riêng hoặc drawer trái riêng cho từng màn.
4. Chỉ đổi active menu item, topbar title và content area theo màn hiện tại. Điều hướng cấp con phải dùng tabs/subnav trong content area.
5. Dùng Auto Layout hoặc grid rõ ràng cho mọi container. Mỗi section có spacing tối thiểu 16px, mỗi card/panel có padding tối thiểu 16px.
6. Không đặt quá nhiều nội dung vào một frame. Nếu màn hình có nhiều chức năng, chia thành tab, drawer, modal hoặc frame state riêng.
7. Bảng dữ liệu phải nằm trong container có chiều cao cố định và có pagination hoặc scroll nội bộ. Không để bảng kéo dài đè lên footer hoặc section sau.
8. Text tiếng Việt dài phải được wrap tối đa 2 dòng trong card/table. Nếu vẫn dài, dùng truncate + tooltip.
9. MapCanvas phải là vùng riêng biệt, không bị panel che trừ các overlay có chủ đích như legend, popup, toolbar. Overlay trên map phải có z-index/placement rõ ràng.
10. Trên mobile, không cố nhét layout desktop. Dùng bottom sheet cho layer/filter, card dọc cho bảng, và bottom navigation.
11. Ưu tiên thiết kế từng màn hình chính riêng biệt thay vì tạo một màn hình chứa toàn bộ module.
12. Nếu không đủ không gian, hãy giảm số lượng row mẫu, dùng placeholder hoặc empty state thay vì ép tất cả nội dung vào một frame.
```

### Thứ tự gen khuyến nghị

Không nên yêu cầu Stitch gen toàn bộ hệ thống trong một lần. Nên chia thành từng prompt nhỏ:

| Lần gen | Nội dung | Lý do |
| --- | --- | --- |
| 1 | Design tokens + component library | Có nền component ổn trước |
| 2 | App shell desktop + mobile | Khóa header/sidebar/bottom nav |
| 3 | M1 Bản đồ thời tiết | Màn hình map cần layout riêng |
| 4 | M2 Dự báo theo vị trí | Tabs và forecast cards |
| 5 | M3 Mô phỏng what-if | Panel + map + states phức tạp |
| 6 | M5 Dữ liệu & AI | Bảng, filter, drawer, modal |
| 7 | M6 Người dùng & cài đặt | Form, notification, audit log |

### Quy tắc chống overlap cho từng loại màn hình

| Loại màn hình | Ràng buộc cần ghi rõ cho Stitch |
| --- | --- |
| Map dashboard | Sidebar và panel không được absolute đè lên map; map chiếm phần còn lại của viewport |
| Form | Mỗi field cao tối thiểu 40px, khoảng cách field 16px, lỗi validate nằm dưới field |
| Table | Header cố định, row cao tối thiểu 48px, text truncate, có pagination |
| Modal | Modal nằm giữa màn hình, backdrop riêng, nội dung không vượt 80% chiều cao viewport |
| Drawer | Drawer rộng 420px desktop, full width mobile, nội dung scroll bên trong drawer |
| Tabs | Chỉ hiển thị nội dung của tab active; không render tất cả tab content cùng lúc trong một frame |
| Mobile | Một cột, không dùng sidebar desktop, mỗi card cách nhau 12-16px |

### Dấu hiệu prompt đang quá tải

Nếu Stitch bắt đầu tạo layout chồng chéo, thường là do prompt yêu cầu quá nhiều thứ trong một màn hình. Khi đó hãy tách prompt theo mẫu:

```text
Chỉ thiết kế màn hình [tên màn hình] cho desktop 1440x1024.
Không thiết kế các màn hình khác.
Chỉ hiển thị dữ liệu mẫu 5 dòng.
Dùng tabs/drawer/modal cho nội dung phụ.
Không để component nào overlap.
```

Ví dụ với màn hình dữ liệu:

```text
Chỉ thiết kế màn hình "Tra cứu dữ liệu khí tượng" desktop 1440x1024. Bố cục gồm header, sidebar, filter bar, bảng kết quả 5 dòng, pagination và nút Xuất Excel. Bảng phải nằm trong container riêng, text dài truncate, không có component nào chồng lên nhau.
```

## 4. Design tokens

### 4.1. Màu nền và chữ

| Token | Hex | Dùng cho |
| --- | --- | --- |
| `bg/app` | `#F7FAFC` | Nền ứng dụng |
| `bg/surface` | `#FFFFFF` | Panel, bảng, form |
| `bg/subtle` | `#EEF6F8` | Hover nhẹ, dải phụ |
| `border/default` | `#DCE7EF` | Viền card, input, table |
| `text/primary` | `#102A43` | Tiêu đề, nội dung quan trọng |
| `text/secondary` | `#627D98` | Metadata, mô tả |
| `text/muted` | `#9FB3C8` | Placeholder, disabled |

### 4.2. Màu chức năng

| Token | Hex | Dùng cho |
| --- | --- | --- |
| `brand/primary` | `#0EA5A4` | CTA chính, active nav |
| `brand/secondary` | `#2563EB` | Link, thao tác phụ |
| `status/success` | `#16A34A` | Thành công, nguồn hoạt động |
| `status/warning` | `#F59E0B` | Dữ liệu trễ, cần chú ý |
| `status/danger` | `#DC2626` | Lỗi, mất kết nối, thao tác nhạy cảm |
| `status/info` | `#0284C7` | Thông tin, đang xử lý |

### 4.3. Màu lớp thời tiết

Các màu này dùng riêng cho map overlay/legend, không dùng làm màu UI chính.

| Lớp | Thang màu đề xuất |
| --- | --- |
| Mây | `#D7E3EA` -> `#6B7280` |
| Gió | `#BFE8FF` -> `#2563EB` |
| Nhiệt độ | `#DBEAFE` -> `#F97316` -> `#DC2626` |
| Lượng mưa | `#DCFCE7` -> `#22C55E` -> `#0F766E` |
| Áp suất | `#E0E7FF` -> `#7C3AED` |
| Độ tin cậy thấp | Pattern gạch chéo + opacity 45% |

### 4.4. Typography

Font đề xuất: **Be Vietnam Pro** hoặc **Inter**.

| Style | Size / Line height / Weight | Dùng cho |
| --- | --- | --- |
| `Display/Small` | 32 / 40 / 700 | Số liệu nổi bật |
| `Heading/H1` | 28 / 36 / 700 | Tiêu đề màn hình |
| `Heading/H2` | 22 / 30 / 700 | Tiêu đề khu vực |
| `Heading/H3` | 18 / 26 / 600 | Tiêu đề panel/card |
| `Body/Default` | 15 / 24 / 400 | Nội dung thường |
| `Body/Strong` | 15 / 24 / 600 | Nội dung nhấn |
| `Caption` | 12 / 18 / 500 | Badge, metadata |
| `Table/Header` | 13 / 18 / 600 | Header bảng |

Spacing dùng hệ 4px: 4, 8, 12, 16, 24, 32. Card nghiệp vụ dùng radius tối đa 8px.

## 5. Component library cần dựng

### 5.1. App shell

| Component | Variants |
| --- | --- |
| `Sidebar` | expanded, collapsed, role-user, role-researcher, role-admin |
| `Topbar` | default, with-search, realtime-warning, realtime-error |
| `Breadcrumb` | 1 cấp, 2 cấp, 3 cấp |
| `PageHeader` | title-only, title-action, title-tabs |
| `BottomNav` | mobile-user, mobile-researcher, mobile-admin |

Nhãn menu:

```text
Bản đồ
Dự báo
Mô phỏng
Dữ liệu & AI
Thông báo
Tài khoản
Quản trị
```

### 5.2. Form controls

| Component | States |
| --- | --- |
| `Button` | primary, secondary, ghost, danger, disabled, loading |
| `IconButton` | default, active, disabled, tooltip |
| `TextInput` | default, focus, filled, error, disabled |
| `SearchInput` | default, suggestion-open, no-result |
| `Select` | single, multi, error, disabled |
| `DateRangePicker` | default, selected, error |
| `SegmentedControl` | 2 items, 4 items, scrollable mobile |
| `SliderInput` | normal, warning range, error |
| `Toggle` | on, off, disabled |
| `Checkbox` | checked, unchecked, indeterminate |
| `Tabs` | desktop, mobile |

### 5.3. Data display

| Component | Variants |
| --- | --- |
| `MetricCard` | normal, warning, danger, loading |
| `StatusBadge` | success, warning, danger, info, neutral |
| `DataTable` | default, empty, loading, paginated, selected-row |
| `FilterBar` | collapsed, expanded |
| `Toast` | success, warning, danger, info |
| `EmptyState` | no-data, no-permission, error, coming-soon |
| `ConfirmModal` | warning, danger, info |
| `Drawer` | detail, filter, notification |

### 5.4. Map components

| Component | Variants |
| --- | --- |
| `MapCanvas` | realtime, forecast-context, simulation-edit, simulation-result |
| `LayerSwitcher` | desktop-panel, mobile-bottom-sheet |
| `WeatherLegend` | cloud, wind, temperature, precipitation, pressure |
| `MapToolbar` | zoom, locate, reset, draw |
| `WeatherMetricPopup` | full-data, partial-data, no-data |
| `MapConnectionBadge` | live, delayed, disconnected |
| `DrawingToolbar` | polygon, province-select, marker-radius, undo, delete |
| `TimelineSlider` | 24h simulation, hourly forecast |

## 6. Navigation theo vai trò

| Màn hình | Khách | Người dùng | Nhà nghiên cứu | Quản trị viên |
| --- | --- | --- | --- | --- |
| Bản đồ thời tiết | Có | Có | Có | Có |
| Dự báo theo vị trí | Có hoặc giới hạn | Có | Có | Có |
| Mô phỏng what-if | Không | Không | Có | Có |
| Dữ liệu đầu vào | Không | Không | Có | Có |
| Tra cứu dữ liệu | Không | Không | Có | Có |
| Xuất Excel | Không | Không | Có | Có |
| Model AI | Không | Không | Chỉ xem | Quản lý |
| Nguồn dữ liệu | Không | Không | Không | Có |
| Quản lý người dùng | Không | Không | Không | Có |
| Tài khoản & cài đặt | Không | Có | Có | Có |
| Lịch sử thao tác hệ thống | Không | Không | Không | Có |

## 7. Wireframe chi tiết theo màn hình

## 7.1. M1 - Bản đồ thời tiết realtime

### Frame cần dựng

| Frame | Kích thước | Mục đích |
| --- | --- | --- |
| `M1 / Desktop / Bản đồ realtime / Normal` | 1440 x 1024 | Màn hình chính |
| `M1 / Desktop / Bản đồ realtime / Popup chỉ số` | 1440 x 1024 | Khi click vùng |
| `M1 / Desktop / Bản đồ realtime / Mất kết nối` | 1440 x 1024 | Realtime disconnected |
| `M1 / Desktop / Bản đồ realtime / Thiếu dữ liệu` | 1440 x 1024 | Vùng có gap dữ liệu |
| `M1 / Mobile / Bản đồ realtime` | 390 x 844 | Mobile map |
| `M1 / Mobile / Layer bottom sheet` | 390 x 844 | Đổi lớp trên mobile |

### Layout desktop

```text
┌────────────────────────────────────────────────────────────────────┐
│ Topbar: Bản đồ thời tiết | Tìm địa điểm | Live | Chuông | User      │
├──────────────┬─────────────────────────────────────────────────────┤
│ Sidebar       │ MapCanvas                                           │
│              │                                                     │
│ Lớp thời tiết │ [Heatmap overlay]                                   │
│ ○ Mây         │ [Ranh giới hành chính]                              │
│ ○ Gió         │ [WeatherMetricPopup khi chọn vùng]                  │
│ ● Nhiệt độ    │                                                     │
│ ○ Lượng mưa   │ MapToolbar: + - định vị reset                       │
│              │ WeatherLegend bottom-left                            │
│ Cập nhật lần │                                                     │
│ cuối: 10:00  │                                                     │
└──────────────┴─────────────────────────────────────────────────────┘
```

### Content mẫu

| Thành phần | Copy tiếng Việt |
| --- | --- |
| Tiêu đề | Bản đồ thời tiết |
| Placeholder search | Tìm tỉnh, thành phố hoặc khu vực |
| Layer label | Lớp thời tiết |
| Layers | Mây, Gió, Nhiệt độ, Lượng mưa |
| Timestamp | Cập nhật lần cuối: 10:00, 24/08/2026 |
| Live | Dữ liệu đang đồng bộ |
| Lost | Mất kết nối dữ liệu |
| Retry | Thử lại |
| No layer data | Không có dữ liệu cho lớp này tại khu vực hiện tại |

### Popup chỉ số vùng

| Dòng | Nội dung mẫu |
| --- | --- |
| Tên vùng | Quận Ba Đình, Hà Nội |
| Timestamp | Dữ liệu lúc 10:00, 24/08/2026 |
| Nhiệt độ | 32°C |
| Độ ẩm | 76% |
| Bức xạ/UV | UV 6 |
| Áp suất | 1008 hPa |
| Gió | 18 km/h, hướng Đông Bắc |
| Lượng mưa | 2.4 mm |

Nếu thiếu dữ liệu, hiển thị `--` kèm caption "Chưa có dữ liệu".

### Prototype interaction

| Tương tác | Điều hướng/trạng thái |
| --- | --- |
| Click layer "Gió" | Đổi variant legend và overlay |
| Click tỉnh/thành | Mở `WeatherMetricPopup` |
| Click nút reset | Quay về frame bản đồ toàn quốc |
| Click "Thử lại" | Quay về trạng thái live |
| Mobile click layer | Mở bottom sheet đổi lớp |

## 7.2. M2 - Dự báo theo vị trí

### Frame cần dựng

| Frame | Kích thước | Mục đích |
| --- | --- | --- |
| `M2 / Desktop / Dự báo / Có vị trí mặc định` | 1440 x 1024 | Default forecast |
| `M2 / Desktop / Dự báo / Chọn vị trí thủ công` | 1440 x 1024 | Khi chưa có GPS/default |
| `M2 / Desktop / Dự báo / Tab theo giờ` | 1440 x 1024 | Hourly forecast |
| `M2 / Desktop / Dự báo / Tab 7 ngày` | 1440 x 1024 | Daily forecast |
| `M2 / Desktop / Dự báo / Đối chiếu hôm qua` | 1440 x 1024 | Compare observed |
| `M2 / Mobile / Dự báo` | 390 x 844 | Mobile |

### Layout desktop

```text
┌──────────────────────────────────────────────────────────────┐
│ Topbar: Dự báo theo vị trí | Search địa điểm | User          │
├──────────────────────────────────────────────────────────────┤
│ LocationHeader: Hà Nội | GPS | Đặt làm mặc định              │
├──────────────────────────────────────────────────────────────┤
│ TodaySummary: 32°C | Có mưa rải rác | Gió 18km/h | UV 6      │
├──────────────────────────────────────────────────────────────┤
│ Tabs: Theo giờ | 7 ngày | Đối chiếu hôm qua                  │
├──────────────────────────────────────────────────────────────┤
│ Nội dung tab                                                 │
└──────────────────────────────────────────────────────────────┘
```

### Tab theo giờ

Thiết kế timeline cuộn ngang. Mốc giờ hiện tại được highlight.

| Item | Nội dung |
| --- | --- |
| Giờ | 10:00 |
| Icon | Mưa nhẹ |
| Nhiệt độ | 32°C |
| Mưa | 45% |
| Độ ẩm | 76% |
| Gió | 18 km/h |
| Áp suất | 1008 hPa |
| UV | 6 hoặc `--` |
| Tầm nhìn | 8 km |

### Tab 7 ngày

| Ngày | Thời tiết | Nhiệt độ | Mưa | Độ ẩm | Gió | Độ tin cậy |
| --- | --- | --- | --- | --- | --- | --- |
| Hôm nay | Mưa rải rác | 33° / 26° | 45% | 76% | 18 km/h ĐB | Cao |
| Thứ Ba | Nhiều mây | 34° / 27° | 30% | 72% | 14 km/h | Cao |

Nếu quyết định 10 ngày, đổi tab thành "10 ngày" và tăng số item bằng component list auto-layout.

### Đối chiếu hôm qua

| Chỉ số | Hôm qua | Hôm nay | Xu hướng |
| --- | --- | --- | --- |
| Nhiệt độ | 31°C | 33°C | Tăng 2°C |
| Độ ẩm | 78% | 72% | Giảm 6% |
| Lượng mưa | 12 mm | 4 mm | Giảm 8 mm |
| Gió | 14 km/h | 18 km/h | Tăng 4 km/h |

Empty state: "Chưa có dữ liệu đối chiếu cho khu vực này".

### Chọn vị trí

```text
Card: Chọn vị trí dự báo
Text: Cho phép định vị để xem dự báo tại nơi bạn đang ở, hoặc tìm địa điểm thủ công.
Button primary: Dùng vị trí hiện tại
Search input: Nhập tên tỉnh, thành phố, xã/phường
```

State ngoài Việt Nam:

```text
Hệ thống hiện chỉ hỗ trợ dự báo trong phạm vi Việt Nam.
```

## 7.3. M3 - Mô phỏng what-if

### Frame cần dựng

| Frame | Kích thước | Mục đích |
| --- | --- | --- |
| `M3 / Desktop / Tạo kịch bản / Empty` | 1440 x 1024 | Chưa chọn vùng |
| `M3 / Desktop / Tạo kịch bản / Đã chọn vùng` | 1440 x 1024 | Có baseline |
| `M3 / Desktop / Tạo kịch bản / Vẽ polygon` | 1440 x 1024 | Drawing state |
| `M3 / Desktop / Tạo kịch bản / Validate lỗi` | 1440 x 1024 | Input vượt ngưỡng |
| `M3 / Desktop / Mô phỏng / Đang xử lý` | 1440 x 1024 | Async simulation |
| `M3 / Desktop / Kết quả mô phỏng` | 1440 x 1024 | Result map |
| `M3 / Desktop / Danh sách phiên` | 1440 x 1024 | Saved sessions |
| `M3 / Desktop / So sánh thực tế` | 1440 x 1024 | Evaluation |
| `M3 / Mobile / Danh sách phiên` | 390 x 844 | Mobile priority |

### Layout tạo kịch bản

```text
┌────────────────────────────────────────────────────────────────────┐
│ Topbar: Mô phỏng what-if | Danh sách phiên | User                  │
├────────────────────────────┬───────────────────────────────────────┤
│ Panel thiết lập             │ MapCanvas - Simulation Edit           │
│                             │                                       │
│ Tên kịch bản                │ DrawingToolbar                         │
│ Thời điểm bắt đầu           │ [Chọn vùng khí tượng]                  │
│ Chọn vùng khí tượng         │ [Vẽ polygon / marker bán kính]         │
│ Baseline                    │                                       │
│ Điều chỉnh chỉ số           │ Popup chỉnh nhanh trên vùng            │
│                             │                                       │
│ Button: Chạy mô phỏng       │                                       │
└────────────────────────────┴───────────────────────────────────────┘
```

### Panel thiết lập

| Section | Nội dung |
| --- | --- |
| Thông tin kịch bản | Tên kịch bản, ghi chú, thời điểm bắt đầu |
| Vùng áp dụng | Vùng khí tượng, tỉnh/thành, polygon tự vẽ |
| Baseline | Giá trị hiện tại tại vùng đã chọn |
| Điều chỉnh | Slider/input cho nhiệt độ, độ ẩm, áp suất, gió, mưa |
| Hành động | Chạy mô phỏng, lưu nháp nếu có, hủy |

### Copy tiếng Việt

| Thành phần | Copy |
| --- | --- |
| Title | Tạo kịch bản giả định |
| Empty region | Chọn hoặc vẽ một vùng trên bản đồ để bắt đầu |
| Baseline | Giá trị hiện tại |
| Adjust | Điều chỉnh chỉ số |
| Run | Chạy mô phỏng |
| Running | Đang xử lý mô phỏng |
| Error | Mô phỏng thất bại. Dữ liệu đã nhập vẫn được giữ lại. |
| Result label | Kết quả mô phỏng giả định |

### Validation UI

| Trường | Lỗi hiển thị |
| --- | --- |
| Độ ẩm > 100% | Độ ẩm không được vượt quá 100% |
| Tốc độ gió âm | Tốc độ gió không hợp lệ |
| Polygon tự cắt | Vùng vẽ chưa hợp lệ |
| Ngoài lãnh thổ hỗ trợ | Vùng mô phỏng nằm ngoài phạm vi hỗ trợ |
| Chưa chọn vùng | Vui lòng chọn vùng áp dụng kịch bản |

### Kết quả mô phỏng

```text
┌────────────────────────────────────────────────────────────────────┐
│ Header: SIM-2026-0001 | Kết quả mô phỏng giả định | So sánh        │
├──────────────────────────────┬─────────────────────────────────────┤
│ Thông tin phiên               │ Map kết quả                         │
│ - Người tạo                   │ Heatmap kết quả AI                   │
│ - Model AI                    │ Timeline slider 0h -> 24h            │
│ - Thời điểm chạy              │ Legend                               │
│ - Vùng áp dụng                │ Popup chỉ số dự đoán                 │
│ - Tham số thay đổi            │                                     │
└──────────────────────────────┴─────────────────────────────────────┘
```

Luôn đặt badge nổi bật:

```text
Kết quả mô phỏng giả định - không phải dữ liệu quan trắc thực tế
```

### Danh sách phiên mô phỏng

| Mã phiên | Tên kịch bản | Vùng | Người tạo | Thời điểm | Trạng thái | So sánh | Thao tác |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SIM-2026-0001 | Tăng nhiệt Bắc Bộ | Bắc Bộ | Nguyễn An | 24/08/2026 10:00 | Hoàn tất | Sẵn sàng | Mở |

Actions:

```text
Mở
So sánh
Tạo bản sao kịch bản
Xem ghi chú
```

Phiên hoàn tất không có nút sửa tham số.

## 7.4. M4 - Chatbot tạm hoãn

Không đưa chatbot vào luồng chính.

Nếu cần frame placeholder:

| Frame | Nội dung |
| --- | --- |
| `M4 / Desktop / Chatbot / Tạm hoãn` | Empty state "Chức năng chatbot đang được hoàn thiện" |

## 7.5. M5 - Dữ liệu & AI

### Frame cần dựng

| Frame | Kích thước | Mục đích |
| --- | --- | --- |
| `M5 / Desktop / Dữ liệu đầu vào` | 1440 x 1024 | Ingestion monitoring |
| `M5 / Desktop / Chi tiết dữ liệu ảnh` | 1440 x 1024 | Drawer detail |
| `M5 / Desktop / Tra cứu dữ liệu` | 1440 x 1024 | Filter + result |
| `M5 / Desktop / Xuất Excel / Empty` | 1440 x 1024 | Không có dữ liệu |
| `M5 / Desktop / Xuất Excel / Đang tạo file` | 1440 x 1024 | Export job |
| `M5 / Desktop / Model AI / Researcher` | 1440 x 1024 | Chỉ xem |
| `M5 / Desktop / Model AI / Admin` | 1440 x 1024 | Có kích hoạt |
| `M5 / Desktop / Nguồn dữ liệu` | 1440 x 1024 | Admin quản lý |
| `M5 / Desktop / Tạm ngừng nguồn / Confirm` | 560 x auto | Modal cảnh báo |

### Dữ liệu đầu vào

```text
PageHeader: Dữ liệu đầu vào
Metric row: Bản ghi mới | Lỗi đồng bộ | Nguồn hoạt động | Đang chờ xử lý
FilterBar: Nguồn | Loại dữ liệu | Trạng thái
DataTable
DetailDrawer khi click bản ghi
```

Bảng:

| Cột | Nội dung mẫu |
| --- | --- |
| Nguồn | OpenWeather |
| Loại dữ liệu | Số liệu quan trắc |
| Khu vực | Toàn quốc |
| Thu thập lúc | 24/08/2026 10:00 |
| Trạng thái | Đã nạp / Lỗi / Chờ xử lý |
| Thao tác | Xem chi tiết |

Detail drawer:

| Loại dữ liệu | Nội dung |
| --- | --- |
| Bảng | Data table con |
| Văn bản | Khối text bản tin |
| Hình ảnh | Thumbnail + preview ảnh vệ tinh/radar |

### Tra cứu dữ liệu và xuất Excel

Filter bar:

```text
Khoảng thời gian
Khu vực
Nguồn dữ liệu
Loại chỉ số
Trạng thái
Button: Tra cứu
Button: Xuất Excel
```

States:

| State | UI |
| --- | --- |
| Chưa lọc | Empty state "Thiết lập bộ lọc để tra cứu dữ liệu" |
| Loading | Skeleton rows |
| Có dữ liệu | Table + pagination |
| Không có dữ liệu | "Không có dữ liệu phù hợp với điều kiện tra cứu" |
| Query quá rộng | Warning banner |
| Export disabled | "Không có dữ liệu để xuất" |
| Export async | "File đang được tạo. Bạn sẽ nhận thông báo khi hoàn tất." |
| Export success | "File Excel đã sẵn sàng" |

### Model AI

Researcher chỉ xem, Admin được kích hoạt model.

| Tên model | Mục đích | Phiên bản | Trạng thái | Triển khai | Changelog | Thao tác |
| --- | --- | --- | --- | --- | --- | --- |
| ForecastNet | Dự báo | v2.3 | Đang active | 20/08/2026 | Cải thiện mưa lớn | Xem |
| SimAI | What-if | v1.4 | Thử nghiệm | 18/08/2026 | Tối ưu gió mùa | Kích hoạt |

Modal kích hoạt:

```text
Kích hoạt model AI?
Thao tác này có thể ảnh hưởng đến kết quả dự báo và mô phỏng mới sau thời điểm kích hoạt.
Button secondary: Hủy
Button primary: Xác nhận kích hoạt
```

### Nguồn dữ liệu

| Nguồn | Loại | Kết nối | Tần suất | Phạm vi | Trạng thái | Đồng bộ cuối | Thao tác |
| --- | --- | --- | --- | --- | --- | --- | --- |
| OpenWeather | API | `••••••89` | 5 phút | Toàn quốc | Hoạt động | Thành công | Sửa |

Actions:

```text
Thêm nguồn dữ liệu
Sửa cấu hình
Kiểm tra kết nối
Tạm ngừng
```

Modal tạm ngừng:

```text
Tạm ngừng nguồn dữ liệu?
Các lớp Nhiệt độ và Lượng mưa tại phạm vi Toàn quốc có thể bị thiếu dữ liệu sau khi tạm ngừng nguồn này.
```

## 7.6. M6 - Người dùng, thông báo và cài đặt

### Frame cần dựng

| Frame | Kích thước | Mục đích |
| --- | --- | --- |
| `M6 / Desktop / Thông tin tài khoản` | 1440 x 1024 | Profile |
| `M6 / Desktop / Đổi mật khẩu` | 1440 x 1024 | Password |
| `M6 / Desktop / Tùy chọn cá nhân` | 1440 x 1024 | Preferences |
| `M6 / Desktop / Thông báo` | 1440 x 1024 | Notification settings |
| `M6 / Desktop / Lịch sử thao tác cá nhân` | 1440 x 1024 | Personal audit |
| `M6 / Desktop / Quản lý người dùng` | 1440 x 1024 | Admin |
| `M6 / Desktop / Đổi vai trò / Confirm` | 560 x auto | Modal |
| `M6 / Desktop / Lịch sử thao tác hệ thống` | 1440 x 1024 | Admin audit |

### Thông tin tài khoản

| Field | UI |
| --- | --- |
| Họ tên | Text input |
| Email | Text input + verify state |
| Số điện thoại | Text input |
| Đơn vị công tác | Text input |
| Vai trò hiện tại | Readonly badge |
| Lưu | Button primary |

Email trùng:

```text
Email này đã tồn tại trong hệ thống.
```

### Đổi mật khẩu

Fields:

```text
Mật khẩu hiện tại
Mật khẩu mới
Xác nhận mật khẩu mới
```

Checklist:

```text
Tối thiểu 8 ký tự
Có chữ hoa và chữ thường
Có số hoặc ký tự đặc biệt
Không trùng mật khẩu hiện tại
```

### Tùy chọn cá nhân

| Section | Control |
| --- | --- |
| Vị trí mặc định | Search địa điểm |
| Đơn vị đo | Segmented controls |
| Ngôn ngữ | Select, mặc định Tiếng Việt |
| Vị trí thường theo dõi | List sortable, xóa, thêm |
| Kênh thông báo ưu tiên | Checkbox email/in-app |

### Thông báo

```text
Tabs: Trung tâm thông báo | Cấu hình thông báo
```

Trung tâm thông báo:

| Loại | Nội dung | Thời điểm | Trạng thái |
| --- | --- | --- | --- |
| Thời tiết | Mưa lớn tại Đà Nẵng | 10:00 | Chưa đọc |
| Mô phỏng | SIM-2026-0001 đã hoàn tất | 09:45 | Đã đọc |

Cấu hình:

| Nhóm | Toggle | Kênh |
| --- | --- | --- |
| Cảnh báo thời tiết bất thường | On | In-app, Email |
| Hoàn tất/lỗi mô phỏng | On | In-app |
| Cập nhật model AI | Off | In-app |
| Trạng thái nguồn dữ liệu | On với Admin | In-app, Email |

### Quản lý người dùng

| Người dùng | Email | Đơn vị | Vai trò | Trạng thái | Thao tác |
| --- | --- | --- | --- | --- | --- |
| Nguyễn An | an@example.com | Viện khí tượng | Nhà nghiên cứu | Hoạt động | Đổi vai trò |

Modal đổi vai trò:

```text
Đổi vai trò người dùng?
Vai trò mới sẽ thay đổi phạm vi truy cập của người dùng trong hệ thống.
```

Không cho phép hạ quyền quản trị viên cuối cùng:

```text
Không thể thay đổi vai trò của quản trị viên cuối cùng trong hệ thống.
```

### Lịch sử thao tác

Filter:

```text
Khoảng thời gian
Người thực hiện
Loại thao tác
Đối tượng
Kết quả
```

| Thời điểm | Người thực hiện | Hành động | Đối tượng | Kết quả |
| --- | --- | --- | --- | --- |
| 24/08/2026 10:00 | Admin | Kích hoạt model | ForecastNet v2.3 | Thành công |

Log không có nút sửa/xóa.

## 8. Prototype flows cần nối trong Figma

### Flow 1 - Xem bản đồ realtime

```text
Bản đồ realtime / Normal
-> Click lớp Gió
-> Bản đồ realtime / Layer Gió
-> Click Hà Nội
-> Bản đồ realtime / Popup chỉ số
-> Click mất kết nối demo
-> Bản đồ realtime / Mất kết nối
```

### Flow 2 - Tra cứu dự báo

```text
Dự báo / Chọn vị trí thủ công
-> Nhập "Đà Nẵng"
-> Chọn suggestion
-> Dự báo / Tab theo giờ
-> Click tab 7 ngày
-> Dự báo / Tab 7 ngày
-> Click tab Đối chiếu hôm qua
-> Dự báo / Đối chiếu hôm qua
```

### Flow 3 - Chạy mô phỏng what-if

```text
Mô phỏng / Tạo kịch bản / Empty
-> Chọn công cụ vẽ polygon
-> Tạo kịch bản / Vẽ polygon
-> Nhập tham số
-> Tạo kịch bản / Đã chọn vùng
-> Click Chạy mô phỏng
-> Mô phỏng / Đang xử lý
-> Kết quả mô phỏng
-> Click So sánh
-> So sánh thực tế
```

### Flow 4 - Tra cứu và xuất dữ liệu

```text
Dữ liệu đầu vào
-> Tra cứu dữ liệu
-> Chọn bộ lọc
-> Kết quả có dữ liệu
-> Click Xuất Excel
-> Xuất Excel / Đang tạo file
-> Toast File Excel đã sẵn sàng
```

### Flow 5 - Quản trị model và người dùng

```text
Model AI / Admin
-> Click Kích hoạt
-> Modal xác nhận kích hoạt
-> Toast thành công
-> Lịch sử thao tác hệ thống

Quản lý người dùng
-> Click Đổi vai trò
-> Modal đổi vai trò
-> Toast thành công
-> Lịch sử thao tác hệ thống
```

## 9. Responsive UX

| Màn hình | Desktop | Mobile |
| --- | --- | --- |
| Bản đồ | Map full height, sidebar trái, legend nổi | Fullscreen map, bottom sheet cho lớp và legend |
| Dự báo | Summary phía trên, tab ở giữa, grid/table | Card dọc, timeline ngang |
| Mô phỏng | Panel tham số trái, map phải | Ưu tiên xem phiên; vẽ polygon nên khuyến nghị dùng desktop |
| Dữ liệu | Filter bar trên cùng, table rộng | Table thành list card, filter trong drawer |
| Cài đặt | Form 2 cột hoặc section dọc gọn | Form một cột |

## 10. UI states bắt buộc phải có trong Figma

| Nhóm | States cần dựng |
| --- | --- |
| Loading | Skeleton page, skeleton table, loading button |
| Empty | Không có dữ liệu, chưa chọn vị trí, chưa chọn vùng |
| Error | API lỗi, AI timeout, export lỗi, form validate lỗi |
| Realtime | Live, dữ liệu trễ, mất kết nối |
| Permission | Chưa đăng nhập, thiếu quyền, phiên hết hạn |
| Simulation | Chưa chạy, đang xử lý, hoàn tất, lỗi, chưa đủ dữ liệu đối chiếu |
| Data quality | Thiếu dữ liệu một phần, độ tin cậy thấp |
| Confirmation | Đổi vai trò, kích hoạt model, tạm ngừng nguồn dữ liệu |

## 11. Microcopy tiếng Việt

| Ngữ cảnh | Copy |
| --- | --- |
| Loading map | Đang tải dữ liệu thời tiết... |
| Data delayed | Dữ liệu có thể đang trễ so với nguồn cung cấp |
| Disconnected | Mất kết nối dữ liệu |
| Retry | Thử lại |
| No forecast | Chưa có dữ liệu dự báo cho vị trí này |
| No observed data | Chưa có dữ liệu đối chiếu cho khu vực này |
| Simulation running | Mô phỏng đang được xử lý |
| Simulation failed | Mô phỏng thất bại. Vui lòng thử lại. |
| Invalid polygon | Vùng vẽ chưa hợp lệ |
| Export empty | Không có dữ liệu để xuất |
| Export processing | File đang được tạo |
| Export ready | File Excel đã sẵn sàng |
| No permission | Bạn không có quyền truy cập chức năng này |
| Coming soon | Chức năng đang được hoàn thiện |
| Save success | Đã lưu thay đổi |

## 12. Checklist bàn giao Figma

| Hạng mục | Bắt buộc |
| --- | --- |
| Design tokens | Màu, typography, spacing, radius |
| Component variants | Button, input, select, tabs, table, badge, modal, toast |
| Map components | Layer switcher, legend, popup, toolbar, drawing tools |
| Desktop screens | Đủ M1, M2, M3, M5, M6 |
| Mobile screens | Bản đồ, dự báo, danh sách phiên mô phỏng, dữ liệu dạng list |
| Prototype flows | Ít nhất 5 flow chính ở mục 8 |
| UI states | Loading, empty, error, no permission, realtime lost |
| Role-based UI | User, researcher, admin |
| Vietnamese copy | Không còn placeholder tiếng Anh trên UI |
| Annotation | Ghi chú những điểm nghiệp vụ cần chốt |

## 13. Mapping nghiệp vụ sang frame Figma

| Mã | Chức năng | Frame Figma |
| --- | --- | --- |
| M1.1 | Bản đồ realtime | `M1 / Desktop / Bản đồ realtime / Normal` |
| M1.2 | Chuyển lớp bản đồ | `LayerSwitcher`, `WeatherLegend` |
| M1.3 | Zoom theo hành chính | `MapToolbar`, `LocationSearch` |
| M1.4 | Chỉ số theo vùng | `WeatherMetricPopup` |
| M1.5 | Heatmap | `MapCanvas / realtime` |
| M2.1 | Xác định vị trí | `M2 / Dự báo / Chọn vị trí thủ công` |
| M2.2 | Tra cứu địa điểm | `SearchInput / suggestion-open` |
| M2.3 | Dự báo theo giờ | `M2 / Dự báo / Tab theo giờ` |
| M2.4 | Dự báo 7/10 ngày | `M2 / Dự báo / Tab 7 ngày` |
| M2.5 | Đối chiếu hôm qua | `M2 / Dự báo / Đối chiếu hôm qua` |
| M3.1 | Thiết lập kịch bản | `M3 / Tạo kịch bản / Đã chọn vùng` |
| M3.2 | Phân vùng khí tượng | `MapCanvas / simulation-edit` |
| M3.3 | Bản đồ kết quả | `M3 / Kết quả mô phỏng` |
| M3.4 | Lưu phiên | `M3 / Danh sách phiên` |
| M3.5 | So sánh thực tế | `M3 / So sánh thực tế` |
| M3.6 | Vẽ vùng | `DrawingToolbar`, `M3 / Tạo kịch bản / Vẽ polygon` |
| M4 | Chatbot tạm hoãn | `M4 / Chatbot / Tạm hoãn` |
| M5.1 | Dữ liệu đầu vào | `M5 / Dữ liệu đầu vào` |
| M5.2 | Tra cứu dữ liệu | `M5 / Tra cứu dữ liệu` |
| M5.3 | Xuất Excel | `M5 / Xuất Excel / Đang tạo file` |
| M5.4 | Model AI | `M5 / Model AI / Admin`, `M5 / Model AI / Researcher` |
| M5.5 | Nguồn dữ liệu | `M5 / Nguồn dữ liệu` |
| M6.1 | Tài khoản | `M6 / Thông tin tài khoản` |
| M6.2 | Mật khẩu | `M6 / Đổi mật khẩu` |
| M6.3 | Vai trò | `M6 / Quản lý người dùng` |
| M6.4 | Tùy chọn | `M6 / Tùy chọn cá nhân` |
| M6.5 | Thông báo | `M6 / Thông báo` |
| M6.6 | Audit log | `M6 / Lịch sử thao tác cá nhân`, `M6 / Lịch sử thao tác hệ thống` |

## 14. Các điểm cần chốt trước khi thiết kế high-fidelity

| Câu hỏi | Lý do ảnh hưởng UI |
| --- | --- |
| Dự báo theo giờ là 24h, 48h hay 72h? | Quy mô timeline và cách cuộn |
| Dự báo ngày là 7, 8 hay 10 ngày? | Tên tab, số card, trạng thái độ tin cậy |
| Có thêm lớp độ ẩm, áp suất, UV trên bản đồ tổng quan không? | Số lượng item trong layer switcher |
| Ranh giới hành chính dùng phiên bản dữ liệu nào? | Tên tỉnh/thành và bản đồ |
| Có cho phép nhiều vùng trong một kịch bản mô phỏng không? | Cấu trúc panel và quản lý tham số |
| Phiên mô phỏng có được chia sẻ giữa nhóm nghiên cứu không? | Bộ lọc và quyền xem danh sách phiên |
| Ngưỡng cảnh báo khí tượng lấy từ nguồn nào? | Màu heatmap, legend và notification |
| Chính sách lưu audit log và phiên mô phỏng bao lâu? | Filter, phân trang, empty state |

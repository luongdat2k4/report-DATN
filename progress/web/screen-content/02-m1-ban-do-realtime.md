# 02 - M1 Bản đồ thời tiết realtime

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Cho người dùng quan sát bản đồ thời tiết Việt Nam theo thời gian thực, đổi lớp thời tiết, xem heatmap và click vùng để xem chỉ số chi tiết.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M1 / Desktop / Bản đồ realtime / Normal` | 1440 x 1024 |
| `M1 / Desktop / Bản đồ realtime / Popup chỉ số` | 1440 x 1024 |
| `M1 / Desktop / Bản đồ realtime / Mất kết nối dữ liệu` | 1440 x 1024 |
| `M1 / Desktop / Bản đồ realtime / Thiếu dữ liệu vùng` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Bản đồ |
| Topbar title | Bản đồ thời tiết |
| Topbar search | Tìm tỉnh, thành phố hoặc khu vực |
| Content subnav | Không có subnav; layer switcher là control của bản đồ, không phải navigation app |
| Liên kết chính | Sidebar item Dự báo mở `M2 / Desktop / Dự báo / Chọn vị trí thủ công`; Mô phỏng mở `M3 / Desktop / Danh sách phiên`; Dữ liệu & AI mở `M5 / Desktop / Dữ liệu đầu vào` |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header trong content | Tiêu đề ngắn, timestamp, trạng thái realtime nếu cần nhấn mạnh |
| Map control panel trong content | Lớp thời tiết, timestamp, chú thích ngắn; đây là panel nghiệp vụ, không phải sidebar app |
| MapCanvas trong content | Bản đồ Việt Nam, heatmap, ranh giới hành chính |
| Overlay map | Legend, toolbar zoom, popup chỉ số |

## Lớp thời tiết

```text
Mây
Gió
Nhiệt độ
Lượng mưa
```

## Popup chỉ số

| Chỉ số | Dữ liệu mẫu |
| --- | --- |
| Vùng | Quận Ba Đình, Hà Nội |
| Thời điểm | Dữ liệu lúc 10:00, 24/08/2026 |
| Nhiệt độ | 32°C |
| Độ ẩm | 76% |
| Bức xạ/UV | UV 6 |
| Áp suất | 1008 hPa |
| Gió | 18 km/h, hướng Đông Bắc |
| Lượng mưa | 2.4 mm |

## States

| State | UI |
| --- | --- |
| Loading | Skeleton legend, shimmer nhẹ trên map |
| Live | Badge xanh "Dữ liệu đang đồng bộ" |
| Mất kết nối | Badge đỏ, banner "Mất kết nối dữ liệu", nút "Thử lại" |
| Thiếu dữ liệu | Vùng mờ, chỉ số thiếu hiển thị `--` |
| Không có lớp | Toast "Không có dữ liệu cho lớp này tại khu vực hiện tại" |

## Guardrails layout

MapCanvas bắt đầu sau sidebar app và sau topbar. Panel lớp thời tiết nằm trong content area hoặc overlay có chủ đích trên map, không thay thế sidebar app. Legend nằm góc dưới trái map. Toolbar nằm góc phải map. Popup không che legend hoặc toolbar.

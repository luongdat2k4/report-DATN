# 2. Phát triển giao diện ứng dụng trên di động

Mục tiêu: hiểu app di động WeatherTwin (Flutter) được tổ chức thế nào, gọi **cùng REST API** với web ra sao, và các kỹ thuật
giao diện đã dùng (cảnh thời tiết động, bản đồ MapLibre, biểu đồ…).

Mã nguồn: [DATN_Mobile/](../../DATN_Mobile/)

---

## 2.1 Công nghệ đã dùng

| Thư viện | Vai trò |
|---|---|
| **Flutter 3.29 / Dart 3** | Một mã nguồn cho Android + iOS |
| **provider** (`ChangeNotifier`) | Quản lý trạng thái theo màn hình |
| **dio** | HTTP client, có interceptor để gắn / làm mới token |
| **maplibre_gl** | Bản đồ vector (trang Bản đồ thời tiết) |
| **geolocator** | Lấy vị trí hiện tại để ra dự báo nơi người dùng đứng |
| **shared_preferences** | Lưu token, tùy chọn cá nhân |
| **firebase_core / firebase_auth / google_sign_in** | Đăng nhập Google, nền tảng cho thông báo đẩy (FCM) |
| **flutter_svg**, font **Inter** | Icon SVG, kiểu chữ |
| **webview_flutter**, **url_launcher** | Mở bài báo gốc (Tin thời tiết) |
| **share_plus**, **path_provider** | Chia sẻ / lưu file xuất (Dữ liệu & AI) |
| **flutter_dotenv** | Đọc `.env` (proxy, cấu hình môi trường) |

> Kiến thức nền cần học: Widget (Stateless / Stateful), cây widget, `BuildContext`; `ChangeNotifier` + `Provider` /
> `Consumer`; `Future` / `async-await`; `CustomPainter` và `AnimationController`; Dio interceptor.

---

## 2.2 Cấu trúc dự án: tách thành package

```
DATN_Mobile/
├── lib/                      điểm vào app: main.dart, main_dev / main_stg / main_prod (3 môi trường), firebase_options
├── datn_utilities/           PACKAGE NỀN dùng chung
│   └── lib/
│       ├── network/          services/base.dart (BaseService), dio_option.dart (DioClient), auth_interceptor.dart,
│       │                     api_status_code.dart; repositories/base.dart (BaseRepository + enum Status)
│       ├── provider/         provider_base.dart (ConsumerBase: dựng UI theo trạng thái loading / loaded / error / noData)
│       ├── screen/           base_screen.dart (khung màn hình chung)
│       ├── components/       header, ảnh mạng, icon SVG, chỉ báo rỗng / lỗi, chọn khoảng ngày…
│       ├── resources/        api_url.dart (UrlDatn: mọi đường dẫn API), locale_keys.dart (chữ vi / en), app_svgs…
│       ├── theme/            color_app.dart, one_ui_text.dart (kiểu chữ)
│       └── utils/            token_storage, session_manager, access_roles, google_auth, location_helper,
│                             personal_preferences, download_saver…
└── datn_features_weather/    PACKAGE TÍNH NĂNG
    └── lib/screens/
        ├── splash/           kiểm tra phiên đăng nhập khi mở app
        ├── auth/             đăng nhập (mật khẩu, Google), đăng ký
        ├── weather/          màn hình Dự báo chính + chi tiết theo giờ / theo ngày
        ├── weather_map/      Bản đồ thời tiết (MapLibre), cảnh báo, timeline, mô phỏng trên bản đồ
        ├── news/             Tin thời tiết (RSS các báo) + đọc bài gốc
        ├── data_ai/          Dữ liệu & AI (5 tab: dữ liệu đầu vào, quan trắc, xuất, model, nguồn)
        ├── chatbot/          Trợ lý AI (hội thoại, thẻ xác nhận mô phỏng)
        └── account/          hồ sơ, mật khẩu, tùy chọn, thông báo, lịch sử hoạt động
```

Vì sao tách package? `datn_utilities` không biết gì về nghiệp vụ thời tiết → dùng lại được; `datn_features_weather` chỉ
lo tính năng. App chính (`lib/`) chỉ khởi tạo và ghép lại.

**Điều hướng chính**: thanh dưới 5 tab (`WeatherBottomNav`): **Bản đồ · Dự báo · Tin tức · Dữ liệu · Tài khoản**.

---

## 2.3 Mẫu kiến trúc mỗi màn hình: Screen → Repository → Service

Mọi màn hình đi theo cùng một khuôn (ví dụ `screens/weather/`):

```mermaid
flowchart LR
    screen["weather_screen.dart<br/>tạo Dio + ChangeNotifierProvider"]
    widgets["widgets/*.dart<br/>UI thuần, đọc qua Consumer / ConsumerBase"]
    repo["repository/weather_repositories.dart<br/>TRẠNG THÁI + LOGIC<br/>extends BaseRepository = ChangeNotifier"]
    service["service/weather_service.dart<br/>GỌI API, extends BaseService<br/>resolveLocation, getHourly, getDaily, getCompare"]
    model["model/*.dart<br/>parse JSON → object Dart (fromJson)"]
    api[("REST API<br/>qua api-gateway")]

    screen -->|"cung cấp"| repo
    screen --> widgets
    widgets -->|"gọi hàm, ví dụ loadForecast"| repo
    repo -->|"notifyListeners → vẽ lại"| widgets
    repo --> service
    service -->|"Dio"| api
    service --> model
    model --> repo
```

Luồng tải dự báo (`WeatherRepositories.loadForecast`):

```mermaid
flowchart TD
    start["startLoading()<br/>Status.loading → UI hiện loading"]
    gps["LocationHelper.getCurrentPosition()<br/>lấy GPS"]
    resolve["service.resolveLocation(lat, lon)<br/>GET /api/v1/locations/resolve"]
    par["Future.wait: gọi song song<br/>GET /forecast/hourly + GET /forecast/daily"]
    build["WeatherModel.fromResponses(...)"]
    check{"Có dữ liệu?"}
    ok["finishLoading()<br/>Status.loaded → UI vẽ"]
    compare["_loadCompare()<br/>GET /forecast/compare-yesterday<br/>lỗi thì chỉ ẩn thẻ"]
    nodata["receivedNoData()<br/>Status.noData"]
    err["receivedError()<br/>Status.error: lỗi vị trí, lỗi mạng…"]

    start --> gps --> resolve --> par --> build --> check
    check -->|"có"| ok --> compare
    check -->|"rỗng"| nodata
    gps & resolve & par -.->|"ngoại lệ"| err
```

`BaseRepository` có enum `Status { none, loading, error, loaded, noData }` và các hàm `startLoading / finishLoading /
receivedNoData / receivedError` — mỗi hàm gọi `notifyListeners()` để UI vẽ lại. `ConsumerBase` dựng widget tương ứng
với từng trạng thái, nên màn hình nào cũng xử lý loading / lỗi / rỗng giống nhau.

Đây là biến thể của mẫu **MVVM / Repository pattern**: Service ≈ data source, Repository ≈ ViewModel.

---

## 2.4 Mạng & phiên đăng nhập (phần quan trọng nhất về kỹ thuật)

App gọi qua api-gateway `http://<máy chủ>:8080/api/v1/**`, header `Accept-Language`, `Authorization: Bearer <token>`.
Phản hồi luôn có dạng `{ success, code, message, data }`.

**`AuthInterceptor`** (`datn_utilities/lib/network/services/auth_interceptor.dart`, kiểu `QueuedInterceptor`):

1. `onRequest`: đường dẫn không public → đọc access token từ `TokenStorage` và gắn header.
2. `onError`:
   - **403** (token hết hạn) hoặc **401 do token** → gọi `POST /auth/refresh` bằng một Dio "trơn" (không interceptor, tránh
     vòng lặp), lưu token mới, **gọi lại request cũ**.
   - Làm mới thất bại → `SessionManager.expire()` → xóa token, báo "phiên hết hạn", đưa về màn Đăng nhập
     (`main.dart` → `_openLogin`).
   - **401 `error.forbidden`** (không đủ quyền) / **`auth.account.locked`** → không làm mới, trả lỗi cho màn hình.
3. `QueuedInterceptor` xếp hàng các request: nhiều request cùng hết hạn thì chỉ làm mới **một lần**; request sau thấy token
   đã đổi thì dùng luôn token mới (`_freshAccessToken`).

Quy ước này nằm ở `ApiStatusCode` và **khớp với web** (`constants/authErrors.js`) và backend (403 chỉ = hết hạn).

**Đăng nhập Google trên mobile**: app lấy **Google ID token** (`google_sign_in`, `serverClientId` = Web client ID) →
`POST /api/v1/auth/oauth2/google/token { idToken }` → backend kiểm tra token với Google và trả access / refresh token
của hệ thống.

**Phân quyền trên app** (`AccessRoles`): đọc vai trò (`ADMIN`, `RESEARCHER`) có cache 1 phút để ẩn / hiện chức năng như
mô phỏng, quản trị model.

---

## 2.5 Các màn hình và kỹ thuật giao diện

| Màn hình | API chính | Kỹ thuật giao diện đáng học |
|---|---|---|
| **Dự báo** (`weather/`) | `/locations/resolve`, `/forecast/hourly`, `/forecast/daily`, `/forecast/compare-yesterday` | **Cảnh thời tiết động** `weather_scene.dart`: nền gradient, mặt trời, mây, mưa vẽ bằng `CustomPainter` + animation theo mã thời tiết; thẻ kính mờ (`weather_glass_card`); biểu đồ nhiệt độ theo giờ, biểu đồ xu hướng chỉ số; lưới chỉ số; so sánh hôm qua |
| **Chi tiết giờ / ngày** | như trên | danh sách item chi tiết, header riêng |
| **Bản đồ** (`weather_map/`) | `/map/config`, `/map/weather`, `/map/advisories`, `/map/boundaries/provinces`… | `MapLibreMap` (style vector), vẽ ranh giới tỉnh, chọn lớp chỉ số, chú giải màu, **timeline** theo giờ, tìm kiếm + gợi ý, callout khi chạm tỉnh, nhãn chủ quyền Hoàng Sa / Trường Sa, bảng cảnh báo (bottom sheet) có lọc, khung giờ đi làm, **chạy mô phỏng ngay trên bản đồ** (`map_simulation_mixin`, `map_simulation_editor_sheet`) |
| **Tin tức** (`news/`) | `/news/weather?limit=` | danh sách thẻ tin, mở bài gốc (bắt buộc hiện tên báo và mở link gốc, không hiển thị toàn văn) |
| **Dữ liệu & AI** (`data_ai/`) | `/data/**` | 5 tab, biểu đồ đường (`app_line_chart`), form, tải file xuất |
| **Trợ lý AI** (`chatbot/`) | `/chat/conversations/**` | bong bóng chat, danh sách hội thoại, **thẻ chờ xác nhận** mô phỏng (`chat_pending_action_card`: bấm xác nhận mới chạy) |
| **Tài khoản** (`account/`) | `/auth/me`, `/auth/change-password`, `/auth/me/audit-logs`, `/preferences`, `/notifications/settings` | form nhập, chọn giờ dạng bánh xe (`app_time_wheel_sheet`), lịch sử hoạt động |
| **Đăng nhập / Đăng ký** (`auth/`) | `/auth/login`, `/auth/register`, `/auth/oauth2/google/token` | nền riêng, ô nhập, điều khoản, hiển thị lỗi form |

**Tùy chọn cá nhân** (`PersonalPreferences`): ngôn ngữ vi / en, đơn vị… là một `ChangeNotifier` toàn cục;
`MaterialApp` bọc trong `ListenableBuilder` nên đổi ngôn ngữ là cả app vẽ lại ngay.

**Ba môi trường** (`main_dev.dart`, `main_stg.dart`, `main_prod.dart`): cùng code, khác cấu hình server.

---

## 2.6 Chạy thử để hiểu

```powershell
cd DATN_Mobile
flutter pub get
flutter run -t lib/main_dev.dart
```

Cần backend chạy (gateway 8080) và máy ảo / điện thoại trỏ được tới IP máy chủ. Bài tập: đặt breakpoint ở
`AuthInterceptor.onError`, đợi access token hết hạn rồi mở màn Tài khoản để xem luồng làm mới token.

---

## 2.7 Tự kiểm tra

1. Vì sao tách `datn_utilities` và `datn_features_weather` thành hai package?
2. Vai trò của Service, Repository, Widget trong một màn hình là gì? `notifyListeners()` làm gì?
3. Vì sao `AuthInterceptor` dùng một Dio riêng không interceptor để gọi `/auth/refresh`?
4. `QueuedInterceptor` giải quyết vấn đề gì khi 5 request cùng nhận 403?
5. Nhận 401 `error.forbidden` thì app làm gì? Khác 403 thế nào?
6. Đăng nhập Google trên mobile khác web ở điểm nào?
7. Cảnh thời tiết động được vẽ bằng công cụ gì của Flutter?
8. Màn hình Dự báo gọi những API nào, và gọi song song chỗ nào?

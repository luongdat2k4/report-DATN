# 1. Phát triển Frontend, Backend

Mục tiêu: hiểu **hệ thống web** của WeatherTwin AI được xây thế nào: backend microservice (Spring Boot) và frontend
(React). Đọc xong bạn phải giải thích được một request đi từ trình duyệt tới MongoDB rồi quay về ra sao.

---

## 1.1 Công nghệ đã dùng

| Lớp | Công nghệ | Dùng để làm gì |
|---|---|---|
| Backend | Java 17, **Spring Boot 3.2**, **Spring Cloud** (Eureka, Config, Gateway), Maven multi-module | Các microservice REST |
| Lưu trữ | **MongoDB 8** (`weather_db`, `weather_auth_db`) | Ranh giới hành chính, dữ liệu thời tiết, người dùng, nhật ký… |
| Cache | **Hazelcast** (cache phân tán) | Ảnh chụp thời tiết, chuỗi cảnh báo, chất lượng không khí… |
| Bảo mật | **JWT** (access + refresh token), OAuth2 Google / Microsoft, OTP SMS | Đăng nhập, phân quyền theo vai trò |
| Chịu lỗi | Circuit breaker / rate limiter (Resilience) | Gọi API ngoài (Open-Meteo, GDACS…) không làm sập service |
| AI | Python 3.10 **FastAPI** (`ai-engine`), PyTorch | Chạy model mô phỏng |
| Frontend | **React 18 + Vite 5 + PrimeReact 10**, PrimeFlex, react-router 6 | Giao diện web |
| Bản đồ | **Leaflet** (react-leaflet) + **MapLibre GL** (nền vector) | Bản đồ Việt Nam, 12 lớp thời tiết |
| Đa ngôn ngữ | **i18next** (vi / en) | Mọi chữ trên giao diện |
| HTTP client | **axios** (`axiosClient`) | Gọi API, tự gắn token và làm mới token |

> Kiến thức nền cần học: REST API, HTTP status code, JSON; Spring Boot (controller / service / repository, dependency
> injection); kiến trúc microservice; JWT; MongoDB (document, index, aggregation); React (component, hook, context, router).

---

## 1.2 Kiến trúc backend: microservice

Mỗi service là một module Maven, chạy ở một cổng riêng ([Back_End/README.md](../../Back_End/README.md) mục "Module"):

| Module | Cổng | Vai trò |
|---|---|---|
| `service-registry` | 8761 | **Eureka**: các service đăng ký tên, gọi nhau bằng tên (vd. `http://service2`) thay vì IP |
| `config-service` | 8888 | **Spring Cloud Config**: cấu hình tập trung (`config/<service>/application.yml`) |
| `api-gateway` | 8080 | **Cổng vào duy nhất** `/api/v1/**`: định tuyến, kiểm tra JWT, CORS |
| `hazelcast-service` | 8083 / 5701 | Thành viên cụm Hazelcast + API quản trị cache |
| `authen-service` | 8084 | Đăng ký / đăng nhập (mật khẩu, OTP, Google, Microsoft), refresh token, quản trị người dùng, nhật ký |
| `service1` | 8081 | Bản đồ & địa lý (M1): ranh giới tỉnh / xã, tìm kiếm, 12 lớp thời tiết, cảnh báo 48 giờ, biển, bão, lũ, không khí, yêu thích, thông báo |
| `service2` | 8082 | Dự báo theo vị trí (M2): theo giờ, 7–10 ngày, đối chiếu hôm qua, lịch sử, lưu `forecast_archive` |
| `simulation-service` | 8085 | Mô phỏng what-if (M3) + Dữ liệu & AI (M5), xuất Excel |
| `chatbot-service` | 8086 | Trợ lý AI (M4) dùng Ollama (Qwen2.5-3B) |
| `ai-engine` | 8090 | Python FastAPI: nạp model đã triển khai, phục vụ `/v1/simulate` |
| `commons`, `security-common` | – | Thư viện dùng chung: `ApiResponse`, `AppException`, i18n; JWT filter |

**Thứ tự khởi động** (mỗi cái chờ cái trước sẵn sàng): registry → config → hazelcast → authen → service2 → service1 →
simulation → gateway → (ai-engine). Lý do: service cần Eureka để đăng ký và cần config-service để đọc cấu hình.

### Luồng một request (ví dụ: xem dự báo theo giờ)

```mermaid
sequenceDiagram
    autonumber
    participant B as Trình duyệt
    participant V as Vite proxy (dev)
    participant G as api-gateway :8080
    participant E as Eureka
    participant S as service2 :8082
    participant D as MongoDB / Open-Meteo

    B->>V: GET /api/v1/forecast/hourly?locationId=01&hours=24
    V->>G: chuyển tiếp request
    Note over G: JwtAuthGlobalFilter<br/>token hết hạn → 403<br/>token sai ở đường dẫn public → coi là khách
    G->>E: tìm địa chỉ của service2
    E-->>G: lb://service2
    G->>S: chuyển tiếp, giữ nguyên header Authorization
    Note over S: JwtAuthenticationFilter tự kiểm tra lại token<br/>(không tin header X-User-*)
    Note over S: Controller (mỏng) → Service (interface) → ServiceImpl (nghiệp vụ)
    S->>D: Repository đọc MongoDB hoặc Client gọi Open-Meteo
    D-->>S: dữ liệu
    Note over S: Mapper đổi model → DTO response
    S-->>G: ApiResponse { success, code, message, data }
    G-->>B: message đã dịch theo Accept-Language
```

---

## 1.3 Cấu trúc bên trong một service (kiến trúc phân lớp)

Đây là quy ước **bắt buộc** của nhóm, giống nhau ở mọi service:

```
com/weather/<service>/
├── controller/    nhận + validate input, gọi service, bọc ApiResponse. KHÔNG chứa nghiệp vụ
├── service/       CHỈ interface (có Javadoc)
│   └── impl/      XxxServiceImpl: nghiệp vụ chính
├── dto/request/   *Request (record + Bean Validation)
├── dto/response/  *Response
├── repository/    Spring Data XxxRepository; truy vấn đặc thù ở XxxRepositoryCustom + Impl (MongoTemplate)
├── model/         mỗi collection MongoDB một class @Document
├── mapper/        MỌI chuyển đổi model ↔ DTO (bean thuần, không I/O)
├── client/        MỌI lời gọi HTTP ra ngoài (Open-Meteo, Photon, Nominatim, GDACS, Twilio…)
├── scheduler/     job định kỳ @Scheduled + khóa job
├── component/, cache/, util/, constant/, exception/, config/
```

Vì sao làm vậy?
- **Controller mỏng, service là interface**: dễ test (mock interface), đổi cài đặt không ảnh hưởng nơi gọi.
- **Mapper riêng**: model trong DB và dữ liệu trả qua API tách nhau, đổi một bên không vỡ bên kia.
- **Client riêng**: mọi lời gọi ra ngoài có timeout, circuit breaker ở một chỗ.
- **Không hardcode**: tên collection, tên map cache, URL ngoài, timeout… nằm trong `constant/` hoặc `*Properties`.

### Quy tắc truy cập MongoDB đáng học
- `MongoTemplate` chỉ dùng trong `repository/` và `config/`.
- Cập nhật dùng `$set` / `$setOnInsert` / `$inc` từng trường, **không** dùng `save()` (ghi đè cả document, mất thay đổi
  đồng thời).
- Ghi hàng loạt = một `bulkOps` (một round-trip).
- Index tạo ở một chỗ duy nhất (`MongoIndexInitializer`), không dùng `@Indexed`.
- Không cần cả document thì dùng **projection**.

---

## 1.4 Bảo mật & xác thực

- **JWT**: access token (ngắn hạn) + refresh token. Mọi service tự kiểm tra token bằng `security-common` cùng `JWT_SECRET`.
- **Quy ước mã lỗi của nhóm** (app mobile và web dựa vào):

| Trường hợp | HTTP | `code` |
|---|---|---|
| Access token hết hạn | **403** | `gateway.token.expired` / `auth.token.expired` |
| Thiếu / sai token | 401 | `gateway.token.missing` / `gateway.token.invalid` / `error.unauthorized` |
| Sai vai trò / không phải chủ | 401 | `error.forbidden` |
| Tài khoản bị khóa | 401 | `auth.account.locked` |
| Sai mật khẩu 5 lần / gửi OTP quá nhiều | 429 | `auth.login.tooManyAttempts` / `auth.otp.tooManyAttempts` |

  → **403 chỉ có một nghĩa: token hết hạn** → client gọi `POST /api/v1/auth/refresh` rồi gọi lại.
- **Phân quyền** theo vai trò `USER`, `RESEARCHER`, `ADMIN`: khách xem bản đồ / dự báo; đăng nhập để có yêu thích, thông
  báo, tùy chọn; RESEARCHER/ADMIN chạy mô phỏng; ADMIN quản trị người dùng, model AI, nguồn dữ liệu.
- **Đăng nhập Google**: web dùng chuyển hướng OAuth2; mobile gửi Google ID token tới `POST /api/v1/auth/oauth2/google/token`.
- **Nhật ký thao tác** (`audit_logs`): LOGIN, LOGOUT, REGISTER, PASSWORD_CHANGE, ROLE_CHANGE, USER_LOCK… giữ 180 ngày (TTL).

---

## 1.5 Các chức năng nghiệp vụ chính (backend)

| Module | Làm được gì | Service |
|---|---|---|
| M1 Bản đồ | 12 lớp thời tiết, bản đồ nhiệt theo lưới, thanh thời gian 24 h, cảnh báo 48 giờ theo QĐ 18/2021, không khí, sóng biển, bão (GDACS), lũ sông (GloFAS), địa điểm yêu thích, thông báo | service1 |
| M2 Dự báo | Theo giờ, 7–10 ngày, đối chiếu hôm qua, lịch sử thời tiết | service2 |
| M3 Mô phỏng | Kịch bản what-if (tỉnh / vùng khí hậu / vùng vẽ), phiên chạy, so sánh với thực tế (MAE/RMSE), đợt không khí lạnh có thật | simulation-service + ai-engine |
| M4 Chatbot | Hỏi đáp thời tiết, đề xuất & chạy mô phỏng (phải bấm xác nhận), lịch sử 7 ngày | chatbot-service |
| M5 Dữ liệu & AI | Dữ liệu đầu vào, tra cứu quan trắc, xuất Excel, phiên bản model (DRAFT → TESTING → DEPLOYED), nguồn dữ liệu | simulation-service |
| M6 Tài khoản | Hồ sơ, đổi mật khẩu, vai trò, tùy chọn (đơn vị, ngôn ngữ, giao diện), lịch sử hoạt động | authen-service, service1 |

Những kỹ thuật hay trong backend nên đọc code:
- **Scheduler + khóa job** (`WeatherScheduler`, `JobLockManager`): job tỉnh 15 phút, lưới 3 giờ, cảnh báo mỗi giờ, bão
  30 phút… Khóa trong `job_locks` để nhiều instance không chạy trùng.
- **Hạn mức API ngoài**: Open-Meteo miễn phí 10.000 lượt/ngày, hệ thống dùng ~8.400 → mọi job mới phải tính hạn mức.
- **Luật cảnh báo có nguồn** (`AdvisoryRules`, `docs/tieu-chuan-khi-tuong.md`): mọi ngưỡng phải trích văn bản chính thức;
  không có nguồn thì không cảnh báo.
- **Gọi service-to-service** qua Eureka (`ForecastServiceClient`, `RestClient @LoadBalanced`) có retry, timeout.
- **i18n**: lỗi trả `code` cố định + `message` dịch theo `Accept-Language` (`messages.properties`, `messages_en.properties`).

---

## 1.6 Frontend (React)

### Cấu trúc thư mục ([Front_End/README.md](../../Front_End/README.md))

Nguyên tắc: **dùng ở ≥ 2 trang → thư mục chung**; **chỉ một trang dùng → nằm trong thư mục của trang đó**.

```
src/
├── components/   dùng chung: ui/, layout/ (Topbar, SidebarNav, ThemeSwitcher…), map/ (VietnamMap), chat/ (ChatWidget)
├── pages/        mỗi trang một thư mục: map/, forecast/, simulation/, data/, account/, admin/, auth/, notifications/
│   └── <trang>/  <Tên>Page.jsx + components/ hooks/ utils/ constants/ + CSS riêng
├── services/     axiosClient + *Api.js (authApi, mapApi, forecastApi, simulationApi, dataApi…) – nơi DUY NHẤT gọi API
├── context/      Auth, Theme, Toast, Preferences, Notification (Context + Provider)
├── hooks/        hook dùng chung: useAuth, useTheme, useFavorites…
├── router/       AppRouter, RequireAccess (chặn theo đăng nhập / vai trò), GuestRoute
├── constants/    routes, storageKeys (tiền tố wf_), mapLayers, navigation…
├── locales/      vi/translation.json, en/translation.json
└── utils/        format (ngày giờ, đổi đơn vị), validators, weatherCode…
```

### Các trang

| Trang | Nội dung |
|---|---|
| **Bản đồ** (`pages/map`) | Bản đồ Leaflet + nền MapLibre; 12 lớp (nhiệt, mưa, gió…), bản đồ nhiệt nội suy IDW cắt theo ranh giới tỉnh, radar mưa, mũi tên gió, thanh thời gian, cảnh báo 48 giờ, bão / sóng / lũ, popup tỉnh / xã, tìm kiếm, định vị |
| **Dự báo** (`pages/forecast`) | Thẻ hiện tại (hero) + hiệu ứng động theo chỉ số (mưa, gió, áp suất…), tab theo giờ / theo ngày / đối chiếu hôm qua, chất lượng không khí, biển & sóng, mặt trời & mặt trăng, nông nghiệp |
| **Mô phỏng** (`pages/simulation`) | Đợt thời tiết có thật / tự đặt thông số / phiên đã lưu; vẽ vùng trên bản đồ, chạy, theo dõi tiến trình, xem kết quả theo giờ, so sánh thực tế |
| **Dữ liệu & AI** (`pages/data`) | 5 thẻ: dữ liệu đầu vào, quan trắc, xuất Excel, model AI, nguồn dữ liệu |
| **Tài khoản / Quản trị / Thông báo / Đăng nhập** | Hồ sơ, mật khẩu, tùy chọn; quản lý người dùng, vai trò, nhật ký, gửi thông báo |

### Kỹ thuật frontend nên hiểu
- **axiosClient** (`services/axiosClient`): gắn `Authorization: Bearer`, gửi `Accept-Language`; gặp 403 hết hạn hoặc 401
  → gọi refresh rồi gọi lại; refresh thất bại → đăng xuất và gọi lại như khách. 401 `error.forbidden` thì không refresh.
- **Context + Provider** cho trạng thái toàn cục (đăng nhập, theme, tùy chọn). `PreferencesSync`: đăng nhập thì tải tùy
  chọn từ server, đổi tùy chọn thì `PUT /preferences` sau 800 ms (debounce).
- **Hook theo trang** (`useMapConfig`, `usePolling`, `useForecast`…): mỗi hook gói một nguồn dữ liệu + trạng thái tải.
- **Theme sáng / tối theo mặt trời**: tự đổi theo vị trí mặt trời; màu qua token CSS (`styles/theme.css`).
- **Đơn vị theo tùy chọn**: luôn hiển thị qua `formatTemp`, `formatWind` (không viết cứng `°C`, `km/h`).
- **Không dùng dữ liệu giả**: mọi số trên giao diện lấy từ API thật.

---

## 1.7 Chạy thử để hiểu

1. MongoDB ở `localhost:27017`, chạy script `Back_End/database/mongodb/01_…`, `02_…`, `03_…` (một lần).
2. `mvn clean install -DskipTests` trong `Back_End/`.
3. Khởi động theo thứ tự (IntelliJ: cấu hình trong `.run/`, hoặc `start-be.ps1`).
4. `cd Front_End && npm install && npm run dev -- --port 5174`, mở http://localhost:5174.
5. Kiểm tra: `GET http://localhost:8080/api/v1/forecast/hourly?locationId=01&hours=1` trả 200.

Bài tập nhỏ: mở DevTools → Network, bấm một tỉnh trên Bản đồ, xem request nào được gọi, rồi tìm controller tương ứng trong
`Back_End/service1/src/main/java/com/weather/service1/controller/`.

---

## 1.8 Tự kiểm tra

1. Vì sao cần cả `service-registry` và `api-gateway`? Bỏ một trong hai thì sao?
2. Vì sao service vẫn tự kiểm tra JWT dù gateway đã kiểm tra?
3. Client nhận 403 thì phải làm gì? Nhận 401 `error.forbidden` thì sao?
4. Trong một service, nghiệp vụ nằm ở lớp nào? Vì sao controller không gọi thẳng repository?
5. Vì sao không dùng `save()` khi cập nhật document MongoDB?
6. Dự báo trên trang Dự báo đến từ đâu? Có dùng AI không?
7. Frontend gọi API ở đâu? Vì sao không gọi `axios` trực tiếp trong component?
8. Nếu thêm một ngôn ngữ mới cho web thì phải sửa những file nào (cả FE lẫn BE)?

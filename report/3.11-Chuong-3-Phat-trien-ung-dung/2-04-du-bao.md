### 3.5. Phát triển chức năng xem dự báo theo vị trí

#### 1. Mục đích

Chức năng dự báo cho phép người dùng xem diễn biến thời tiết tại một địa điểm cụ thể theo giờ, theo ngày và đối chiếu với số liệu của ngày hôm qua. Chức năng phục vụ mọi tác nhân, giúp trả lời câu hỏi thời tiết ở một nơi cụ thể thay vì phải đọc bản đồ toàn quốc, và là nơi áp dụng tùy chọn đơn vị đo của từng người dùng.

#### 2. Công nghệ và kiến trúc áp dụng

Trang `ForecastPage` chia thành ba thẻ `hourly`, `daily`, `compare`. Thanh chọn vị trí là `LocationBar`, phần đầu trang là `CurrentHero` hiển thị nhiệt độ hiện tại và biểu tượng thời tiết động, các thẻ nội dung gồm `HourlyTab`, `DailyTab`, `CompareTab` cùng các thành phần phụ như `MetricGroups`, `SunMoonCard`, `MarineCard`, `AirQualityCard`. Dữ liệu lấy qua `forecastApi` với các điểm cuối `/api/v1/forecast/hourly`, `/api/v1/forecast/daily`, `/api/v1/forecast/compare-yesterday` và nhóm `/api/v1/locations/**`. Phía máy chủ, `ForecastController` gọi ba lớp nghiệp vụ `HourlyForecastService`, `DailyForecastService`, `CompareYesterdayService`; dữ liệu đọc từ `hourly_forecasts`, `daily_forecasts`, `observed_weather_history` và bản lưu `forecast_archive`.

#### 3. Quy trình hoạt động

Giao diện xác định vị trí theo một trong ba cách: gọi `GET /api/v1/locations/search` khi người dùng nhập tên, gọi `GET /api/v1/locations/resolve` khi người dùng chia sẻ tọa độ, hoặc chọn trực tiếp trên bản đồ thu nhỏ. Sau khi có mã đơn vị hành chính, giao diện gọi `GET /api/v1/forecast/hourly` với tham số `locationId`, `date` và `hours`; dịch vụ kiểm tra số giờ yêu cầu, tra ranh giới hành chính, bảo đảm dữ liệu dự báo còn mới bằng cách gọi nguồn ngoài khi cần, cắt chuỗi giá trị theo ngày và theo số giờ, rồi trả về kèm cờ cảnh báo khi không có dữ liệu. Chế độ theo ngày gọi `GET /api/v1/forecast/daily` với số ngày là bảy hoặc mười; chế độ đối chiếu gọi `GET /api/v1/forecast/compare-yesterday` để ghép giá trị dự báo đã phát hành với giá trị quan trắc của ngày hôm qua theo cùng mốc giờ.

#### 4. Giao diện

![Giao diện dự báo theo giờ](hinh-anh/hinh-23-du-bao-theo-gio.png)

**Hình 41: Giao diện dự báo theo giờ**

![Giao diện đối chiếu dự báo với hôm qua](hinh-anh/hinh-24-doi-chieu-hom-qua.png)

**Hình 42: Giao diện đối chiếu dự báo với hôm qua**

Trang dự báo mở đầu bằng thanh chọn vị trí gồm tên địa điểm đang xem, nút mở danh sách địa điểm gần đây và nút định vị. Bên dưới là khối thông tin hiện tại với nhiệt độ lớn, mô tả trạng thái, cảm nhận thực tế, tầm nhìn, độ ẩm, gió và chỉ số tia cực tím. Ba thẻ chuyển đổi nằm dưới khối này: thẻ theo giờ hiển thị dải các giờ dạng cuộn ngang và biểu đồ nhiệt độ kèm lượng mưa; thẻ theo ngày hiển thị danh sách bảy hoặc mười ngày, mỗi dòng có nhiệt độ cao nhất, thấp nhất và xác suất mưa; thẻ đối chiếu hiển thị hai đường giá trị của hôm qua và hôm nay trên cùng một biểu đồ, kèm bảng chênh lệch. Các thẻ phụ bên dưới hiển thị mặt trời, mặt trăng, chất lượng không khí, hải văn và gợi ý nông nghiệp khi vị trí có dữ liệu tương ứng.

#### 5. Mã nguồn chính

Lớp `forecastApi` khai báo ba lời gọi dự báo với thời gian chờ dài hơn mặc định, vì lần đầu mở một vị trí có thể phải chờ máy chủ gọi nguồn ngoài.

```javascript
getHourly(locationId, { date, hours } = {}, { signal } = {}) {
  return axiosClient
    .get('/forecast/hourly', { params: { locationId, date, hours }, signal, timeout: 25000 })
    .then(unwrap);
},

getDaily(locationId, days = 7, { signal } = {}) {
  return axiosClient
    .get('/forecast/daily', { params: { locationId, days }, signal, timeout: 25000 })
    .then(unwrap);
},

getCompare(locationId, { signal } = {}) {
  return axiosClient
    .get('/forecast/compare-yesterday', { params: { locationId }, signal, timeout: 25000 })
    .then(unwrap);
},
```

Bộ điều khiển `ForecastController` giữ ba điểm cuối tách biệt thay vì gộp vào một điểm cuối có tham số chế độ, nhờ đó mỗi chế độ có kiểu phản hồi riêng và việc kiểm tra tham số không phải rẽ nhánh theo giá trị chuỗi.

```java
@GetMapping("/hourly")
public ApiResponse<HourlyForecastResponse> hourly(@RequestParam String locationId,
                                                  @RequestParam(required = false) String date,
                                                  @RequestParam(required = false) Integer hours) {
    return ApiResponse.ok(hourlyForecastService.hourly(locationId, date, hours));
}

@GetMapping("/daily")
public ApiResponse<DailyForecastResponse> daily(@RequestParam String locationId,
                                                @RequestParam(required = false) Integer days) {
    return ApiResponse.ok(dailyForecastService.daily(locationId, days));
}

@GetMapping("/compare-yesterday")
public ApiResponse<CompareYesterdayResponse> compare(@RequestParam String locationId) {
    return ApiResponse.ok(compareYesterdayService.compare(locationId));
}
```

Lớp `HourlyForecastServiceImpl` kiểm tra giới hạn số giờ, xác định ngày đang xét theo múi giờ Việt Nam, rồi cắt chuỗi giá trị theo hai trường hợp: hôm nay thì lấy từ giờ hiện tại trở đi, ngày khác thì lấy trọn cửa sổ của ngày đó.

```java
int maxHours = props.getForecast().getMaxHours();
int requested = hours == null ? props.getForecast().getDefaultHours() : hours;
if (requested < 1 || requested > maxHours) {
    throw AppException.badRequest("forecast.hours.invalid", maxHours);
}
AdministrativeBoundary boundary = boundaryRepository.findDetailById(locationId)
        .orElseThrow(() -> AppException.notFound("forecast.location.notFound", locationId));
ZoneId zone = TimeUtils.zone(props.getForecast().getTimezone());
boolean upstreamFailed = ensureFresh(locationId, boundary.getCentroid());
HourlyForecastSnapshot snapshot = snapshots.hourly(locationId);

Instant now = Instant.now();
Instant currentHour = now.truncatedTo(ChronoUnit.HOURS);
LocalDate today = TimeUtils.date(now, zone);

LocalDate requestedDate = parseDate(date);
List<HourlyForecastSnapshot.Entry> selected;
if (requestedDate == null || requestedDate.equals(today)) {
    selected = snapshot.items().stream()
            .filter(e -> e.time() != null && !e.time().isBefore(currentHour))
            .limit(requested)
            .toList();
} else {
    selected = windowOfDay(snapshot, requestedDate, zone);
    if (selected.isEmpty()) {
        validateWithinRange(snapshot, requestedDate, zone);
    }
}
```

Việc gọi `ensureFresh` trước khi đọc ảnh chụp cho phép máy chủ chủ động làm mới dữ liệu của vị trí khi bản lưu đã cũ, nhưng vẫn trả về dữ liệu cũ kèm cờ cảnh báo nếu nguồn ngoài lỗi, thay vì từ chối toàn bộ yêu cầu.

#### 6. Kết quả và đánh giá

Chức năng dự báo đã chạy được với ba chế độ, tìm kiếm địa danh, định vị theo tọa độ, danh sách vị trí gần đây và áp dụng đơn vị đo theo tùy chọn. Các trường hợp đã kiểm thử gồm: xem giờ của hôm nay, xem giờ của ngày mai, yêu cầu vượt quá số giờ cho phép, vị trí không tồn tại, nguồn ngoài không phản hồi, ngày chưa có dữ liệu và đối chiếu khi thiếu số liệu quan trắc. Hạn chế là dữ liệu dự báo phụ thuộc dịch vụ khí tượng bên ngoài; khi dịch vụ này gián đoạn kéo dài, người dùng chỉ thấy bản lưu gần nhất kèm cảnh báo, và chế độ đối chiếu không thể hiển thị đủ hai mươi bốn giờ nếu trạm quan trắc thiếu bản ghi.

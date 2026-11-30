### 3.4. Phát triển chức năng xem bản đồ thời tiết thời gian thực

#### 1. Mục đích

Chức năng bản đồ là màn hình trung tâm, cho phép quan sát mười hai lớp dữ liệu thời tiết trên phạm vi toàn quốc, theo cấp tỉnh hoặc cấp xã, tại thời điểm hiện tại hoặc một giờ dự báo trên thanh thời gian. Chức năng phục vụ mọi tác nhân, kể cả khách chưa đăng nhập, và là điểm vào cho các chức năng dự báo, cảnh báo và địa điểm yêu thích.

#### 2. Công nghệ và kiến trúc áp dụng

Trang `MapPage` dựng bản đồ Leaflet với ba lớp chồng theo thứ tự: lớp bản đồ nền véc tơ do `BasemapLayer` quản lý, lớp bản đồ nhiệt do `HeatmapLayer` vẽ trên khung nhìn, lớp ranh giới tỉnh và xã do `ChoroplethLayer` tô màu theo giá trị. Thanh thời gian là `MapTimeline`, bảng chọn lớp là `MapLayerPanel` và `MapLayerSheet`, chú giải là `MapLegend`, các lớp phủ chuyên biệt gồm `MarineLayer`, `StormLayer`, `FloodLayer`. Dữ liệu được lấy qua `mapApi` với các điểm cuối `/api/v1/map/weather`, `/api/v1/map/weather/grid`, `/api/v1/map/weather/times`, `/api/v1/map/config`, `/api/v1/map/boundaries/**`. Phía máy chủ, `WeatherMapController` và `BoundaryController` tiếp nhận yêu cầu, `WeatherQueryService` đọc ảnh chụp thời tiết trong bộ nhớ đệm Hazelcast hoặc bản ghi dự báo lưới trong MongoDB.

#### 3. Quy trình hoạt động

Khi mở trang, giao diện gọi đồng thời `GET /api/v1/map/config` để lấy cấu hình khung nhìn, danh mục lớp và thang màu; `GET /api/v1/map/boundaries/provinces` để lấy ranh giới ba mươi bốn tỉnh; và `GET /api/v1/map/weather/times` để lấy danh sách mốc giờ của thanh thời gian. Khi người dùng chọn lớp và thời điểm, giao diện gọi `GET /api/v1/map/weather` cho dữ liệu cấp tỉnh hoặc cấp xã, và gọi `GET /api/v1/map/weather/grid` khi bật bản đồ nhiệt. Dịch vụ kiểm tra mã lớp có đang hoạt động hay không, kiểm tra cấp hiển thị, làm tròn thời điểm về đầu giờ và đối chiếu với khoảng cho phép; sau đó chọn nguồn dữ liệu phù hợp: ảnh chụp hiện tại trong bộ đệm cho lớp thời gian thực, bản ghi dự báo lưới cho giờ tương lai, và ảnh chụp mười lăm phút cho các lớp không có trong dự báo giờ. Phản hồi gồm giá trị đã chuyển đổi theo đơn vị hiển thị, thời điểm quan sát, nguồn dữ liệu và cờ báo dữ liệu cũ.

#### 4. Giao diện

![Giao diện bản đồ thời tiết toàn quốc](hinh-anh/hinh-21-ban-do-thoi-tiet.png)

**Hình 39: Giao diện bản đồ thời tiết toàn quốc**

![Giao diện chọn lớp dữ liệu và chú giải bản đồ](hinh-anh/hinh-22-chon-lop-du-lieu.png)

**Hình 40: Giao diện chọn lớp dữ liệu và chú giải bản đồ**

Màn hình bản đồ chiếm toàn bộ khung nhìn, với thanh công cụ nổi ở góc trên bên trái gồm ô tìm kiếm địa danh và nút định vị, dải nút chọn lớp nhanh ở phía dưới, và thanh thời gian nổi ở đáy màn hình. Thanh thời gian có nút phát hoặc dừng tự động chạy qua các giờ, nhãn giờ đang xem dạng "Hiện tại" hoặc "Dự báo lúc ... sau ... giờ", và thanh trượt có mốc chuyển ngày. Bảng chọn lớp chia thành nhóm lớp chính và nhóm lớp mở rộng gồm chất lượng không khí, hải văn, bão và lũ; mỗi lớp có biểu tượng và đơn vị. Chú giải nằm ở góc dưới bên trái, hiển thị thang màu và giá trị nhỏ nhất, lớn nhất của lớp đang xem. Bảng bên phải có hai thẻ "Cảnh báo" và "Địa điểm của tôi"; trên màn hình hẹp, bảng này chuyển thành bảng trượt từ đáy lên.

#### 5. Mã nguồn chính

Lớp gọi dịch vụ `mapApi` gom các điểm cuối bản đồ về một chỗ, trong đó dữ liệu lớp và dữ liệu lưới dùng chung tham số thời điểm nhưng trả về hai cấu trúc khác nhau.

```javascript
getLayerWeather({ layer, level = 'province', province, time, signal }) {
  const params = { layer, level };
  if (level === 'commune') params.province = province;
  if (time) params.time = time;
  return axiosClient.get('/map/weather', { params, signal }).then(unwrap);
},

getGridWeather({ layer, time, signal }) {
  return axiosClient.get('/map/weather/grid', { params: time ? { layer, time } : { layer }, signal }).then(unwrap);
},

getWeatherTimes({ signal } = {}) {
  return axiosClient.get('/map/weather/times', { signal }).then(unwrap);
},
```

Ba hàm trên cho thấy giao diện không tự suy ra danh sách giờ khả dụng mà lấy từ máy chủ, nhờ đó thanh thời gian luôn khớp với dữ liệu thực có. Tham số `signal` cho phép hủy yêu cầu cũ khi người dùng kéo thanh thời gian liên tục.

Thành phần `HeatmapLayer` tính ảnh nội suy từ các điểm lưới và chỉ vẽ lại khi dấu vân tay của dữ liệu thay đổi, tránh việc tải lại định kỳ cùng dữ liệu mà vẫn sinh ảnh mới.

```javascript
const signature = useMemo(() => heatmapSignature(grid, layer), [grid, layer]);

useEffect(() => {
  if (!signature || !geojson) {
    setUrl(null);
    return undefined;
  }
  let active = true;
  const job = renderHeatmap({ points: grid.points, layer, geojson, bounds: VIETNAM_BOUNDS });
  job.promise
    .then((blob) => active && blob && setUrl(URL.createObjectURL(blob)))
    .catch(() => active && setUrl(null));
  return () => {
    active = false;
    job.cancel();
  };
}, [signature, geojson, theme]);
```

Cờ `active` và lời gọi `job.cancel()` trong hàm dọn dẹp xử lý trường hợp người dùng đổi lớp hoặc đổi giờ trước khi ảnh cũ vẽ xong, tránh việc ảnh của lớp trước ghi đè ảnh của lớp mới.

Trang `MapPage` xếp các lớp theo thứ tự bằng `Pane` có chỉ số độ sâu xác định, nhờ đó bản đồ nhiệt luôn nằm dưới ranh giới tỉnh và ranh giới tỉnh luôn nằm dưới nhãn tên.

```javascript
<Pane name={MAP_PANES.HEATMAP.name} style={{ zIndex: MAP_PANES.HEATMAP.zIndex }}>
  {heatmapOn && (
    <HeatmapLayer
      grid={gridWeather.grid}
      layer={heatmapLayer}
      geojson={geojson}
      theme={resolved}
      visible={heatmapVisible}
      opacity={heatmapOpacity}
      onReadyChange={setHeatmapReady}
    />
  )}
</Pane>

<Pane name={MAP_PANES.PROVINCES.name} style={{ zIndex: MAP_PANES.PROVINCES.zIndex }}>
  <ChoroplethLayer
    data={geojson}
    layer={layer}
    getValue={getProvinceValue}
    styleBase={provinceStyle}
    getTitle={(f) => f.properties.name}
    selectedCode={selectedProvince}
    onSelect={selectProvince}
  />
</Pane>
```

Điểm cuối `GET /api/v1/map/weather` được khai báo trong `WeatherMapController`; chú thích của phương thức liệt kê đúng mười hai mã lớp và hai cấp hiển thị, giúp việc kiểm tra tham số ở lớp nghiệp vụ có căn cứ.

```java
@GetMapping
public ApiResponse<LayerValuesResponse> layer(@RequestParam String layer,
                                              @RequestParam(required = false) String level,
                                              @RequestParam(required = false) String province,
                                              @RequestParam(required = false) String time) {
    return ApiResponse.ok(queryService.layer(layer, level, province, time));
}
```

Lớp `WeatherQueryServiceImpl` chọn nguồn dữ liệu theo cấp hiển thị và theo thời điểm. Với cấp tỉnh và thời điểm hiện tại, lớp thời gian thực lấy từ ảnh chụp hiện tại; các lớp khác lấy từ dự báo giờ và quay về ảnh chụp mười lăm phút khi thiếu.

```java
Instant hour = parseTime(time);
Instant shown = hour == null ? currentHour() : hour;
List<LayerValuesResponse.LayerValue> values = new ArrayList<>();
Instant newest = null;
boolean stale;
if (lv.equals(PROVINCE)) {
    Map<String, WeatherSnapshotEntry> regions = snapshots.regions().values();
    boolean realtime = hour == null && WeatherLayers.REALTIME.contains(key);
    WeatherSnapshot forecast = realtime ? null : snapshots.forecast(shown);
    boolean fromForecast = forecast != null && !forecast.values().isEmpty();
    for (UnitCatalog.ProvinceInfo p : catalog.provinces()) {
        WeatherSnapshotEntry e = fromForecast ? forecast.values().get(p.code()) : null;
        if (e == null && hour == null) {
            // Hiện tại: thiếu dự báo của điểm tỉnh thì dùng số liệu 15 phút (lớp có trường đó, vd. độ ẩm, gió giật).
            e = regions.get(p.code());
        }
        if (e != null && e.metrics() != null) {
            values.add(snapshotMapper.toLayerValue(p.code(), key, layer.metricField(), e.metrics(), p.lat(), p.lon()));
            newest = max(newest, e.observedAt());
        }
    }
    stale = fromForecast ? isForecastStale(forecast.issuedAt()) : isStale(newest);
}
return snapshotMapper.toLayerValues(key, layer, newest, shown, stale, values);
```

#### 6. Kết quả và đánh giá

Chức năng bản đồ đã chạy được với mười hai lớp dữ liệu ở hai cấp hiển thị, thanh thời gian hai mươi bốn bước, bản đồ nhiệt nội suy và bốn nhóm lớp phủ. Các trường hợp đã kiểm thử gồm: chuyển lớp khi đang tải, chọn giờ tương lai, chọn cấp xã khi chưa chọn tỉnh, mất kết nối tới nguồn dữ liệu nền, dữ liệu cũ hơn ngưỡng và màn hình có kích thước hẹp. Hạn chế là bản đồ nhiệt được tính trên trình duyệt nên lần vẽ đầu có thể mất gần một giây trên máy cấu hình thấp; ngoài ra dữ liệu lớp phủ biển và lũ phụ thuộc hoàn toàn vào dịch vụ bên ngoài nên khi nguồn lỗi thì chỉ hiển thị dữ liệu đã lưu gần nhất.

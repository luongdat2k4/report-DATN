### 3.6. Phát triển chức năng xem cảnh báo thời tiết và quản lý địa điểm yêu thích

#### 1. Mục đích

Chức năng cảnh báo tổng hợp các hiện tượng thời tiết nguy hiểm trong bốn mươi tám giờ tới cho từng tỉnh và đánh giá khả năng gặp mưa trong khung giờ đi làm của người dùng. Kèm theo đó, người dùng đã đăng nhập có thể lưu danh sách địa điểm quan tâm để theo dõi nhanh. Chức năng phục vụ mọi tác nhân ở phần xem cảnh báo; phần lưu địa điểm và khung giờ chỉ dành cho người dùng đã đăng nhập.

#### 2. Công nghệ và kiến trúc áp dụng

Phía giao diện, bảng bên phải của trang bản đồ là `MapSidePanel` với hai thẻ `AdvisoryList` và `FavoritesList`; danh sách cảnh báo dùng `AdvisoryRow`, `AdvisoryBadges`, `AdvisoryIcon`, bộ lọc dùng `AdvisoryFilter`, chi tiết tỉnh dùng `AdvisoryForecast`. Trạng thái địa điểm yêu thích do `useFavorites` quản lý, khung giờ đi làm do `CommuteWindowsPanel` trong trang tài khoản quản lý. Phía máy chủ, `AdvisoryController` và `FavoriteController` tiếp nhận yêu cầu; `AdvisoryServiceImpl` đánh giá cảnh báo từ chuỗi dự báo và lưu kết quả trong bộ đệm Hazelcast; `FavoriteServiceImpl` đọc và ghi ba trường `watchedRegionCodes`, `commuteWindows`, `updatedAt` trong bộ sưu tập `user_preferences`.

#### 3. Quy trình hoạt động

Giao diện gọi `GET /api/v1/map/advisories` để lấy danh sách cảnh báo đang hiệu lực của ba mươi bốn tỉnh, sắp theo mức giảm dần rồi theo thời điểm bắt đầu. Khi người dùng chọn một tỉnh, giao diện gọi `GET /api/v1/map/advisories/{regionCode}` kèm tham số `commute` nếu người dùng muốn xem theo khung giờ tùy chọn; nếu không truyền, dịch vụ dùng khung giờ đã lưu của người dùng hoặc khung mặc định. Với địa điểm yêu thích, giao diện gọi `GET /api/v1/geo/favorites` và `PUT /api/v1/geo/favorites`; với khung giờ đi làm, giao diện gọi `PUT /api/v1/geo/favorites/commute`. Dịch vụ kiểm tra số lượng địa điểm theo cấu hình, kiểm tra từng mã tỉnh có trong danh mục, kiểm tra số khung giờ và thứ tự giờ bắt đầu nhỏ hơn giờ kết thúc, sau đó cập nhật duy nhất các trường liên quan để không ghi đè các tùy chọn khác của người dùng. Mọi yêu cầu tới `/api/v1/geo/**` đều phải kèm mã thông báo; dịch vụ tự kiểm tra vì đường dẫn này nằm trong danh sách công khai của cổng.

#### 4. Giao diện

![Giao diện bảng cảnh báo và địa điểm yêu thích](hinh-anh/hinh-25-canh-bao-va-dia-diem.png)

**Hình 43: Giao diện bảng cảnh báo và địa điểm yêu thích**

Bảng bên phải có hai thẻ nằm cạnh nhau ở đầu bảng. Thẻ cảnh báo hiển thị bộ lọc theo loại hiện tượng và mức độ, bên dưới là danh sách mỗi tỉnh một dòng kèm huy hiệu màu theo mức thông tin, cảnh báo hoặc nguy hiểm, số lượng cảnh báo còn lại và thời gian bắt đầu. Khi chọn một tỉnh, bảng chuyển sang chế độ chi tiết gồm danh sách cảnh báo kèm giá trị đỉnh và phần dự báo mưa cho từng khung giờ đi làm của hôm nay và ngày mai. Thẻ địa điểm hiển thị các tỉnh đã lưu dưới dạng dòng có tên tỉnh, nhiệt độ, xác suất mưa và biểu tượng cảnh báo thu nhỏ; nếu chưa đăng nhập, thẻ hiển thị lời mời đăng nhập thay vì danh sách rỗng. Nút chỉnh sửa danh sách mở bảng chọn tỉnh có ô tìm kiếm; nút lưu chỉ bật khi danh sách thay đổi so với dữ liệu đã tải.

#### 5. Mã nguồn chính

Lớp `mapApi` khai báo hai lời gọi cảnh báo; hàm thứ hai chuyển danh sách khung giờ thành chuỗi theo đúng định dạng máy chủ mong đợi.

```javascript
getAdvisories({ signal } = {}) {
  return axiosClient.get('/map/advisories', { signal }).then(unwrap);
},

getRegionAdvisory(code, commute, { signal } = {}) {
  const param = Array.isArray(commute) ? commute.map((w) => `${w.start}-${w.end}`).join(',') : commute;
  return axiosClient
    .get(`/map/advisories/${encodeURIComponent(code)}`, { params: param ? { commute: param } : undefined, signal })
    .then(unwrap);
},
```

Bộ điều khiển `AdvisoryController` cho phép mã thông báo là tùy chọn: khách vẫn xem được cảnh báo, còn người dùng đã đăng nhập thì có thêm khung giờ đã lưu.

```java
@GetMapping("/{regionCode}")
public ApiResponse<RegionAdvisoryResponse> region(@PathVariable String regionCode,
                                                  @RequestParam(required = false) String commute,
                                                  @AuthenticationPrincipal JwtUserPrincipal user) {
    return ApiResponse.ok(advisoryService.region(regionCode, commute, CurrentUserUtils.userId(user)));
}
```

Lớp `AdvisoryServiceImpl.region` tra tỉnh, chọn khung giờ theo thứ tự ưu tiên tham số truyền vào, khung đã lưu của người dùng, rồi khung mặc định; sau đó đánh giá chuỗi dự báo, gộp thêm cảnh báo thiên tai từ nguồn bên ngoài và tính kết luận cho từng khung giờ.

```java
String code = regionCode == null ? "" : regionCode.trim();
UnitCatalog.ProvinceInfo p = catalog.province(code)
        .orElseThrow(() -> AppException.notFound("boundary.province.notFound", code));
List<CommuteWindow> windows = commuteWindows(commute, userId);
Instant now = Instant.now();
Optional<ForecastSeries> cached = cachedSeries(p.code()).or(() -> fetch(p.code()));
List<ForecastPoint> series = cached.map(s -> window(s, now)).orElse(List.of());
List<Advisory> all = new ArrayList<>(rules.evaluate(series, now));
all.addAll(hazards(now).getOrDefault(p.code(), List.of()));
List<AdvisoryItemResponse> items = rules.finish(all, now).stream().map(a -> item(p, a)).toList();
List<RegionAdvisoryResponse.Commute> outlook = rules.commute(series, windows, now).stream()
        .map(c -> advisoryMapper.toCommute(c, commuteMessage(c))).toList();
return advisoryMapper.toRegion(p.code(), p.name(), cached.map(ForecastSeries::issuedAt).orElse(null), items, outlook);
```

Việc đánh giá cảnh báo dựa trên chuỗi dự báo đã có trong bộ đệm thay vì gọi lại nguồn ngoài giúp thời gian phản hồi của điểm cuối này ổn định, kể cả khi nhiều người cùng mở bảng cảnh báo.

Phía địa điểm, `FavoriteServiceImpl.saveRegions` loại bỏ mã trùng và mã rỗng trước khi kiểm tra giới hạn, nhờ đó danh sách gửi lên có phần tử lặp vẫn được xử lý đúng.

```java
String uid = CurrentUserUtils.requireUser(userId);
Set<String> codes = new LinkedHashSet<>();
for (String c : request.regionCodes() == null ? List.<String>of() : request.regionCodes()) {
    if (c != null && !c.isBlank()) {
        codes.add(c.trim());
    }
}
int max = props.getGeo().getMaxFavorites();
if (codes.size() > max) {
    throw AppException.badRequest("geo.favorites.tooMany", max);
}
for (String c : codes) {
    if (catalog.province(c).isEmpty()) {
        throw AppException.badRequest("geo.favorites.region.invalid", c);
    }
}
return response(preferenceRepository.setWatchedRegionCodes(uid, List.copyOf(codes), Instant.now()));
```

Lớp `FavoriteController` cho thấy hai thao tác ghi dùng chung một đường dẫn gốc nhưng khác phương thức và khác nội dung, nhờ đó giao diện chỉ cần một tài nguyên cho toàn bộ phần địa điểm yêu thích.

```java
@GetMapping(ApiPaths.GEO_FAVORITES)
public ApiResponse<FavoritesResponse> get(@AuthenticationPrincipal JwtUserPrincipal user) {
    return ApiResponse.ok(favoriteService.get(CurrentUserUtils.userId(user)));
}

@PutMapping(ApiPaths.GEO_FAVORITES)
public ApiResponse<FavoritesResponse> save(@Valid @RequestBody FavoritesRequest request,
                                           @AuthenticationPrincipal JwtUserPrincipal user) {
    return ApiResponse.ok(favoriteService.saveRegions(CurrentUserUtils.userId(user), request));
}

@PutMapping(ApiPaths.GEO_FAVORITES_COMMUTE)
public ApiResponse<FavoritesResponse> saveCommute(@Valid @RequestBody CommuteWindowsRequest request,
                                                 @AuthenticationPrincipal JwtUserPrincipal user) {
    return ApiResponse.ok(favoriteService.saveCommuteWindows(CurrentUserUtils.userId(user), request));
}
```

#### 6. Kết quả và đánh giá

Chức năng cảnh báo và địa điểm yêu thích đã chạy được với các loại cảnh báo nắng nóng, rét, mưa lớn, gió mạnh, độ ẩm cao, sương mù, dông và bão, cùng ba mức cảnh báo, bộ lọc theo loại và theo mức, và khung giờ đi làm tùy chọn. Các trường hợp đã kiểm thử gồm: không có cảnh báo nào, tỉnh không tồn tại, người dùng chưa đăng nhập, lưu quá số địa điểm cho phép, mã tỉnh không hợp lệ, khung giờ sai thứ tự và khung giờ rỗng. Hạn chế là ngưỡng cảnh báo được cấu hình theo từng loại hiện tượng nên chưa phản ánh được đặc điểm vi khí hậu của từng địa phương; ngoài ra phần dự báo mưa cho khung giờ đi làm chỉ dùng dữ liệu của tỉnh lỵ, chưa chi tiết tới cấp xã.

### 3.7. Phát triển chức năng tạo và chạy kịch bản mô phỏng thời tiết

#### 1. Mục đích

Chức năng mô phỏng cho phép nhà nghiên cứu thay đổi sáu tham số khí tượng trong một phạm vi và khoảng thời gian xác định, sau đó chạy mô hình học sâu để quan sát hệ quả. Chức năng phục vụ nhà nghiên cứu và quản trị viên, giúp kiểm chứng giả thuyết về ảnh hưởng của thay đổi nhiệt độ, độ ẩm, mưa, gió, khí áp và mây mà không cần chạy lại mô hình số trị đầy đủ.

#### 2. Công nghệ và kiến trúc áp dụng

Trang `SimulationPage` có hai thẻ "Kịch bản mới" và "Phiên đã lưu"; thẻ thứ nhất dùng `ScenarioEditor`, bên trong gồm `AreaField`, `ScenarioMap`, `ParamSlider`, `ParamChips`, `BaselinePreview`, `AvailabilityBanner` và `RunProgress`. Bản đồ vẽ vùng dùng `DrawLayer` trên nền Leaflet, các tham số lấy từ `useSimulationMeta`. Phía máy chủ, `SimulationController` cung cấp danh mục tham số, giới hạn, vùng khí hậu và số liệu nền; `ScenarioController` lưu và chạy kịch bản; `ScenarioServiceImpl` kiểm tra và phân giải vùng; `SimulationRunServiceImpl` kiểm tra điều kiện sẵn sàng rồi tạo phiên; `SimulationExecutionServiceImpl` chạy nền, dựng đường nền và gọi `AiEngineClient`. Kết quả ghi vào `simulation_sessions` và `simulation_results`.

#### 3. Quy trình hoạt động

Giao diện lần lượt gọi `GET /api/v1/simulation/params`, `/limits`, `/zones` để dựng biểu mẫu, sau đó gọi `GET /api/v1/simulation/baseline` khi người dùng muốn xem trước số liệu nền. Khi lưu, giao diện gửi `POST /api/v1/simulation/scenarios` với tên, mô tả, vùng tác động, khoảng thời gian và bộ tham số; dịch vụ kiểm tra từng tham số theo khoảng và bước nhảy, kiểm tra thời lượng, phân giải vùng theo ba kiểu, với vùng tự vẽ thì chuẩn hóa đa giác và tìm các tỉnh giao cắt bằng truy vấn hình học. Khi chạy, giao diện gọi `POST /api/v1/simulation/scenarios/{id}/runs`; dịch vụ chọn phiên bản mô hình đang triển khai, kiểm tra máy chủ suy luận đã nạp mô hình chưa, tạo phiên ở trạng thái chờ rồi đưa vào hàng đợi. Tiến trình nền chuyển phiên sang đang chạy, dựng chuỗi giá trị nền cho từng tỉnh, gửi yêu cầu `POST /v1/simulate` tới máy chủ suy luận kèm tham số chung và tham số riêng của từng vùng, ghi kết quả và cập nhật tiến độ. Giao diện hỏi lại trạng thái phiên theo chu kỳ cho tới khi phiên hoàn tất hoặc thất bại.

#### 4. Giao diện

![Giao diện tạo kịch bản mô phỏng](hinh-anh/hinh-26-tao-kich-ban-mo-phong.png)

**Hình 44: Giao diện tạo kịch bản mô phỏng**

![Giao diện theo dõi tiến độ chạy mô phỏng](hinh-anh/hinh-27-tien-do-chay-mo-phong.png)

**Hình 45: Giao diện theo dõi tiến độ chạy mô phỏng**

Thẻ kịch bản mới chia thành hai cột: cột trái là biểu mẫu, cột phải là bản đồ xem trước. Biểu mẫu gồm tên và mô tả kịch bản, khối chọn vùng với ba lựa chọn tỉnh, vùng khí hậu và vẽ tay; khi chọn vẽ tay, bản đồ chuyển sang chế độ thêm đỉnh, hiển thị số đỉnh đã đặt và nút đóng vùng. Bên dưới là thời điểm bắt đầu, số giờ mô phỏng và danh sách sáu thanh trượt tham số, mỗi thanh có nhãn, đơn vị, giá trị mặc định và nút đặt lại. Khối xem trước số liệu nền hiển thị nhiệt độ và lượng mưa của các tỉnh bị ảnh hưởng theo giờ. Nút lưu và nút chạy nằm ở cuối biểu mẫu; nút chạy bị khóa kèm biểu ngữ khi chưa có mô hình được triển khai hoặc máy chủ suy luận không phản hồi. Sau khi chạy, thanh tiến độ hiển thị trạng thái, phần trăm hoàn thành và nút mở kết quả khi xong.

#### 5. Mã nguồn chính

Lớp `simulationApi` gom các lời gọi mô phỏng; phần chạy kịch bản trả về ngay một phiên ở trạng thái chờ thay vì chờ kết quả, phù hợp với xử lý nền.

```javascript
createScenario: (payload) => axiosClient.post(`${SIM}/scenarios`, payload).then(unwrap),

updateScenario: (id, payload) => axiosClient.put(scenarioPath(id), payload).then(unwrap),

deleteScenario: (id) => axiosClient.delete(scenarioPath(id)).then(unwrap),

runScenario: (id, payload = {}) => axiosClient.post(`${scenarioPath(id)}/runs`, payload).then(unwrap),
```

Lớp `ScenarioServiceImpl` dùng chung một hàm `apply` cho cả tạo mới và cập nhật, nhờ đó hai đường dẫn không thể có quy tắc kiểm tra khác nhau.

```java
private void apply(SimulationScenario scenario, ScenarioRequest request, Instant now) {
    Map<String, Double> params = rules.params(request.adjustedParams());
    SimulationRules.Period period = rules.period(request.period().start(), request.period().hours());
    ResolvedArea area = resolveArea(request.area());
    rules.checkRegionCount(area.regionCodes());

    scenario.setName(request.name().trim());
    scenario.setDescription(request.description() == null || request.description().isBlank() ? null
            : request.description().trim());
    scenario.setAreaType(area.type());
    scenario.setTargetRegionCode(area.regionCode());
    scenario.setTargetZoneCode(area.zoneCode());
    scenario.setCustomAreas(area.customAreas());
    scenario.setRegionCodes(area.regionCodes());
    scenario.setPeriod(SimulationScenario.ScenarioPeriod.builder()
            .start(period.start()).end(period.end()).hours(period.hours()).build());
    scenario.setAdjustedParams(params);
    scenario.setUpdatedAt(now);
}
```

Với vùng tự vẽ, dịch vụ chuẩn hóa đa giác, truy vấn các tỉnh có ranh giới giao với đa giác và từ chối kịch bản nếu vùng không phủ lên tỉnh nào.

```java
for (ScenarioRequest.CustomArea a : requested) {
    Map<String, Object> polygon;
    List<String> codes;
    try {
        polygon = GeoJsonUtils.normalizePolygon(a.polygon());
        codes = boundaryRepository.findIntersectingCodes(SimulationStatuses.LEVEL_PROVINCE, polygon);
    } catch (IllegalArgumentException e) {
        throw AppException.badRequest(MessageKeys.AREA_POLYGON_INVALID);
    }
    if (codes.isEmpty()) {
        throw AppException.badRequest(MessageKeys.AREA_EMPTY);
    }
    Map<String, Double> params = rules.params(a.adjustedParams());
    areas.add(SimulationScenario.CustomArea.builder()
            .name(trim(a.name()))
            .polygon(polygon)
            .affectedRegionCodes(codes)
            .adjustedParams(params)
            .build());
    all.addAll(codes);
}
```

Lớp `SimulationRunServiceImpl` kiểm tra ba điều kiện theo thứ tự: có phiên bản mô hình phù hợp, máy chủ suy luận còn sống, và mô hình đã được nạp. Mỗi điều kiện trả về một lý do riêng để giao diện hiển thị đúng hướng dẫn.

```java
session = sessionRepository.insert(session);
try {
    executionService.execute(session.getId());
} catch (TaskRejectedException e) {
    log.warn("Hàng đợi mô phỏng đầy, bỏ phiên {}", session.getId());
    sessionRepository.deleteById(session.getId());
    throw AppException.serviceUnavailable(MessageKeys.QUEUE_FULL);
}
return sessionMapper.toResponse(session, scenario.getName(), null);
```

Khi hàng đợi đầy, phiên vừa tạo bị xóa thay vì để lại một bản ghi chờ vô hạn; đây là điểm khác biệt so với cách xử lý thông thường là giữ lại để chạy sau, và được chọn vì hàng đợi chỉ có sức chứa hai mươi và tối đa bốn luồng chạy nên khả năng tồn đọng kéo dài là thấp.

Tiến trình nền trong `SimulationExecutionServiceImpl` dựng đường nền trước khi gọi máy chủ suy luận, sau đó ghi kết quả theo từng cặp tỉnh và giờ, và kiểm tra lại trạng thái phiên trước khi đánh dấu hoàn tất.

```java
Instant start = session.getPeriodStart();
int hours = session.getForecastHours();
List<String> codes = session.getRegionCodes();

Map<String, List<BaselinePoint>> baseline = baselineService.loadBaseline(codes, start, hours);
if (!sessionRepository.updateProgress(sessionId, SimulationStatuses.PROGRESS_BASELINE)) {
    return;
}

EngineSimulateResponse response = engine.simulate(buildRequest(session, baseline));
if (!sessionRepository.updateProgress(sessionId, SimulationStatuses.PROGRESS_ENGINE_DONE)) {
    return;
}

List<SimulationResult> results = buildResults(session, baseline, response);
if (results.isEmpty()) {
    fail(sessionId, MessageKeys.RUN_EMPTY_RESULT, null);
    return;
}
resultRepository.insert(results);
if (!sessionRepository.markCompleted(sessionId, Instant.now())) {
    // Phiên bị xóa / đánh dấu lỗi trong lúc chạy: bỏ kết quả mồ côi.
    resultRepository.deleteBySessionIds(List.of(sessionId));
    return;
}
```

Mỗi lần cập nhật tiến độ đều trả về cờ thành công; nếu phiên đã bị xóa hoặc bị đánh dấu lỗi trong lúc chạy, tiến trình dừng ngay và xóa kết quả vừa ghi để tránh dữ liệu mồ côi.

#### 6. Kết quả và đánh giá

Chức năng mô phỏng đã chạy được với ba kiểu vùng, sáu tham số điều chỉnh, thời lượng tới bảy mươi hai giờ, chạy nền và theo dõi tiến độ. Các trường hợp đã kiểm thử gồm: tham số ngoài khoảng, mã tham số không tồn tại, vùng vẽ ít hơn ba đỉnh, vùng không giao tỉnh nào, thời lượng vượt giới hạn, chưa có mô hình triển khai, máy chủ suy luận ngoại tuyến, hàng đợi đầy và phiên bị xóa khi đang chạy. Hạn chế là mô hình chỉ nhận đầu vào theo tỉnh nên kết quả của vùng vẽ tay vẫn được tổng hợp ở mức tỉnh; ngoài ra thời gian chờ một phiên phụ thuộc số tỉnh và số giờ, chưa có cơ chế chia nhỏ một phiên dài thành nhiều đoạn chạy song song.

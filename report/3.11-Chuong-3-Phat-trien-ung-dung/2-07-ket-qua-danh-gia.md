### 3.8. Phát triển chức năng xem kết quả và đánh giá sai số của mô phỏng

#### 1. Mục đích

Chức năng này cho phép nhà nghiên cứu xem kết quả của một phiên mô phỏng đã hoàn tất theo giờ và theo tỉnh, so sánh với đường nền, và đánh giá sai số so với số liệu quan trắc thực tế. Chức năng phục vụ nhà nghiên cứu và quản trị viên, là bước cuối của quy trình mô phỏng và là căn cứ để quyết định có tin dùng một kịch bản hay không.

#### 2. Công nghệ và kiến trúc áp dụng

Phía giao diện, thẻ "Phiên đã lưu" dùng `SavedTab`, `SessionsTable`, `ScenariosTable`; trang chi tiết phiên là `SessionDetail`, bên trong gồm `SimTimeline`, `ResultMap`, `RegionTable`, `RegionChart`, `NotePanel` và `EvaluationPanel`. Bản đồ kết quả dùng `ResultMap` với hai lớp tô màu theo giá trị nền và giá trị mô phỏng. Phía máy chủ, `SessionController` cung cấp danh sách giờ, kết quả theo giờ, kết quả theo tỉnh và hai điểm cuối đánh giá; `SessionService` đọc kết quả, `EvaluationServiceImpl` đối chiếu với `observed_weather_history` và ghi vào `simulation_evaluations`, phần tóm tắt được lưu ngược vào phiên.

#### 3. Quy trình hoạt động

Giao diện gọi `GET /api/v1/simulation/sessions` để lấy danh sách phiên, sau đó `GET /sessions/{id}` và `GET /sessions/{id}/timeline` để lấy thông tin và các giờ có kết quả. Khi chọn một giờ, giao diện gọi `GET /sessions/{id}/results?time=...` và nhận về danh sách tỉnh kèm giá trị nền, giá trị mô phỏng và nguồn của đường nền; khi chọn một tỉnh, giao diện gọi `GET /sessions/{id}/results/{regionCode}` để lấy chuỗi theo giờ. Khi người dùng yêu cầu đánh giá, giao diện gọi `POST /sessions/{id}/evaluation`; dịch vụ kiểm tra phiên đã hoàn tất, lấy các giờ không vượt quá hiện tại, tra quan trắc theo giờ của tỉnh tương ứng (với đơn vị cấp xã thì dùng tỉnh cha), tính sai số cho từng cặp giá trị, xóa kết quả đánh giá cũ, ghi kết quả mới và cập nhật tóm tắt vào phiên. Lần xem sau, giao diện gọi `GET /sessions/{id}/evaluation` để đọc bản đã lưu thay vì tính lại.

#### 4. Giao diện

![Giao diện kết quả mô phỏng theo giờ](hinh-anh/hinh-28-ket-qua-mo-phong.png)

**Hình 46: Giao diện kết quả mô phỏng theo giờ**

![Giao diện đánh giá sai số so với quan trắc](hinh-anh/hinh-29-danh-gia-sai-so.png)

**Hình 47: Giao diện đánh giá sai số so với quan trắc**

Trang chi tiết phiên có thanh tiêu đề gồm tên kịch bản, tên mô hình và phiên bản, trạng thái và nút quay lại. Bên dưới là thanh thời gian của phiên với các giờ có kết quả. Khu vực chính gồm bản đồ so sánh hai lớp nền và mô phỏng, bảng theo tỉnh với ba cột giá trị nền, giá trị mô phỏng và chênh lệch, và biểu đồ chuỗi thời gian của tỉnh đang chọn. Bảng đánh giá nằm ở cuối trang, gồm dòng độ phủ cho biết số giờ và số tỉnh đã đối chiếu trên tổng số, bảng độ đo theo từng chỉ số và bảng theo tỉnh của chỉ số đang chọn; nút yêu cầu đánh giá chỉ bật khi phiên đã có giờ trong quá khứ. Khung ghi chú cho phép lưu nhận xét của người chạy ngay dưới phần kết quả.

#### 5. Mã nguồn chính

Lớp `simulationApi` chia kết quả thành ba lời gọi theo độ chi tiết: danh sách giờ, kết quả một giờ và chuỗi của một tỉnh. Cách chia này tránh việc tải toàn bộ kết quả của mọi tỉnh và mọi giờ trong một lần.

```javascript
timeline: (id, { signal } = {}) => axiosClient.get(`${sessionPath(id)}/timeline`, { signal }).then(unwrap),

results: ({ id, time }, { signal } = {}) =>
  axiosClient.get(`${sessionPath(id)}/results`, { params: { time }, signal }).then(unwrap),

regionResults: ({ id, regionCode }, { signal } = {}) =>
  axiosClient.get(`${sessionPath(id)}/results/${enc(regionCode)}`, { signal }).then(unwrap),

evaluate: (id) => axiosClient.post(`${sessionPath(id)}/evaluation`).then(unwrap),

getEvaluation: (id, { signal } = {}) => axiosClient.get(`${sessionPath(id)}/evaluation`, { signal }).then(unwrap),
```

Bộ điều khiển `SessionController` khai báo hai điểm cuối đánh giá cùng đường dẫn nhưng khác phương thức, tương ứng với thao tác tính mới và thao tác đọc bản đã lưu.

```java
@PostMapping("/{id}/evaluation")
public ApiResponse<EvaluationResponse> evaluate(@AuthenticationPrincipal JwtUserPrincipal user,
                                                @PathVariable String id) {
    return ApiResponse.ok(evaluationService.evaluate(user, id));
}

@GetMapping("/{id}/evaluation")
public ApiResponse<EvaluationResponse> evaluation(@AuthenticationPrincipal JwtUserPrincipal user,
                                                  @PathVariable String id) {
    return ApiResponse.ok(evaluationService.get(user, id));
}
```

Lớp `EvaluationServiceImpl.evaluate` chỉ lấy các giờ đã xảy ra, tra quan trắc theo cặp mã vùng và giờ, bỏ qua cặp thiếu một trong hai phía và chỉ ghi những cặp có đủ dữ liệu.

```java
for (SimulationResult r : results) {
    if (r.getForecastHour() == null || r.getForecastHour().isAfter(now)) {
        continue;
    }
    MetricValues observed = actual.get(key(observedCode.get(r.getRegionCode()), r.getForecastHour()));
    MetricValues predicted = r.getPredictedMetrics();
    if (observed == null || predicted == null) {
        continue;
    }
    for (String metric : MetricKeys.ALL) {
        Double p = predicted.get(metric);
        Double a = observed.get(metric);
        if (p != null && a != null) {
            rows.add(SimulationEvaluation.builder()
                    .sessionId(session.getId())
                    .regionCode(r.getRegionCode())
                    .evalTime(r.getForecastHour())
                    .metricType(metric)
                    .predictedValue(p)
                    .actualValue(a)
                    .error(p - a)
                    .createdAt(now)
                    .build());
        }
    }
}
if (rows.isEmpty()) {
    throw AppException.conflict(MessageKeys.EVALUATION_NO_OBSERVATIONS);
}
```

Đoạn mã trên lưu sai số thay vì chỉ lưu hai giá trị, nhờ đó bước tổng hợp không phải tính lại hiệu số và có thể kiểm tra chéo khi cần.

Hàm `stats` tính ba độ đo cho từng chỉ số và bỏ qua chỉ số không có cặp giá trị nào, tránh việc trả về độ đo rỗng gây hiểu nhầm là sai số bằng không.

```java
private static List<EvaluationSummary.MetricStat> stats(List<SimulationEvaluation> rows) {
    List<EvaluationSummary.MetricStat> out = new ArrayList<>();
    for (String metric : MetricKeys.ALL) {
        Predicate<SimulationEvaluation> sameMetric = e -> metric.equals(e.getMetricType());
        List<Double> errors = rows.stream().filter(sameMetric).map(SimulationEvaluation::getError).toList();
        if (!errors.isEmpty()) {
            out.add(EvaluationSummary.MetricStat.builder()
                    .metricType(metric)
                    .mae(StatsUtils.mae(errors))
                    .rmse(StatsUtils.rmse(errors))
                    .bias(StatsUtils.bias(errors))
                    .n(errors.size())
                    .build());
        }
    }
    return out;
}
```

Phía giao diện, `RegionTable` tính chênh lệch ngay khi dựng dòng và gắn màu theo dấu, nhờ đó người dùng nhận ra ngay vùng nào bị điều chỉnh tăng và vùng nào bị giảm.

```javascript
const p = r.predicted?.[metric];
const b = r.baseline?.[metric];
const d = p != null && b != null ? p - b : null;
return {
  regionCode: r.regionCode,
  name: r.regionName || r.regionCode,
  baseline: formatMetric(meta, b, prefs),
  predicted: formatMetric(meta, p, prefs),
  delta: d == null ? null : formatMetricDelta(meta, d, prefs),
  tone: d > 0 ? 'tone-text-danger' : d < 0 ? 'tone-text-info' : 'faint',
};
```

#### 6. Kết quả và đánh giá

Chức năng xem kết quả và đánh giá đã chạy được với bản đồ so sánh, bảng theo tỉnh, biểu đồ chuỗi thời gian, ghi chú phiên và bộ ba độ đo sai số theo từng chỉ số và từng tỉnh. Các trường hợp đã kiểm thử gồm: phiên chưa hoàn tất, người dùng không phải chủ phiên, giờ không có trong danh sách, tỉnh thiếu đường nền, không có quan trắc nào, thiếu một phần giờ quan trắc và đọc lại đánh giá đã lưu. Hạn chế là đánh giá chỉ thực hiện được với các giờ đã qua nên một kịch bản dự báo cho tương lai chưa thể đánh giá ngay; ngoài ra độ đo được tính trên toàn bộ các giờ có dữ liệu mà chưa tách theo tầm dự báo, nên chưa cho biết sai số tăng bao nhiêu khi số giờ dự báo tăng.

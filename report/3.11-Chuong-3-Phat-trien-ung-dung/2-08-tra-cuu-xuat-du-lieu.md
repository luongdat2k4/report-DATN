### 3.9. Phát triển chức năng tra cứu và xuất dữ liệu khí tượng

#### 1. Mục đích

Chức năng này cho phép nhà nghiên cứu tra cứu lại dữ liệu đã thu thập và số liệu quan trắc theo tỉnh, theo khoảng thời gian và theo độ chi tiết, sau đó xuất dữ liệu ra tệp Excel để phân tích ngoài hệ thống. Chức năng phục vụ nhà nghiên cứu và quản trị viên, giúp kiểm tra chất lượng nguồn dữ liệu và chuẩn bị dữ liệu cho huấn luyện hoặc báo cáo.

#### 2. Công nghệ và kiến trúc áp dụng

Trang `DataPage` có năm thẻ: dữ liệu thu thập, tra cứu quan trắc, xuất dữ liệu, mô hình AI và nguồn dữ liệu. Phần tra cứu dùng `IngestionTab`, `IngestionSummary`, `ObservationsTab`, `ObservationChart`; phần xuất dùng `ExportForm`, `ExportJobs`, `ExportsTab`. Dữ liệu lấy qua `dataApi` với các điểm cuối `/api/v1/data/ingestions`, `/api/v1/data/ingestions/summary`, `/api/v1/data/observations` và `/api/v1/data/exports`. Phía máy chủ, `IngestionController`, `ObservationController`, `ExportController` tiếp nhận yêu cầu; `ExportGenerationServiceImpl` sinh tệp trong tiến trình nền; `XlsxExportWriter` ghi tệp theo chế độ dòng bằng thư viện Apache POI. Tệp được lưu trong thư mục cấu hình và tự hết hiệu lực sau bảy ngày.

#### 3. Quy trình hoạt động

Giao diện gọi `GET /api/v1/data/ingestions` kèm bộ lọc nguồn, trạng thái và khoảng thời gian, đồng thời gọi `GET /ingestions/summary` để lấy thống kê tổng hợp. Khi tra cứu quan trắc, giao diện gửi `GET /api/v1/data/observations` với mã tỉnh, khoảng thời gian, độ chi tiết và tham số phân trang; dịch vụ kiểm tra độ dài khoảng thời gian theo giới hạn ba mươi mốt ngày, truy vấn bộ sưu tập `observed_weather_history` và trả về bảng có tổng số dòng. Khi xuất dữ liệu, giao diện gửi `POST /api/v1/data/exports` với loại dữ liệu và bộ lọc; dịch vụ tạo yêu cầu ở trạng thái chờ, trả về mã `202`, đưa mã yêu cầu vào hàng đợi và tiến trình nền sinh tệp. Giao diện hỏi lại `GET /api/v1/data/exports/{id}` theo chu kỳ; khi trạng thái là hoàn tất, người dùng bấm tải và giao diện gọi `GET /api/v1/data/exports/{id}/download` để nhận tệp.

#### 4. Giao diện

![Giao diện tra cứu số liệu quan trắc](hinh-anh/hinh-30-tra-cuu-quan-trac.png)

**Hình 48: Giao diện tra cứu số liệu quan trắc**

![Giao diện tạo yêu cầu xuất dữ liệu Excel](hinh-anh/hinh-31-xuat-du-lieu-excel.png)

**Hình 49: Giao diện tạo yêu cầu xuất dữ liệu Excel**

Thẻ tra cứu quan trắc có thanh lọc gồm ô chọn tỉnh, khoảng ngày và lựa chọn độ chi tiết theo giờ hoặc theo ngày. Bên dưới là biểu đồ chuỗi thời gian của một chỉ số và bảng số liệu có phân trang, mỗi dòng tương ứng một mốc thời gian với các cột nhiệt độ, độ ẩm, mưa, gió, khí áp và mây. Thẻ xuất dữ liệu chia đôi: bên trái là biểu mẫu chọn loại dữ liệu, tỉnh, khoảng ngày và chỉ số; bên phải là danh sách yêu cầu đã tạo kèm trạng thái, số dòng và nút tải xuống. Khi tạo yêu cầu, biểu mẫu chuyển nút gửi sang trạng thái đang xử lý và tự chuyển sang danh sách để người dùng theo dõi. Yêu cầu đã hết hạn lưu trữ hiển thị trạng thái hết hiệu lực và nút tải bị vô hiệu hóa.

#### 5. Mã nguồn chính

Lớp `dataApi` cho thấy việc tải toàn bộ chuỗi quan trắc được thực hiện bằng cách gọi lần lượt các trang cho tới khi đủ tổng số dòng, vì một số tỉnh có thể có hàng nghìn bản ghi trong khoảng thời gian dài.

```javascript
observations: (params, { signal } = {}) => axiosClient.get(`${DATA}/observations`, { params, signal }).then(unwrap),

observationSeries: async (params, { signal, maxPoints } = {}) => {
  const items = [];
  let total = 0;
  for (let page = 0; ; page += 1) {
    const res = await dataApi.observations({ ...params, page, size: DATA_PAGE.MAX }, { signal });
    const batch = res?.items ?? [];
    items.push(...batch);
    total = res?.total ?? items.length;
    if (!batch.length || items.length >= total || (maxPoints && items.length >= maxPoints)) break;
  }
  const limit = maxPoints ?? items.length;
  return { items: items.slice(0, limit), total, truncated: total > limit };
},
```

Hàm trên dừng khi gặp trang rỗng, khi đã đủ tổng số dòng hoặc khi chạm giới hạn điểm của biểu đồ; cờ `truncated` cho biết dữ liệu đã bị cắt để giao diện ghi chú.

Biểu mẫu xuất trong `ExportForm` chỉ gửi các trường có giá trị, nhờ đó bộ lọc bỏ trống được hiểu là "tất cả" thay vì chuỗi rỗng.

```javascript
const job = await dataApi.createExport({
  dataset: form.dataset,
  regionCodes: form.regionCodes.length ? form.regionCodes : undefined,
  ...dateRangeParams(form.range),
  metrics: withMetrics && form.metrics.length ? form.metrics : undefined,
});
toast.success(t('exports.created'));
onCreated?.(job);
```

Bộ điều khiển `ExportController` trả về mã `202` khi tạo yêu cầu và trả về tệp kèm tiêu đề `Content-Disposition` khi tải, nhờ đó trình duyệt nhận đúng tên tệp có dấu tiếng Việt.

```java
@PostMapping
@ResponseStatus(HttpStatus.ACCEPTED)
public ApiResponse<ExportJobResponse> create(@AuthenticationPrincipal JwtUserPrincipal user,
                                             @Valid @RequestBody ExportRequest request, Locale locale) {
    return ApiResponse.ok(exportService.create(user, request, locale));
}

@GetMapping("/{id}/download")
public ResponseEntity<Resource> download(@AuthenticationPrincipal JwtUserPrincipal user, @PathVariable String id) {
    ExportService.ExportFile file = exportService.download(user, id);
    ContentDisposition disposition = ContentDisposition.attachment()
            .filename(file.fileName())
            .build();
    return ResponseEntity.ok()
            .contentType(MediaType.parseMediaType(DataConstants.XLSX_CONTENT_TYPE))
            .contentLength(file.size())
            .header(HttpHeaders.CONTENT_DISPOSITION, disposition.toString())
            .body(new FileSystemResource(file.path()));
}
```

Tiến trình nền `ExportGenerationServiceImpl.generate` chọn hàm ghi theo loại dữ liệu, cập nhật trạng thái sau khi ghi xong và xóa tệp nếu bản ghi yêu cầu đã bị xóa trong lúc sinh.

```java
Path file = Paths.get(cfg.getDir()).toAbsolutePath().resolve(jobId + DataConstants.EXPORT_FILE_EXTENSION);
ZoneId zone = ZoneId.of(cfg.getTimezone());
Ctx ctx = new Ctx(Locale.forLanguageTag(job.getLocale() == null ? DEFAULT_LOCALE : job.getLocale()), zone,
        cfg.getMaxRows(), cfg.getRowWindowSize(), regionNames());
try {
    XlsxExportWriter.Result result = switch (job.getDataset()) {
        case DataConstants.DATASET_OBSERVATIONS -> writeObservations(job, file, ctx);
        case DataConstants.DATASET_INGESTIONS -> writeIngestions(job, file, ctx);
        case DataConstants.DATASET_SIMULATION_RESULTS -> writeResults(job, file, ctx);
        default -> throw new IllegalArgumentException("Dataset không hỗ trợ: " + job.getDataset());
    };
    Instant done = Instant.now();
    boolean saved = jobRepository.markCompleted(jobId, file.toString(), fileName(job, zone), Files.size(file),
            result.rows(), result.truncated(), done, done.plus(cfg.getRetention()));
    if (!saved) {
        Files.deleteIfExists(file);
    }
}
```

Lớp `XlsxExportWriter` dùng `SXSSFWorkbook` để chỉ giữ một cửa sổ dòng trong bộ nhớ, cố định dòng tiêu đề và bật bộ lọc tự động; giới hạn số dòng được kiểm tra ngay trong vòng lặp ghi.

```java
SXSSFWorkbook wb = new SXSSFWorkbook(Math.max(10, windowSize));
try {
    wb.setCompressTempFiles(true);
    SXSSFSheet sheet = wb.createSheet(WorkbookUtil.createSafeSheetName(sheetName));
    CellStyle headerStyle = headerStyle(wb);
    CellStyle dateStyle = wb.createCellStyle();
    dateStyle.setDataFormat(wb.getCreationHelper().createDataFormat().getFormat(DataConstants.EXCEL_DATE_FORMAT));

    Row header = sheet.createRow(0);
    for (int c = 0; c < headers.size(); c++) {
        Cell cell = header.createCell(c);
        cell.setCellValue(headers.get(c));
        cell.setCellStyle(headerStyle);
        sheet.setColumnWidth(c, DataConstants.EXCEL_COLUMN_WIDTH);
    }
    sheet.createFreezePane(0, 1);

    long written = 0;
    boolean truncated = false;
    while (rows.hasNext()) {
        Object[] values = rows.next();
        if (written >= maxRows) {
            truncated = true;
            break;
        }
        Row row = sheet.createRow((int) written + 1);
        for (int c = 0; c < headers.size() && c < values.length; c++) {
            setCell(row, c, values[c], zone, dateStyle);
        }
        written++;
    }
    sheet.setAutoFilter(new CellRangeAddress(0, (int) Math.max(written, 1), 0, Math.max(0, headers.size() - 1)));
```

Cách ghi theo dòng cho phép xuất tới hai trăm nghìn dòng theo cấu hình mà không làm tràn bộ nhớ, trong khi vẫn giữ được định dạng ngày và bộ lọc tự động cho người đọc.

#### 6. Kết quả và đánh giá

Chức năng tra cứu và xuất dữ liệu đã chạy được với ba loại dữ liệu, bộ lọc theo tỉnh, khoảng ngày và chỉ số, tệp Excel có tiêu đề theo ngôn ngữ, dòng tiêu đề cố định và bộ lọc tự động. Các trường hợp đã kiểm thử gồm: khoảng thời gian vượt giới hạn, không có bản ghi nào, tải tệp khi chưa sinh xong, tệp hết hạn, số dòng vượt ngưỡng và yêu cầu xuất của người dùng không phải chủ sở hữu. Hạn chế là tệp được lưu trên máy chủ và chỉ tồn tại bảy ngày, nên người dùng phải tải lại nếu cần dùng lâu dài; ngoài ra hàng đợi xuất chỉ có tối đa hai luồng nên khi nhiều người cùng yêu cầu một lượng lớn dữ liệu thì các yêu cầu phải chờ nhau.

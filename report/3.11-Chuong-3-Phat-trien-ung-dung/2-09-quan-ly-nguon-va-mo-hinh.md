### 3.10. Phát triển chức năng quản lý nguồn dữ liệu và phiên bản mô hình AI

#### 1. Mục đích

Chức năng này cho phép quản trị viên quản lý danh mục nguồn dữ liệu khí tượng và vòng đời các phiên bản mô hình học sâu. Quản trị viên có thể thêm, sửa, tạm ngừng, kích hoạt lại hoặc yêu cầu đồng bộ ngay một nguồn; đồng thời đăng ký phiên bản mô hình mới, chuyển trạng thái và triển khai phiên bản đó cho máy chủ suy luận.

#### 2. Công nghệ và kiến trúc áp dụng

Phía giao diện, hai thẻ `SourcesTab` và `ModelsTab` nằm trong trang dữ liệu, dùng chung `SourceFormDialog`, `ModelFormDialog`, `ModelDetailDialog`, `EngineStatusCard` và `StatusPill`. Nhà nghiên cứu chỉ xem; các nút thêm, sửa, đổi trạng thái và đồng bộ chỉ hiện với quản trị viên. Phía máy chủ, `DataSourceController` và `ModelVersionController` tiếp nhận yêu cầu; `DataSourceServiceImpl` cập nhật bộ sưu tập `weather_data_sources` và chuyển yêu cầu đồng bộ tới dịch vụ sở hữu tác vụ qua `JobTriggerClient`; `ModelVersionServiceImpl` cập nhật `ai_model_versions`, ngừng phiên bản cũ cùng mục đích và gọi `AiEngineClient` yêu cầu nạp lại mô hình.

#### 3. Quy trình hoạt động

Với nguồn dữ liệu, giao diện gọi `GET /api/v1/data/sources`, sau đó `POST /api/v1/data/sources` khi thêm, `PUT /api/v1/data/sources/{code}` khi sửa, `PUT /sources/{code}/status` khi đổi trạng thái và `POST /sources/{code}/sync` khi yêu cầu đồng bộ ngay. Dịch vụ kiểm tra mã nguồn theo mẫu chữ in hoa và chữ số, kiểm tra trùng mã, cập nhật thông tin hoặc trạng thái; với yêu cầu đồng bộ, dịch vụ xác định dịch vụ đang sở hữu tác vụ của nguồn đó và chuyển tiếp yêu cầu kèm mã thông báo của quản trị viên, nhờ đó quyền được kiểm tra lại ở nơi thực thi. Với phiên bản mô hình, giao diện gọi `GET /api/v1/data/models`, `POST /models`, `PUT /models/{id}` và `PUT /models/{id}/status`; khi trạng thái đích là triển khai, dịch vụ yêu cầu có đường dẫn gói mô hình, ghi thời điểm triển khai, chuyển phiên bản đang triển khai trước đó cùng mục đích sang trạng thái ngừng sử dụng, rồi yêu cầu máy chủ suy luận nạp lại. Giao diện gọi thêm `GET /api/v1/data/models/engine` để đối chiếu danh sách mô hình đã nạp thực tế.

#### 4. Giao diện

![Giao diện quản lý nguồn dữ liệu](hinh-anh/hinh-32-quan-ly-nguon-du-lieu.png)

**Hình 50: Giao diện quản lý nguồn dữ liệu**

![Giao diện quản lý phiên bản mô hình AI](hinh-anh/hinh-33-quan-ly-mo-hinh-ai.png)

**Hình 51: Giao diện quản lý phiên bản mô hình AI**

Thẻ nguồn dữ liệu hiển thị bảng gồm mã, tên, loại dữ liệu, phương thức kết nối, phạm vi phủ, trạng thái, thời điểm đồng bộ gần nhất và số lượt thu thập. Mỗi dòng có công tắc bật hoặc tạm dừng và menu thao tác gồm sửa, đồng bộ ngay và xóa; nút đồng bộ chỉ hiện với nguồn có tác vụ, nút xóa chỉ hiện với nguồn chưa dùng. Hộp thoại thêm và sửa nguồn chia các trường thành hai nhóm thông tin chung và cấu hình kết nối, có ô nhập khóa cấu hình dạng bảng. Thẻ mô hình hiển thị bảng gồm tên, số phiên bản, mục đích, khung tính toán, trạng thái, thời điểm triển khai và cột cho biết mô hình đã nạp trên máy chủ suy luận hay chưa. Phía trên bảng là thẻ trạng thái máy chủ suy luận, hiển thị phiên bản, thời điểm kiểm tra và danh sách mô hình đã nạp; khi máy chủ không phản hồi, thẻ chuyển sang màu cảnh báo và bảng vẫn hiển thị dữ liệu trong cơ sở dữ liệu.

#### 5. Mã nguồn chính

Lớp `dataApi` tách các thao tác quản trị khỏi các thao tác đọc, trong đó yêu cầu đồng bộ không trả về kết quả thu thập mà chỉ trả về việc tác vụ đã được kích hoạt hay chưa.

```javascript
sources: (_params, { signal } = {}) => axiosClient.get(`${DATA}/sources`, { signal }).then(unwrap),

createSource: (payload) => axiosClient.post(`${DATA}/sources`, payload).then(unwrap),

updateSourceStatus: (code, status) => axiosClient.put(`${sourcePath(code)}/status`, { status }).then(unwrap),

syncSource: (code) => axiosClient.post(`${sourcePath(code)}/sync`).then(unwrap),

deleteSource: (code) => axiosClient.delete(sourcePath(code)).then(unwrap),

updateModelStatus: (id, status) => axiosClient.put(`${modelPath(id)}/status`, { status }).then(unwrap),

engine: (_params, { signal } = {}) => axiosClient.get(`${DATA}/models/engine`, { signal }).then(unwrap),
```

Lớp `DataSourceServiceImpl` xác định dịch vụ sở hữu tác vụ của nguồn trước khi chuyển tiếp yêu cầu; nếu nguồn không có tác vụ thì trả về lỗi nghiệp vụ thay vì gọi sang dịch vụ khác.

```java
@Override
public SourceSyncResponse sync(String code, String authorization) {
    load(code);
    String service = owner(code).orElseThrow(() -> AppException.conflict(MessageKeys.SOURCE_SYNC_UNSUPPORTED));
    try {
        JobRunResult result = jobTriggerClient.run(service, code, authorization);
        return new SourceSyncResponse(result.sourceCode(), result.started(), service);
    } catch (JobTriggerException e) {
        log.warn("Đồng bộ {} qua {} lỗi: {}", code, service, e.getMessage());
        throw switch (e.getKind()) {
            case UNSUPPORTED -> AppException.conflict(MessageKeys.SOURCE_SYNC_UNSUPPORTED);
            case FORBIDDEN -> AppException.unauthorized(MessageKeys.FORBIDDEN);
            case FAILED -> AppException.serviceUnavailable(MessageKeys.SOURCE_SYNC_FAILED);
        };
    }
}
```

Quy tắc xóa cũng được kiểm tra ở dịch vụ chứ không chỉ ở giao diện: nguồn đã có tác vụ hoặc đã phát sinh lượt thu thập thì không được xóa, nhờ đó không làm mất dấu vết của dữ liệu đã dùng.

```java
@Override
public void delete(String code) {
    load(code);
    if (owner(code).isPresent() || ingestionRepository.existsBySourceCode(code)) {
        throw AppException.conflict(MessageKeys.SOURCE_IN_USE);
    }
    sourceRepository.deleteById(code);
}
```

Với phiên bản mô hình, `updateStatus` là hàm tập trung mọi quy tắc của vòng đời: bắt buộc có đường dẫn gói khi triển khai, ghi thời điểm triển khai, ngừng phiên bản cũ cùng mục đích và yêu cầu máy chủ suy luận nạp lại.

```java
public ModelVersionResponse updateStatus(String id, String status) {
    AiModelVersion model = load(id);
    Instant now = Instant.now();
    if (DataConstants.MODEL_DEPLOYED.equals(status)) {
        if (model.getArtifactPath() == null || model.getArtifactPath().isBlank()) {
            throw AppException.badRequest(MessageKeys.MODEL_ARTIFACT_REQUIRED);
        }
        model.setDeployedAt(now);
    }
    model.setStatus(status);
    model.setUpdatedAt(now);
    modelRepository.save(model);
    if (DataConstants.MODEL_DEPLOYED.equals(status)) {
        long retired = modelRepository.retireDeployed(model.getPurpose(), model.getId(), now);
        if (retired > 0) {
            log.info("Triển khai model {} ({}): {} bản DEPLOYED trước chuyển RETIRED", model.getId(), model.getPurpose(),
                    retired);
        }
    }
    reloadEngine();
    return toResponse(load(id));
}
```

Lớp `ModelVersionServiceImpl.list` ghép trạng thái trong cơ sở dữ liệu với trạng thái nạp thực tế của máy chủ suy luận, nhờ đó giao diện phân biệt được "đã đánh dấu triển khai" với "đã nạp thành công".

```java
@Override
public List<ModelVersionResponse> list(String purpose, String status) {
    EngineHealth health = engineStatus.current();
    return modelRepository.search(upper(purpose), upper(status)).stream()
            .map(m -> mapper.toResponse(m, health.isLoaded(m.getId())))
            .toList();
}
```

#### 6. Kết quả và đánh giá

Chức năng quản lý nguồn dữ liệu và mô hình đã chạy được với đầy đủ thao tác thêm, sửa, đổi trạng thái, đồng bộ và xóa có kiểm tra, cùng bốn trạng thái của phiên bản mô hình và cột trạng thái nạp thực tế. Các trường hợp đã kiểm thử gồm: mã nguồn trùng, mã sai định dạng, đồng bộ nguồn không hỗ trợ, dịch vụ sở hữu không phản hồi, xóa nguồn đang dùng, triển khai mô hình thiếu gói, trùng tên và số phiên bản, xóa mô hình đang được phiên mô phỏng dùng và máy chủ suy luận nạp thất bại. Hạn chế là việc nạp lại mô hình không bắt buộc thành công ngay, nên trạng thái trong cơ sở dữ liệu có thể đi trước trạng thái vận hành của máy chủ suy luận; ngoài ra việc đồng bộ nguồn phụ thuộc dịch vụ sở hữu tác vụ nên không thể kích hoạt từ một dịch vụ duy nhất khi hệ thống tách thành nhiều máy.

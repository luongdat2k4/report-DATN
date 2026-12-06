### 4.8. Module tra cứu và xuất dữ liệu khí tượng

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.8 và biểu đồ hoạt động tại mục 3.8.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.8.

**Phạm vi biểu đồ:** Người dùng tra cứu dữ liệu quan trắc, yêu cầu xuất Excel và tải tệp sau khi công việc hoàn tất.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện web | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `ObservationController` | **Control** | API backend — simulation-service | Đối tượng ObservationController; tiếp nhận `list(...)`. |
| `ObservationService` | **Control** | Xử lý backend — simulation-service | Đối tượng ObservationService; tiếp nhận `list(...)`. |
| `ObservedWeatherHistoryRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng ObservedWeatherHistoryRepository; tiếp nhận `count(...)`, `findPage(...)`, `stream(...)`. |
| `ExportController` | **Control** | API backend — simulation-service | Đối tượng ExportController; tiếp nhận `create(user, request, locale)`, `get(user, id)`, `download(user, id)`. |
| `ExportService` | **Control** | Xử lý backend — simulation-service | Đối tượng ExportService; tiếp nhận `create(user, request, locale)`, `get(user, id)`, `download(user, id)`. |
| `ExportJobRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng ExportJobRepository; tiếp nhận `insert(job)`, `findById(jobId)`, `markRunning(...)`, `markCompleted(...)`, `findById(id)`. |
| `ExportGenerationService` | **Control** | Xử lý backend — simulation-service | Đối tượng ExportGenerationService; tiếp nhận `generate(jobId)`. |
| `XlsxExportWriter` | **Lifeline «component»** | Sinh tệp Excel | Đối tượng XlsxExportWriter; tiếp nhận `write(file, sheetName, headers, rows, ...)`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho người dùng, Boundary cho giao diện và Control cho controller/service điều phối. Mỗi repository, client và lớp truy cập cache có đường sống riêng như bảng đối tượng. Tên phương thức trên mũi tên thuộc đối tượng nhận; mũi tên tự gọi chỉ dùng cho phương thức của chính đối tượng. MongoDB và chi tiết thư viện được lược bỏ khi không cần thiết cho kịch bản.

**Mục tiêu và điều kiện:** Người dùng tra cứu dữ liệu quan trắc, yêu cầu xuất Excel và tải tệp sau khi công việc hoàn tất. Người dùng có quyền RESEARCHER hoặc ADMIN; bộ lọc hợp lệ và có dữ liệu quan trắc, hàng đợi tiếp nhận công việc, tệp được sinh thành công và còn tồn tại khi tải.

**Kịch bản trên web:**

1. Người dùng thao tác trên Giao diện tra cứu và xuất dữ liệu trên web: Đặt bộ lọc và tra cứu quan trắc.
2. Giao diện tra cứu và xuất dữ liệu trên web gọi phương thức `list(...)` của ObservationController.
3. ObservationController gọi phương thức `list(...)` của ObservationService.
4. ObservationService gọi phương thức `count(...)` của ObservedWeatherHistoryRepository.
5. ObservedWeatherHistoryRepository trả về cho ObservationService: Tổng số bản ghi.
6. ObservationService gọi phương thức `findPage(...)` của ObservedWeatherHistoryRepository.
7. ObservedWeatherHistoryRepository trả về cho ObservationService: Các bản ghi của trang.
8. ObservationService trả về cho ObservationController: Trang dữ liệu quan trắc.
9. ObservationController trả về cho Giao diện tra cứu và xuất dữ liệu trên web: Trang dữ liệu quan trắc.
10. Giao diện tra cứu và xuất dữ liệu trên web hiển thị cho người dùng: Dữ liệu quan trắc.
11. Người dùng thao tác trên Giao diện tra cứu và xuất dữ liệu trên web: Chọn Xuất Excel.
12. Giao diện tra cứu và xuất dữ liệu trên web gọi phương thức `create(user, request, locale)` của ExportController.
13. ExportController gọi phương thức `create(user, request, locale)` của ExportService.
14. ExportService gọi phương thức `insert(job)` của ExportJobRepository.
15. ExportJobRepository trả về cho ExportService: Công việc xuất mới.
16. ExportService giao tác vụ bất đồng bộ bằng phương thức `generate(jobId)` của ExportGenerationService.
17. ExportService trả về cho ExportController: Mã công việc và trạng thái QUEUED.
18. ExportController trả về cho Giao diện tra cứu và xuất dữ liệu trên web: Mã công việc và trạng thái QUEUED.
19. ExportGenerationService gọi phương thức `findById(jobId)` của ExportJobRepository.
20. ExportJobRepository trả về cho ExportGenerationService: Thông tin yêu cầu xuất.
21. ExportGenerationService gọi phương thức `markRunning(...)` của ExportJobRepository.
22. ExportJobRepository trả về cho ExportGenerationService: Đã chuyển sang RUNNING.
23. ExportGenerationService gọi phương thức `stream(...)` của ObservedWeatherHistoryRepository.
24. ObservedWeatherHistoryRepository trả về cho ExportGenerationService: Luồng dữ liệu quan trắc.
25. ExportGenerationService gọi phương thức `write(file, sheetName, headers, rows, ...)` của XlsxExportWriter.
26. XlsxExportWriter trả về cho ExportGenerationService: Số dòng và thông tin tệp.
27. ExportGenerationService gọi phương thức `markCompleted(...)` của ExportJobRepository.
28. ExportJobRepository trả về cho ExportGenerationService: Đã lưu đường dẫn và trạng thái COMPLETED.
29. Giao diện tra cứu và xuất dữ liệu trên web gọi phương thức `get(user, id)` của ExportController.
30. ExportController gọi phương thức `get(user, id)` của ExportService.
31. ExportService gọi phương thức `findById(id)` của ExportJobRepository.
32. ExportJobRepository trả về cho ExportService: Công việc đã hoàn tất.
33. ExportService trả về cho ExportController: Công việc COMPLETED và thông tin tệp.
34. ExportController trả về cho Giao diện tra cứu và xuất dữ liệu trên web: Công việc COMPLETED và thông tin tệp.
35. Người dùng thao tác trên Giao diện tra cứu và xuất dữ liệu trên web: Chọn tải tệp Excel.
36. Giao diện tra cứu và xuất dữ liệu trên web gọi phương thức `download(user, id)` của ExportController.
37. ExportController gọi phương thức `download(user, id)` của ExportService.
38. ExportService gọi phương thức `findById(id)` của ExportJobRepository.
39. ExportJobRepository trả về cho ExportService: Công việc xuất thuộc người dùng.
40. ExportService trả về cho ExportController: Nội dung tệp Excel.
41. ExportController trả về cho Giao diện tra cứu và xuất dữ liệu trên web: Nội dung tệp Excel.
42. Giao diện tra cứu và xuất dữ liệu trên web hiển thị cho người dùng: Nhận tệp Excel tải xuống.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện tra cứu và xuất dữ liệu trên web
    participant ObservationController as «control» ObservationController
    participant ObservationService as «control» ObservationService
    participant ObservedWeatherHistoryRepository as «repository» ObservedWeatherHistoryRepository
    participant ExportController as «control» ExportController
    participant ExportService as «control» ExportService
    participant ExportJobRepository as «repository» ExportJobRepository
    participant ExportGenerationService as «control» ExportGenerationService
    participant XlsxExportWriter as «component» XlsxExportWriter
    U->>UI: Đặt bộ lọc và tra cứu quan trắc
    UI->>ObservationController: list(...)
    ObservationController->>ObservationService: list(...)
    ObservationService->>ObservedWeatherHistoryRepository: count(...)
    ObservedWeatherHistoryRepository-->>ObservationService: Tổng số bản ghi
    ObservationService->>ObservedWeatherHistoryRepository: findPage(...)
    ObservedWeatherHistoryRepository-->>ObservationService: Các bản ghi của trang
    ObservationService-->>ObservationController: Trang dữ liệu quan trắc
    ObservationController-->>UI: Trang dữ liệu quan trắc
    UI-->>U: Dữ liệu quan trắc
    U->>UI: Chọn Xuất Excel
    UI->>ExportController: create(user, request, locale)
    ExportController->>ExportService: create(user, request, locale)
    ExportService->>ExportJobRepository: insert(job)
    ExportJobRepository-->>ExportService: Công việc xuất mới
    ExportService-)ExportGenerationService: generate(jobId)
    ExportService-->>ExportController: Mã công việc và trạng thái QUEUED
    ExportController-->>UI: Mã công việc và trạng thái QUEUED
    ExportGenerationService->>ExportJobRepository: findById(jobId)
    ExportJobRepository-->>ExportGenerationService: Thông tin yêu cầu xuất
    ExportGenerationService->>ExportJobRepository: markRunning(...)
    ExportJobRepository-->>ExportGenerationService: Đã chuyển sang RUNNING
    ExportGenerationService->>ObservedWeatherHistoryRepository: stream(...)
    ObservedWeatherHistoryRepository-->>ExportGenerationService: Luồng dữ liệu quan trắc
    ExportGenerationService->>XlsxExportWriter: write(file, sheetName, headers, rows, ...)
    XlsxExportWriter-->>ExportGenerationService: Số dòng và thông tin tệp
    ExportGenerationService->>ExportJobRepository: markCompleted(...)
    ExportJobRepository-->>ExportGenerationService: Đã lưu đường dẫn và trạng thái COMPLETED
    UI->>ExportController: get(user, id)
    ExportController->>ExportService: get(user, id)
    ExportService->>ExportJobRepository: findById(id)
    ExportJobRepository-->>ExportService: Công việc đã hoàn tất
    ExportService-->>ExportController: Công việc COMPLETED và thông tin tệp
    ExportController-->>UI: Công việc COMPLETED và thông tin tệp
    Note over UI,ExportGenerationService: Tệp được sinh trong nền, minh họa lượt theo dõi nhận công việc đã COMPLETED.
    U->>UI: Chọn tải tệp Excel
    UI->>ExportController: download(user, id)
    ExportController->>ExportService: download(user, id)
    ExportService->>ExportJobRepository: findById(id)
    ExportJobRepository-->>ExportService: Công việc xuất thuộc người dùng
    Note over ExportService: Kiểm tra quyền, trạng thái, hạn lưu và sự tồn tại của tệp trước khi trả tài nguyên tải xuống.
    ExportService-->>ExportController: Nội dung tệp Excel
    ExportController-->>UI: Nội dung tệp Excel
    UI-->>U: Nhận tệp Excel tải xuống
```

**Hình 27a: Biểu đồ tuần tự tra cứu quan trắc và xuất Excel trên web**

**Mã PlantUML tương ứng:**

```plantuml
@startuml
skinparam dpi 100
skinparam backgroundColor White
skinparam shadowing false
skinparam defaultFontName Arial
skinparam defaultFontSize 14
skinparam BoxPadding 5
skinparam MaxMessageSize 150
skinparam RoundCorner 12
skinparam responseMessageBelowArrow true

skinparam sequence {
    ArrowColor Black
    ArrowThickness 1
    ArrowFontSize 13
    ArrowFontColor Black
    ActorBackgroundColor #87CEEB
    ActorBorderColor #407B91
    ActorFontSize 14
    ParticipantBackgroundColor #87CEEB
    ParticipantBorderColor #407B91
    ParticipantFontColor Black
    ParticipantFontSize 14
    ParticipantBorderThickness 1
    LifeLineBorderColor Black
    LifeLineBackgroundColor #E8F5FC
    LifeLineBorderThickness 1
    GroupBackgroundColor White
    GroupBorderColor Black
    GroupBorderThickness 1
    GroupHeaderFontSize 13
    GroupFontSize 13
    GroupFontColor Black
    GroupHeaderFontColor Black
    DividerBackgroundColor White
    DividerBorderColor Black
    MessageAlign center
}
hide footbox
autonumber
actor "Người dùng" as U
participant "«boundary»\nGiao diện tra cứu và xuất dữ liệu trên web" as UI
participant "«control»\nObservationController" as ObservationController
participant "«control»\nObservationService" as ObservationService
participant "«repository»\nObservedWeatherHistoryRepository" as ObservedWeatherHistoryRepository
participant "«control»\nExportController" as ExportController
participant "«control»\nExportService" as ExportService
participant "«repository»\nExportJobRepository" as ExportJobRepository
participant "«control»\nExportGenerationService" as ExportGenerationService
participant "«component»\nXlsxExportWriter" as XlsxExportWriter
U -> UI : Đặt bộ lọc và tra cứu quan trắc
UI -> ObservationController : list(...)
ObservationController -> ObservationService : list(...)
ObservationService -> ObservedWeatherHistoryRepository : count(...)
ObservedWeatherHistoryRepository --> ObservationService : Tổng số bản ghi
ObservationService -> ObservedWeatherHistoryRepository : findPage(...)
ObservedWeatherHistoryRepository --> ObservationService : Các bản ghi của trang
ObservationService --> ObservationController : Trang dữ liệu quan trắc
ObservationController --> UI : Trang dữ liệu quan trắc
UI --> U : Dữ liệu quan trắc
U -> UI : Chọn Xuất Excel
UI -> ExportController : create(user, request, locale)
ExportController -> ExportService : create(user, request, locale)
ExportService -> ExportJobRepository : insert(job)
ExportJobRepository --> ExportService : Công việc xuất mới
ExportService ->> ExportGenerationService : generate(jobId)
ExportService --> ExportController : Mã công việc và trạng thái QUEUED
ExportController --> UI : Mã công việc và trạng thái QUEUED
ExportGenerationService -> ExportJobRepository : findById(jobId)
ExportJobRepository --> ExportGenerationService : Thông tin yêu cầu xuất
ExportGenerationService -> ExportJobRepository : markRunning(...)
ExportJobRepository --> ExportGenerationService : Đã chuyển sang RUNNING
ExportGenerationService -> ObservedWeatherHistoryRepository : stream(...)
ObservedWeatherHistoryRepository --> ExportGenerationService : Luồng dữ liệu quan trắc
ExportGenerationService -> XlsxExportWriter : write(file, sheetName, headers, rows, ...)
XlsxExportWriter --> ExportGenerationService : Số dòng và thông tin tệp
ExportGenerationService -> ExportJobRepository : markCompleted(...)
ExportJobRepository --> ExportGenerationService : Đã lưu đường dẫn và trạng thái COMPLETED
UI -> ExportController : get(user, id)
ExportController -> ExportService : get(user, id)
ExportService -> ExportJobRepository : findById(id)
ExportJobRepository --> ExportService : Công việc đã hoàn tất
ExportService --> ExportController : Công việc COMPLETED và thông tin tệp
ExportController --> UI : Công việc COMPLETED và thông tin tệp
note over UI,ExportGenerationService : Tệp được sinh trong nền, minh họa lượt theo dõi nhận công việc đã COMPLETED.
U -> UI : Chọn tải tệp Excel
UI -> ExportController : download(user, id)
ExportController -> ExportService : download(user, id)
ExportService -> ExportJobRepository : findById(id)
ExportJobRepository --> ExportService : Công việc xuất thuộc người dùng
note over ExportService : Kiểm tra quyền, trạng thái, hạn lưu và sự tồn tại của tệp trước khi trả tài nguyên tải xuống.
ExportService --> ExportController : Nội dung tệp Excel
ExportController --> UI : Nội dung tệp Excel
UI --> U : Nhận tệp Excel tải xuống
@enduml
```

**Kết quả:** Công việc xuất chuyển từ PENDING qua RUNNING đến COMPLETED; người dùng tải được tệp Excel của dữ liệu đã tra cứu.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| `U` | **Actor** | Tác nhân bên ngoài | Khởi tạo thao tác của kịch bản. |
| `UI` | **Boundary** | Giao diện Flutter | Nhận thao tác, hiển thị trạng thái và kết quả. |
| `ObservationsState` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng _ObservationsTabState; tiếp nhận `_search()`, `_export()`. |
| `DataAiService` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng DataAiService; tiếp nhận `observations(query)`, `createExport(payload)`, `exports(query)`, `downloadExport(id)`. |
| `ExportsState` | **Control** | Xử lý phía ứng dụng Flutter | Đối tượng _ExportsTabState; tiếp nhận `_download(job)`. |
| `ObservationController` | **Control** | API backend — simulation-service | Đối tượng ObservationController; tiếp nhận `list(...)`. |
| `ObservationService` | **Control** | Xử lý backend — simulation-service | Đối tượng ObservationService; tiếp nhận `list(...)`. |
| `ObservedWeatherHistoryRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng ObservedWeatherHistoryRepository; tiếp nhận `count(...)`, `findPage(...)`, `stream(...)`. |
| `ExportController` | **Control** | API backend — simulation-service | Đối tượng ExportController; tiếp nhận `create(user, request, locale)`, `list(user, all, page, size)`, `download(user, id)`. |
| `ExportService` | **Control** | Xử lý backend — simulation-service | Đối tượng ExportService; tiếp nhận `create(user, request, locale)`, `list(user, all, page, size)`, `download(user, id)`. |
| `ExportJobRepository` | **Lifeline «repository»** | Truy cập dữ liệu backend — simulation-service | Đối tượng ExportJobRepository; tiếp nhận `insert(job)`, `findById(jobId)`, `markRunning(...)`, `markCompleted(...)`, `findByRequestedBy(userId, pageable)`, `findById(id)`. |
| `ExportGenerationService` | **Control** | Xử lý backend — simulation-service | Đối tượng ExportGenerationService; tiếp nhận `generate(jobId)`. |
| `XlsxExportWriter` | **Lifeline «component»** | Sinh tệp Excel | Đối tượng XlsxExportWriter; tiếp nhận `write(file, sheetName, headers, rows, ...)`. |
| `DownloadedFile` | **Lifeline** | Thiết bị / nền tảng | Đối tượng file:File; tiếp nhận `writeAsBytes(bytes)`. |
| `SharePlus` | **Lifeline** | Thiết bị / nền tảng | Đối tượng SharePlus; tiếp nhận `share(params)`. |

**Mục tiêu và điều kiện trên app:** Người dùng tra cứu quan trắc trên app, xuất Excel và mở bảng chia sẻ với tệp đã tải về thiết bị. Tài khoản có quyền dữ liệu; bộ lọc hợp lệ và có quan trắc, công việc xuất được tiếp nhận, sinh tệp thành công và tệp còn tồn tại khi tải.

**Kịch bản trên app:**

1. Người dùng thao tác trên Dữ liệu & AI / Xuất file: Đặt bộ lọc và tra cứu quan trắc.
2. Dữ liệu & AI / Xuất file gọi phương thức `_search()` của _ObservationsTabState.
3. _ObservationsTabState gọi phương thức `observations(query)` của DataAiService.
4. DataAiService gọi phương thức `list(...)` của ObservationController.
5. ObservationController gọi phương thức `list(...)` của ObservationService.
6. ObservationService gọi phương thức `count(...)` của ObservedWeatherHistoryRepository.
7. ObservedWeatherHistoryRepository trả về cho ObservationService: Tổng số bản ghi.
8. ObservationService gọi phương thức `findPage(...)` của ObservedWeatherHistoryRepository.
9. ObservedWeatherHistoryRepository trả về cho ObservationService: Các bản ghi của trang.
10. ObservationService trả về cho ObservationController: Trang dữ liệu quan trắc.
11. ObservationController trả về cho DataAiService: Trang dữ liệu quan trắc.
12. DataAiService trả về cho _ObservationsTabState: Trang dữ liệu quan trắc.
13. _ObservationsTabState trả về cho Dữ liệu & AI / Xuất file: Danh sách và biểu đồ quan trắc.
14. Dữ liệu & AI / Xuất file hiển thị cho người dùng: Dữ liệu quan trắc.
15. Người dùng thao tác trên Dữ liệu & AI / Xuất file: Chọn Xuất Excel.
16. Dữ liệu & AI / Xuất file gọi phương thức `_export()` của _ObservationsTabState.
17. _ObservationsTabState gọi phương thức `createExport(payload)` của DataAiService.
18. DataAiService gọi phương thức `create(user, request, locale)` của ExportController.
19. ExportController gọi phương thức `create(user, request, locale)` của ExportService.
20. ExportService gọi phương thức `insert(job)` của ExportJobRepository.
21. ExportJobRepository trả về cho ExportService: Công việc xuất mới.
22. ExportService giao tác vụ bất đồng bộ bằng phương thức `generate(jobId)` của ExportGenerationService.
23. ExportService trả về cho ExportController: Mã công việc và trạng thái QUEUED.
24. ExportController trả về cho DataAiService: Mã công việc và trạng thái QUEUED.
25. DataAiService trả về cho _ObservationsTabState: Mã công việc và trạng thái QUEUED.
26. _ObservationsTabState trả về cho Dữ liệu & AI / Xuất file: Chuyển sang thẻ Xuất file.
27. ExportGenerationService gọi phương thức `findById(jobId)` của ExportJobRepository.
28. ExportJobRepository trả về cho ExportGenerationService: Thông tin yêu cầu xuất.
29. ExportGenerationService gọi phương thức `markRunning(...)` của ExportJobRepository.
30. ExportJobRepository trả về cho ExportGenerationService: Đã chuyển sang RUNNING.
31. ExportGenerationService gọi phương thức `stream(...)` của ObservedWeatherHistoryRepository.
32. ObservedWeatherHistoryRepository trả về cho ExportGenerationService: Luồng dữ liệu quan trắc.
33. ExportGenerationService gọi phương thức `write(file, sheetName, headers, rows, ...)` của XlsxExportWriter.
34. XlsxExportWriter trả về cho ExportGenerationService: Số dòng và thông tin tệp.
35. ExportGenerationService gọi phương thức `markCompleted(...)` của ExportJobRepository.
36. ExportJobRepository trả về cho ExportGenerationService: Đã lưu đường dẫn và trạng thái COMPLETED.
37. _ExportsTabState gọi phương thức `exports(query)` của DataAiService.
38. DataAiService gọi phương thức `list(user, all, page, size)` của ExportController.
39. ExportController gọi phương thức `list(user, all, page, size)` của ExportService.
40. ExportService gọi phương thức `findByRequestedBy(userId, pageable)` của ExportJobRepository.
41. ExportJobRepository trả về cho ExportService: Công việc đã hoàn tất.
42. ExportService trả về cho ExportController: Công việc COMPLETED và thông tin tệp.
43. ExportController trả về cho DataAiService: Công việc COMPLETED và thông tin tệp.
44. DataAiService trả về cho _ExportsTabState: Công việc COMPLETED và thông tin tệp.
45. Người dùng thao tác trên Dữ liệu & AI / Xuất file: Chọn tải tệp Excel.
46. Dữ liệu & AI / Xuất file gọi phương thức `_download(job)` của _ExportsTabState.
47. _ExportsTabState gọi phương thức `downloadExport(id)` của DataAiService.
48. DataAiService gọi phương thức `download(user, id)` của ExportController.
49. ExportController gọi phương thức `download(user, id)` của ExportService.
50. ExportService gọi phương thức `findById(id)` của ExportJobRepository.
51. ExportJobRepository trả về cho ExportService: Công việc xuất thuộc người dùng.
52. ExportService trả về cho ExportController: Nội dung tệp Excel.
53. ExportController trả về cho DataAiService: Nội dung tệp Excel.
54. DataAiService gọi phương thức `writeAsBytes(bytes)` của file:File.
55. file:File trả về cho DataAiService: Tệp đã lưu trên thiết bị.
56. DataAiService trả về cho _ExportsTabState: Đối tượng File của tệp Excel trên thiết bị.
57. _ExportsTabState gọi phương thức `share(params)` của SharePlus.
58. SharePlus trả về cho _ExportsTabState: Bảng chia sẻ hệ điều hành.
59. _ExportsTabState trả về cho Dữ liệu & AI / Xuất file: Hoàn tất thao tác chia sẻ.
60. Dữ liệu & AI / Xuất file hiển thị cho người dùng: Bảng chia sẻ với tệp Excel vừa tải.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền dữ liệu trên app
    participant UI as «boundary» Dữ liệu & AI / Xuất file
    participant ObservationsState as «control» _ObservationsTabState
    participant DataAiService as «control» DataAiService
    participant ExportsState as «control» _ExportsTabState
    participant ObservationController as «control» ObservationController
    participant ObservationService as «control» ObservationService
    participant ObservedWeatherHistoryRepository as «repository» ObservedWeatherHistoryRepository
    participant ExportController as «control» ExportController
    participant ExportService as «control» ExportService
    participant ExportJobRepository as «repository» ExportJobRepository
    participant ExportGenerationService as «control» ExportGenerationService
    participant XlsxExportWriter as «component» XlsxExportWriter
    participant DownloadedFile as file:File
    participant SharePlus as SharePlus
    U->>UI: Đặt bộ lọc và tra cứu quan trắc
    UI->>ObservationsState: _search()
    ObservationsState->>DataAiService: observations(query)
    DataAiService->>ObservationController: list(...)
    ObservationController->>ObservationService: list(...)
    ObservationService->>ObservedWeatherHistoryRepository: count(...)
    ObservedWeatherHistoryRepository-->>ObservationService: Tổng số bản ghi
    ObservationService->>ObservedWeatherHistoryRepository: findPage(...)
    ObservedWeatherHistoryRepository-->>ObservationService: Các bản ghi của trang
    ObservationService-->>ObservationController: Trang dữ liệu quan trắc
    ObservationController-->>DataAiService: Trang dữ liệu quan trắc
    DataAiService-->>ObservationsState: Trang dữ liệu quan trắc
    ObservationsState-->>UI: Danh sách và biểu đồ quan trắc
    UI-->>U: Dữ liệu quan trắc
    U->>UI: Chọn Xuất Excel
    UI->>ObservationsState: _export()
    ObservationsState->>DataAiService: createExport(payload)
    DataAiService->>ExportController: create(user, request, locale)
    ExportController->>ExportService: create(user, request, locale)
    ExportService->>ExportJobRepository: insert(job)
    ExportJobRepository-->>ExportService: Công việc xuất mới
    ExportService-)ExportGenerationService: generate(jobId)
    ExportService-->>ExportController: Mã công việc và trạng thái QUEUED
    ExportController-->>DataAiService: Mã công việc và trạng thái QUEUED
    DataAiService-->>ObservationsState: Mã công việc và trạng thái QUEUED
    ObservationsState-->>UI: Chuyển sang thẻ Xuất file
    ExportGenerationService->>ExportJobRepository: findById(jobId)
    ExportJobRepository-->>ExportGenerationService: Thông tin yêu cầu xuất
    ExportGenerationService->>ExportJobRepository: markRunning(...)
    ExportJobRepository-->>ExportGenerationService: Đã chuyển sang RUNNING
    ExportGenerationService->>ObservedWeatherHistoryRepository: stream(...)
    ObservedWeatherHistoryRepository-->>ExportGenerationService: Luồng dữ liệu quan trắc
    ExportGenerationService->>XlsxExportWriter: write(file, sheetName, headers, rows, ...)
    XlsxExportWriter-->>ExportGenerationService: Số dòng và thông tin tệp
    ExportGenerationService->>ExportJobRepository: markCompleted(...)
    ExportJobRepository-->>ExportGenerationService: Đã lưu đường dẫn và trạng thái COMPLETED
    ExportsState->>DataAiService: exports(query)
    DataAiService->>ExportController: list(user, all, page, size)
    ExportController->>ExportService: list(user, all, page, size)
    ExportService->>ExportJobRepository: findByRequestedBy(userId, pageable)
    ExportJobRepository-->>ExportService: Công việc đã hoàn tất
    ExportService-->>ExportController: Công việc COMPLETED và thông tin tệp
    ExportController-->>DataAiService: Công việc COMPLETED và thông tin tệp
    DataAiService-->>ExportsState: Công việc COMPLETED và thông tin tệp
    Note over ExportsState,ExportGenerationService: Tệp được sinh trong nền, minh họa lượt theo dõi nhận công việc đã COMPLETED.
    U->>UI: Chọn tải tệp Excel
    UI->>ExportsState: _download(job)
    ExportsState->>DataAiService: downloadExport(id)
    DataAiService->>ExportController: download(user, id)
    ExportController->>ExportService: download(user, id)
    ExportService->>ExportJobRepository: findById(id)
    ExportJobRepository-->>ExportService: Công việc xuất thuộc người dùng
    Note over ExportService: Kiểm tra quyền, trạng thái, hạn lưu và sự tồn tại của tệp trước khi trả tài nguyên tải xuống.
    ExportService-->>ExportController: Nội dung tệp Excel
    ExportController-->>DataAiService: Nội dung tệp Excel
    DataAiService->>DownloadedFile: writeAsBytes(bytes)
    DownloadedFile-->>DataAiService: Tệp đã lưu trên thiết bị
    DataAiService-->>ExportsState: Đối tượng File của tệp Excel trên thiết bị
    ExportsState->>SharePlus: share(params)
    SharePlus-->>ExportsState: Bảng chia sẻ hệ điều hành
    ExportsState-->>UI: Hoàn tất thao tác chia sẻ
    UI-->>U: Bảng chia sẻ với tệp Excel vừa tải
```

**Hình 27b: Biểu đồ tuần tự tra cứu quan trắc, xuất Excel và chia sẻ tệp trên ứng dụng di động**

**Mã PlantUML tương ứng:**

```plantuml
@startuml
skinparam dpi 100
skinparam backgroundColor White
skinparam shadowing false
skinparam defaultFontName Arial
skinparam defaultFontSize 14
skinparam BoxPadding 5
skinparam MaxMessageSize 150
skinparam RoundCorner 12
skinparam responseMessageBelowArrow true

skinparam sequence {
    ArrowColor Black
    ArrowThickness 1
    ArrowFontSize 13
    ArrowFontColor Black
    ActorBackgroundColor #87CEEB
    ActorBorderColor #407B91
    ActorFontSize 14
    ParticipantBackgroundColor #87CEEB
    ParticipantBorderColor #407B91
    ParticipantFontColor Black
    ParticipantFontSize 14
    ParticipantBorderThickness 1
    LifeLineBorderColor Black
    LifeLineBackgroundColor #E8F5FC
    LifeLineBorderThickness 1
    GroupBackgroundColor White
    GroupBorderColor Black
    GroupBorderThickness 1
    GroupHeaderFontSize 13
    GroupFontSize 13
    GroupFontColor Black
    GroupHeaderFontColor Black
    DividerBackgroundColor White
    DividerBorderColor Black
    MessageAlign center
}
hide footbox
autonumber
actor "Người dùng có quyền dữ liệu trên app" as U
participant "«boundary»\nDữ liệu & AI / Xuất file" as UI
participant "«control»\n_ObservationsTabState" as ObservationsState
participant "«control»\nDataAiService" as DataAiService
participant "«control»\n_ExportsTabState" as ExportsState
participant "«control»\nObservationController" as ObservationController
participant "«control»\nObservationService" as ObservationService
participant "«repository»\nObservedWeatherHistoryRepository" as ObservedWeatherHistoryRepository
participant "«control»\nExportController" as ExportController
participant "«control»\nExportService" as ExportService
participant "«repository»\nExportJobRepository" as ExportJobRepository
participant "«control»\nExportGenerationService" as ExportGenerationService
participant "«component»\nXlsxExportWriter" as XlsxExportWriter
participant "file:File" as DownloadedFile
participant "SharePlus" as SharePlus
U -> UI : Đặt bộ lọc và tra cứu quan trắc
UI -> ObservationsState : _search()
ObservationsState -> DataAiService : observations(query)
DataAiService -> ObservationController : list(...)
ObservationController -> ObservationService : list(...)
ObservationService -> ObservedWeatherHistoryRepository : count(...)
ObservedWeatherHistoryRepository --> ObservationService : Tổng số bản ghi
ObservationService -> ObservedWeatherHistoryRepository : findPage(...)
ObservedWeatherHistoryRepository --> ObservationService : Các bản ghi của trang
ObservationService --> ObservationController : Trang dữ liệu quan trắc
ObservationController --> DataAiService : Trang dữ liệu quan trắc
DataAiService --> ObservationsState : Trang dữ liệu quan trắc
ObservationsState --> UI : Danh sách và biểu đồ quan trắc
UI --> U : Dữ liệu quan trắc
U -> UI : Chọn Xuất Excel
UI -> ObservationsState : _export()
ObservationsState -> DataAiService : createExport(payload)
DataAiService -> ExportController : create(user, request, locale)
ExportController -> ExportService : create(user, request, locale)
ExportService -> ExportJobRepository : insert(job)
ExportJobRepository --> ExportService : Công việc xuất mới
ExportService ->> ExportGenerationService : generate(jobId)
ExportService --> ExportController : Mã công việc và trạng thái QUEUED
ExportController --> DataAiService : Mã công việc và trạng thái QUEUED
DataAiService --> ObservationsState : Mã công việc và trạng thái QUEUED
ObservationsState --> UI : Chuyển sang thẻ Xuất file
ExportGenerationService -> ExportJobRepository : findById(jobId)
ExportJobRepository --> ExportGenerationService : Thông tin yêu cầu xuất
ExportGenerationService -> ExportJobRepository : markRunning(...)
ExportJobRepository --> ExportGenerationService : Đã chuyển sang RUNNING
ExportGenerationService -> ObservedWeatherHistoryRepository : stream(...)
ObservedWeatherHistoryRepository --> ExportGenerationService : Luồng dữ liệu quan trắc
ExportGenerationService -> XlsxExportWriter : write(file, sheetName, headers, rows, ...)
XlsxExportWriter --> ExportGenerationService : Số dòng và thông tin tệp
ExportGenerationService -> ExportJobRepository : markCompleted(...)
ExportJobRepository --> ExportGenerationService : Đã lưu đường dẫn và trạng thái COMPLETED
ExportsState -> DataAiService : exports(query)
DataAiService -> ExportController : list(user, all, page, size)
ExportController -> ExportService : list(user, all, page, size)
ExportService -> ExportJobRepository : findByRequestedBy(userId, pageable)
ExportJobRepository --> ExportService : Công việc đã hoàn tất
ExportService --> ExportController : Công việc COMPLETED và thông tin tệp
ExportController --> DataAiService : Công việc COMPLETED và thông tin tệp
DataAiService --> ExportsState : Công việc COMPLETED và thông tin tệp
note over ExportsState,ExportGenerationService : Tệp được sinh trong nền, minh họa lượt theo dõi nhận công việc đã COMPLETED.
U -> UI : Chọn tải tệp Excel
UI -> ExportsState : _download(job)
ExportsState -> DataAiService : downloadExport(id)
DataAiService -> ExportController : download(user, id)
ExportController -> ExportService : download(user, id)
ExportService -> ExportJobRepository : findById(id)
ExportJobRepository --> ExportService : Công việc xuất thuộc người dùng
note over ExportService : Kiểm tra quyền, trạng thái, hạn lưu và sự tồn tại của tệp trước khi trả tài nguyên tải xuống.
ExportService --> ExportController : Nội dung tệp Excel
ExportController --> DataAiService : Nội dung tệp Excel
DataAiService -> DownloadedFile : writeAsBytes(bytes)
DownloadedFile --> DataAiService : Tệp đã lưu trên thiết bị
DataAiService --> ExportsState : Đối tượng File của tệp Excel trên thiết bị
ExportsState -> SharePlus : share(params)
SharePlus --> ExportsState : Bảng chia sẻ hệ điều hành
ExportsState --> UI : Hoàn tất thao tác chia sẻ
UI --> U : Bảng chia sẻ với tệp Excel vừa tải
@enduml
```

**Kết quả trên app:** App nhận công việc COMPLETED, ghi bản Excel vào thư mục tạm và mở bảng chia sẻ của hệ điều hành với tệp vừa tải.

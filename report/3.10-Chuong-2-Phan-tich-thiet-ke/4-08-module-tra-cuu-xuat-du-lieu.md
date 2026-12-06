### 4.8. Module tra cứu và xuất dữ liệu khí tượng

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.8 và biểu đồ hoạt động tại mục 3.8.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.8.

**Phạm vi biểu đồ:** Người dùng tra cứu dữ liệu quan trắc, yêu cầu xuất Excel và tải tệp sau khi công việc hoàn tất.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện tra cứu và xuất dữ liệu trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API của `simulation-service` | `ObservationController / ExportController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ObservationService / ExportService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `ObservedWeatherHistoryRepository`, `ExportJobRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |
| W | **Control** | Tác vụ nghiệp vụ bất đồng bộ trong `simulation-service` | `ExportGenerationServiceImpl`: đọc dữ liệu, dùng bộ ghi Excel để sinh tệp và cập nhật ExportJob qua repository. |
| F | **Lifeline thường** — kho tệp | Hệ thống tệp của môi trường chạy `simulation-service` | Thư mục cấu hình bởi `app.exports.dir` lưu tệp `.xlsx`; `export_jobs` trong MongoDB chỉ lưu metadata như đường dẫn, số dòng, trạng thái và thời hạn. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng tra cứu dữ liệu quan trắc, yêu cầu xuất Excel và tải tệp sau khi công việc hoàn tất. Người dùng có quyền RESEARCHER hoặc ADMIN; bộ lọc hợp lệ và có dữ liệu quan trắc, hàng đợi tiếp nhận công việc, tệp được sinh thành công và còn tồn tại khi tải.

**Kịch bản trên web:**

1. Người dùng chọn bộ lọc và Áp dụng trên giao diện.
2. Giao diện gọi hàm "`ObservationController.list(...)`" để tra cứu dữ liệu kèm JWT.
3. Bộ điều khiển gọi hàm "`ObservationService.list(...)`" để kiểm tra quyền và bộ lọc.
4. Dịch vụ xử lý gọi các hàm "`ObservedWeatherHistoryRepository.count(...)`", "`ObservedWeatherHistoryRepository.findPage(...)`" để truy vấn dữ liệu có phân trang.
5. Kho dữ liệu trả các bản ghi và tổng số cho dịch vụ xử lý.
6. Dịch vụ xử lý trả kết quả tra cứu cho bộ điều khiển.
7. Bộ điều khiển trả bảng dữ liệu cho giao diện.
8. Giao diện hiển thị kết quả cho người dùng.
9. Người dùng chọn Xuất Excel trên giao diện.
10. Giao diện gọi hàm "`ExportController.create(user, request, locale)`" để gửi yêu cầu xuất theo bộ lọc.
11. Bộ điều khiển gọi hàm "`ExportService.create(user, request, locale)`" để kiểm tra và tạo yêu cầu xuất.
12. Dịch vụ xử lý gọi hàm "`ExportJobRepository.insert(job)`" để lưu ExportJob PENDING.
13. Kho dữ liệu trả mã công việc cho dịch vụ xử lý.
14. Dịch vụ xử lý gọi hàm "`ExportGenerationService.generate(jobId)`" để giao tạo tệp trong nền.
15. Dịch vụ xử lý trả mã công việc và trạng thái ban đầu cho bộ điều khiển.
16. Bộ điều khiển trả theo dõi yêu cầu xuất cho giao diện.
17. Tác vụ nền gọi các hàm "`ExportJobRepository.markRunning(...)`", "`ObservedWeatherHistoryRepository.stream(...)`" để cập nhật RUNNING và đọc dữ liệu.
18. Kho dữ liệu trả dữ liệu xuất cho tác vụ nền.
19. Tác vụ nền gọi các hàm "`Files.createDirectories(...)`", "`Files.newOutputStream(file)`" để tạo tệp Excel.
20. undefined trả đường dẫn và thông tin tệp cho tác vụ nền.
21. Tác vụ nền gọi hàm "`ExportJobRepository.markCompleted(...)`" để cập nhật COMPLETED, số dòng và thời hạn.
22. Giao diện gọi hàm "`ExportController.get(user, id)`" để lấy trạng thái yêu cầu xuất.
23. Bộ điều khiển gọi hàm "`ExportService.get(user, id)`" để đọc công việc được phép truy cập.
24. Dịch vụ xử lý gọi hàm "`ExportJobRepository.findById(id)`" để đọc ExportJob.
25. Kho dữ liệu trả công việc COMPLETED và thông tin tệp cho dịch vụ xử lý.
26. Dịch vụ xử lý trả trạng thái COMPLETED cho bộ điều khiển.
27. Bộ điều khiển trả công việc xuất đã hoàn tất cho giao diện.
28. Người dùng tải tệp trên giao diện.
29. Giao diện gọi hàm "`ExportController.download(user, id)`" để yêu cầu tải theo mã công việc.
30. Bộ điều khiển gọi hàm "`ExportService.download(user, id)`" để kiểm tra quyền, trạng thái COMPLETED và tệp.
31. Dịch vụ xử lý gọi các hàm "`Files.isRegularFile(path)`", "`Files.size(path)`" để đọc tệp của công việc đã hoàn tất.
32. undefined trả tệp Excel và thông tin tệp cho dịch vụ xử lý.
33. Dịch vụ xử lý trả tệp Excel được phép tải cho bộ điều khiển.
34. Bộ điều khiển trả kết quả tải tệp cho giao diện.
35. Giao diện hoàn tất bước tải tệp Excel cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện tra cứu và xuất dữ liệu trên web
    participant C as «control» ObservationController / ExportController
    participant S as «control» ObservationService / ExportService
    participant D as Repository / weather_db (Lifeline gộp)
    participant W as «control» ExportGenerationService
    participant F as Kho tệp Excel (Lifeline kho tệp)
    U->>UI: Chọn bộ lọc và Áp dụng
    UI->>C: ObservationController.list(...)
    C->>S: ObservationService.list(...)
    S->>D: ObservedWeatherHistoryRepository.count(...)#59; ObservedWeatherHistoryRepository.findPage(...)
    D-->>S: Các bản ghi và tổng số
    S-->>C: Kết quả tra cứu
    C-->>UI: Bảng dữ liệu
    UI-->>U: Hiển thị kết quả
    U->>UI: Chọn Xuất Excel
    UI->>C: ExportController.create(user, request, locale)
    C->>S: ExportService.create(user, request, locale)
    S->>D: ExportJobRepository.insert(job)
    D-->>S: Mã công việc
    S-)W: ExportGenerationService.generate(jobId)
    S-->>C: Mã công việc và trạng thái ban đầu
    C-->>UI: Theo dõi yêu cầu xuất
    W->>D: ExportJobRepository.markRunning(...)#59; ObservedWeatherHistoryRepository.stream(...)
    D-->>W: Dữ liệu xuất
    W->>F: Files.createDirectories(...)#59; Files.newOutputStream(file)
    F-->>W: Đường dẫn và thông tin tệp
    W->>D: ExportJobRepository.markCompleted(...)
    UI->>C: ExportController.get(user, id)
    C->>S: ExportService.get(user, id)
    S->>D: ExportJobRepository.findById(id)
    D-->>S: Công việc COMPLETED và thông tin tệp
    S-->>C: Trạng thái COMPLETED
    C-->>UI: Công việc xuất đã hoàn tất
    U->>UI: Tải tệp
    UI->>C: ExportController.download(user, id)
    C->>S: ExportService.download(user, id)
    S->>F: Files.isRegularFile(path)#59; Files.size(path)
    F-->>S: Tệp Excel và thông tin tệp
    S-->>C: Tệp Excel được phép tải
    C-->>UI: Kết quả tải tệp
    UI-->>U: Nhận tệp Excel tải xuống
    Note over UI,C: Tệp được sinh trong nền; sơ đồ thể hiện lượt kiểm tra công việc đã COMPLETED trước khi tải xuống.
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng" as U
participant "«boundary»\nGiao diện tra cứu và xuất\ndữ liệu trên web" as UI
participant "«control»\nObservationController /\nExportController" as C
participant "«control»\nObservationService /\nExportService" as S
participant "Repository / weather_db\n(Lifeline gộp)" as D
participant "«control»\nExportGenerationService" as W
participant "Kho tệp Excel (Lifeline kho\ntệp)" as F
U -> UI : Chọn bộ lọc và Áp dụng
UI -> C : ObservationController.list(...)
C -> S : ObservationService.list(...)
S -> D : ObservedWeatherHistoryRepository.count(...);\nObservedWeatherHistoryRepository.findPage(...)
activate D
D --> S : Các bản ghi và tổng số
deactivate D
S --> C : Kết quả tra cứu
C --> UI : Bảng dữ liệu
UI --> U : Hiển thị kết quả
U -> UI : Chọn Xuất Excel
UI -> C : ExportController.create(user, request, locale)
C -> S : ExportService.create(user, request, locale)
S -> D : ExportJobRepository.insert(job)
activate D
D --> S : Mã công việc
deactivate D
S ->> W : ExportGenerationService.generate(jobId)
S --> C : Mã công việc và trạng thái ban đầu
C --> UI : Theo dõi yêu cầu xuất
W -> D : ExportJobRepository.markRunning(...);\nObservedWeatherHistoryRepository.stream(...)
activate D
D --> W : Dữ liệu xuất
deactivate D
W -> F : Files.createDirectories(...);\nFiles.newOutputStream(file)
activate F
F --> W : Đường dẫn và thông tin tệp
deactivate F
W -> D : ExportJobRepository.markCompleted(...)
UI -> C : ExportController.get(user, id)
C -> S : ExportService.get(user, id)
S -> D : ExportJobRepository.findById(id)
activate D
D --> S : Công việc COMPLETED và thông tin tệp
deactivate D
S --> C : Trạng thái COMPLETED
C --> UI : Công việc xuất đã hoàn tất
U -> UI : Tải tệp
UI -> C : ExportController.download(user, id)
C -> S : ExportService.download(user, id)
S -> F : Files.isRegularFile(path);\nFiles.size(path)
activate F
F --> S : Tệp Excel và thông tin tệp
deactivate F
S --> C : Tệp Excel được phép tải
C --> UI : Kết quả tải tệp
UI --> U : Nhận tệp Excel tải xuống
note over UI,C : Tệp được sinh trong nền; sơ đồ thể hiện lượt kiểm tra công việc\nđã COMPLETED trước khi tải xuống.
@enduml
```

**Kết quả:** Công việc xuất chuyển từ PENDING qua RUNNING đến COMPLETED; người dùng tải được tệp Excel của dữ liệu đã tra cứu.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Dữ liệu & AI / Xuất file: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `Trạng thái thẻ / DataAiService`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | Tầng API của `simulation-service` | `ObservationController / ExportController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ObservationService / ExportService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `ObservedWeatherHistoryRepository`, `ExportJobRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |
| W | **Control** | Tác vụ nghiệp vụ bất đồng bộ trong `simulation-service` | `ExportGenerationServiceImpl`: đọc dữ liệu, dùng bộ ghi Excel để sinh tệp và cập nhật ExportJob qua repository. |
| F | **Lifeline thường** — kho tệp | Hệ thống tệp của môi trường chạy `simulation-service` | Thư mục cấu hình bởi `app.exports.dir` lưu tệp `.xlsx`; `export_jobs` trong MongoDB chỉ lưu metadata như đường dẫn, số dòng, trạng thái và thời hạn. |
| L | **Lifeline thường** | Hệ thống tệp trên thiết bị | Thư mục tạm do `getTemporaryDirectory` cung cấp, khác kho Excel trên backend. |
| H | **Boundary** | Bảng chia sẻ hệ điều hành | `SharePlus`: cho người dùng chọn lưu hoặc chuyển tệp sang ứng dụng khác. |

**Mục tiêu và điều kiện trên app:** Người dùng tra cứu quan trắc trên app, xuất Excel và mở bảng chia sẻ với tệp đã tải về thiết bị. Tài khoản có quyền dữ liệu; bộ lọc hợp lệ và có quan trắc, công việc xuất được tiếp nhận, sinh tệp thành công và tệp còn tồn tại khi tải.

**Kịch bản trên app:**

1. Người dùng mở Dữ liệu và đặt bộ lọc trên giao diện.
2. Giao diện gọi hàm "`_ObservationsTabState._search()`" để tra cứu dữ liệu quan trắc theo bộ lọc.
3. Bộ xử lý trên app gọi hàm "`ObservationController.list(...)`" để lấy dữ liệu quan trắc theo bộ lọc và trang.
4. Bộ điều khiển gọi hàm "`ObservationService.list(...)`" để xử lý yêu cầu tra cứu quan trắc.
5. Dịch vụ xử lý gọi hàm "`ObservedWeatherHistoryRepository.findPage(...)`" để đọc các bản ghi quan trắc phù hợp.
6. Dịch vụ xử lý trả dữ liệu quan trắc cho bộ điều khiển.
7. Bộ điều khiển trả kết quả cho bộ xử lý trên app.
8. Bộ xử lý trên app trả danh sách và biểu đồ quan trắc cho giao diện.
9. Người dùng chọn Xuất Excel khi có dữ liệu trên giao diện.
10. Giao diện gọi hàm "`_ObservationsTabState._export()`" để tạo yêu cầu xuất Excel theo bộ lọc quan trắc.
11. Bộ xử lý trên app gọi hàm "`ExportController.create(user, request, locale)`" để tạo công việc xuất dữ liệu.
12. Bộ điều khiển gọi hàm "`ExportService.create(user, request, locale)`" để kiểm tra và tạo công việc xuất.
13. Dịch vụ xử lý gọi hàm "`ExportJobRepository.insert(job)`" để ghi công việc xuất dữ liệu ở trạng thái PENDING.
14. Dịch vụ xử lý gọi hàm "`ExportGenerationService.generate(jobId)`" để giao sinh Excel trong nền.
15. Dịch vụ xử lý trả công việc đã tiếp nhận cho bộ điều khiển.
16. Bộ điều khiển trả kết quả cho bộ xử lý trên app.
17. Bộ xử lý trên app trả chuyển sang Xuất file cho giao diện.
18. Tác vụ nền gọi các hàm "`ExportJobRepository.markRunning(...)`", "`ObservedWeatherHistoryRepository.stream(...)`" để cập nhật RUNNING và đọc dữ liệu quan trắc để xuất.
19. Tác vụ nền gọi các hàm "`Files.createDirectories(...)`", "`Files.newOutputStream(file)`" để ghi tệp Excel được sinh từ dữ liệu quan trắc.
20. Tác vụ nền gọi hàm "`ExportJobRepository.markCompleted(...)`" để lưu đường dẫn, thời hạn và trạng thái COMPLETED của công việc.
21. Bộ xử lý trên app gọi hàm "`ExportController.list(user, all, page, size)`" để lấy danh sách yêu cầu xuất.
22. Bộ điều khiển gọi hàm "`ExportService.list(user, all, page, size)`" để tra cứu theo quyền người dùng.
23. Dịch vụ xử lý gọi hàm "`ExportJobRepository.findByRequestedBy(userId, pageable)`" để đọc công việc.
24. Dịch vụ xử lý trả danh sách công việc và trạng thái COMPLETED cho bộ điều khiển.
25. Bộ điều khiển trả kết quả cho bộ xử lý trên app.
26. Bộ xử lý trên app trả công việc xuất đã hoàn tất cho giao diện.
27. Người dùng chọn tải tệp trên giao diện.
28. Giao diện gọi hàm "`_ExportsTabState._download(job)`" để tải công việc đã chọn.
29. Bộ xử lý trên app gọi hàm "`ExportController.download(user, id)`" để tải tệp Excel theo mã công việc.
30. Bộ điều khiển gọi hàm "`ExportService.download(user, id)`" để kiểm tra quyền, trạng thái COMPLETED và tệp.
31. Dịch vụ xử lý gọi các hàm "`Files.isRegularFile(path)`", "`Files.size(path)`" để đọc nội dung tệp của công việc đã hoàn tất.
32. undefined trả tệp Excel và thông tin tệp cho dịch vụ xử lý.
33. Dịch vụ xử lý trả tệp Excel được phép tải cho bộ điều khiển.
34. Bộ điều khiển trả kết quả tải cho bộ xử lý trên app.
35. Bộ xử lý trên app gọi hàm "`File.writeAsBytes(bytes)`" để ghi vào thư mục tạm.
36. Bộ xử lý trên app gọi hàm "`SharePlus.instance.share(params)`" để mở chia sẻ với tệp vừa tải.
37. Bảng chia sẻ của hệ điều hành hiển thị tệp Excel để người dùng chọn nơi lưu hoặc ứng dụng nhận.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền dữ liệu trên app
    participant UI as «boundary» Dữ liệu & AI / Xuất file
    participant M as «control» Trạng thái thẻ / DataAiService
    participant C as «control» ObservationController / ExportController
    participant S as «control» ObservationService / ExportService
    participant D as Repository / weather_db
    participant W as «control» ExportGenerationService
    participant F as Kho Excel trên backend
    participant L as Thư mục tạm trên thiết bị
    participant H as «boundary» Bảng chia sẻ hệ điều hành
    U->>UI: Mở Dữ liệu và đặt bộ lọc
    UI->>M: _ObservationsTabState._search()
    M->>C: ObservationController.list(...)
    C->>S: ObservationService.list(...)
    S->>D: ObservedWeatherHistoryRepository.findPage(...)
    S-->>C: Dữ liệu quan trắc
    C-->>M: Kết quả
    M-->>UI: Danh sách và biểu đồ quan trắc
    U->>UI: Chọn Xuất Excel khi có dữ liệu
    UI->>M: _ObservationsTabState._export()
    M->>C: ExportController.create(user, request, locale)
    C->>S: ExportService.create(user, request, locale)
    S->>D: ExportJobRepository.insert(job)
    S-)W: ExportGenerationService.generate(jobId)
    S-->>C: Công việc đã tiếp nhận
    C-->>M: Kết quả
    M-->>UI: Chuyển sang Xuất file
    W->>D: ExportJobRepository.markRunning(...)#59; ObservedWeatherHistoryRepository.stream(...)
    W->>F: Files.createDirectories(...)#59; Files.newOutputStream(file)
    W->>D: ExportJobRepository.markCompleted(...)
    M->>C: ExportController.list(user, all, page, size)
    C->>S: ExportService.list(user, all, page, size)
    S->>D: ExportJobRepository.findByRequestedBy(userId, pageable)
    S-->>C: Danh sách công việc và trạng thái COMPLETED
    C-->>M: Kết quả
    M-->>UI: Công việc xuất đã hoàn tất
    U->>UI: Chọn tải tệp
    UI->>M: _ExportsTabState._download(job)
    M->>C: ExportController.download(user, id)
    C->>S: ExportService.download(user, id)
    S->>F: Files.isRegularFile(path)#59; Files.size(path)
    F-->>S: Tệp Excel và thông tin tệp
    S-->>C: Tệp Excel được phép tải
    C-->>M: Kết quả tải
    M->>L: File.writeAsBytes(bytes)
    M->>H: SharePlus.instance.share(params)
    H-->>U: Bảng chia sẻ với tệp Excel vừa tải
    Note over M,C: Tệp được sinh trong nền; sơ đồ thể hiện lượt tải danh sách có công việc đã COMPLETED.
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
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng có quyền dữ liệu\ntrên app" as U
participant "«boundary»\nDữ liệu & AI / Xuất file" as UI
participant "«control»\nTrạng thái thẻ /\nDataAiService" as M
participant "«control»\nObservationController /\nExportController" as C
participant "«control»\nObservationService /\nExportService" as S
participant "Repository / weather_db" as D
participant "«control»\nExportGenerationService" as W
participant "Kho Excel trên backend" as F
participant "Thư mục tạm trên thiết bị" as L
participant "«boundary»\nBảng chia sẻ hệ điều hành" as H
U -> UI : Mở Dữ liệu và đặt bộ lọc
UI -> M : _ObservationsTabState._search()
M -> C : ObservationController.list(...)
C -> S : ObservationService.list(...)
S -> D : ObservedWeatherHistoryRepository.findPage(...)
S --> C : Dữ liệu quan trắc
C --> M : Kết quả
M --> UI : Danh sách và biểu đồ quan trắc
U -> UI : Chọn Xuất Excel khi có dữ liệu
UI -> M : _ObservationsTabState._export()
M -> C : ExportController.create(user, request, locale)
C -> S : ExportService.create(user, request, locale)
S -> D : ExportJobRepository.insert(job)
S ->> W : ExportGenerationService.generate(jobId)
S --> C : Công việc đã tiếp nhận
C --> M : Kết quả
M --> UI : Chuyển sang Xuất file
W -> D : ExportJobRepository.markRunning(...);\nObservedWeatherHistoryRepository.stream(...)
W -> F : Files.createDirectories(...);\nFiles.newOutputStream(file)
W -> D : ExportJobRepository.markCompleted(...)
M -> C : ExportController.list(user, all, page, size)
C -> S : ExportService.list(user, all, page, size)
S -> D : ExportJobRepository.findByRequestedBy(userId, pageable)
S --> C : Danh sách công việc và trạng thái COMPLETED
C --> M : Kết quả
M --> UI : Công việc xuất đã hoàn tất
U -> UI : Chọn tải tệp
UI -> M : _ExportsTabState._download(job)
M -> C : ExportController.download(user, id)
C -> S : ExportService.download(user, id)
S -> F : Files.isRegularFile(path);\nFiles.size(path)
activate F
F --> S : Tệp Excel và thông tin tệp
deactivate F
S --> C : Tệp Excel được phép tải
C --> M : Kết quả tải
M -> L : File.writeAsBytes(bytes)
M -> H : SharePlus.instance.share(params)
H --> U : Bảng chia sẻ với tệp Excel vừa tải
note over M,C : Tệp được sinh trong nền; sơ đồ thể hiện lượt tải danh sách có\ncông việc đã COMPLETED.
@enduml
```

**Kết quả trên app:** App nhận công việc COMPLETED, ghi bản Excel vào thư mục tạm và mở bảng chia sẻ của hệ điều hành với tệp vừa tải.

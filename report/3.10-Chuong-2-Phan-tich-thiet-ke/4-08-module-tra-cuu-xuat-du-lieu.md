### 4.8. Module tra cứu và xuất dữ liệu khí tượng

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.8 cùng biểu đồ hoạt động tại mục 3.8. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.8.

**Phạm vi đối chiếu với use case:** Hình mô tả tra cứu dữ liệu, tạo yêu cầu xuất Excel, theo dõi xử lý nền và tải tệp của mục 2.8. Bộ lọc lượt thu thập và xuất kết quả mô phỏng là các lựa chọn khác theo use case; xuất kết quả mô phỏng còn kiểm tra quyền và trạng thái phiên. Không đồng nhất nhánh tra cứu này với lịch sử công khai ở mục 2.4.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện tra cứu và xuất dữ liệu: bộ lọc, bảng kết quả phân trang, nút Xuất Excel, phần theo dõi công việc xuất và thao tác tải tệp. |
| C | **Control** | Tầng API của `simulation-service` | `ObservationController`, `IngestionController`, `ExportController`: tiếp nhận tra cứu, tạo yêu cầu xuất, kiểm tra trạng thái và tải tệp. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ObservationService`, `IngestionService`, `ExportService`: kiểm tra bộ lọc, quyền và thông tin công việc. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `ExportJobRepository` → `export_jobs`; `ObservedWeatherHistoryRepository` → `observed_weather_history`; `RawWeatherIngestionRepository` → `raw_weather_ingestions`; `SimulationSessionRepository` → `simulation_sessions`; `SimulationResultRepository` → `simulation_results`; `WeatherDataSourceRepository` → `weather_data_sources`. |
| W | **Control** | Tác vụ nghiệp vụ bất đồng bộ trong `simulation-service` | `ExportGenerationServiceImpl`: đọc dữ liệu, dùng bộ ghi Excel để sinh tệp và cập nhật ExportJob qua repository. |
| F | **Lifeline thường** — kho tệp | Hệ thống tệp của môi trường chạy `simulation-service` | Thư mục cấu hình bởi `app.exports.dir` lưu tệp `.xlsx`; `export_jobs` trong MongoDB chỉ lưu metadata như đường dẫn, số dòng, trạng thái và thời hạn. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Tra cứu dữ liệu nghiệp vụ rồi tạo, theo dõi và tải tệp Excel theo bộ lọc. Có quyền nghiên cứu hoặc quản trị; bộ lọc trong giới hạn. Tệp tải xuống thuộc người yêu cầu hoặc ADMIN; công việc ở trạng thái COMPLETED và tệp còn tồn tại trong kho. Thời hạn được lưu cùng thông tin công việc để tác vụ dọn dẹp xóa tệp và chuyển trạng thái EXPIRED.

**Kịch bản trên web:**

1. Người dùng chọn bộ lọc và chọn Áp dụng trên giao diện tra cứu và xuất dữ liệu.
2. Giao diện tra cứu và xuất dữ liệu gọi hàm "`ObservationController.list(...)`" để tra cứu dữ liệu kèm JWT.
3. Bộ điều khiển gọi hàm "`ObservationService.list(...)`" để kiểm tra quyền và bộ lọc.
4. Dịch vụ xử lý gọi các hàm "`ObservedWeatherHistoryRepository.count(...)`", "`ObservedWeatherHistoryRepository.findPage(...)`" để truy vấn dữ liệu có phân trang.
5. Kho dữ liệu trả các bản ghi và tổng số cho dịch vụ xử lý.
6. Dịch vụ xử lý trả kết quả tra cứu cho bộ điều khiển.
7. Bộ điều khiển trả bảng dữ liệu về giao diện tra cứu và xuất dữ liệu.
8. Giao diện tra cứu và xuất dữ liệu hiển thị kết quả cho người dùng.
9. Người dùng chọn Xuất Excel trên giao diện tra cứu và xuất dữ liệu.
10. Giao diện tra cứu và xuất dữ liệu gọi hàm "`ExportController.create(user, request, locale)`" để gửi yêu cầu xuất theo bộ lọc.
11. Bộ điều khiển gọi hàm "`ExportService.create(user, request, locale)`" để kiểm tra và tạo yêu cầu xuất.
12. Dịch vụ xử lý gọi hàm "`ExportJobRepository.insert(job)`" để lưu ExportJob PENDING.
13. Kho dữ liệu trả mã công việc cho dịch vụ xử lý.
14. Dịch vụ xử lý gọi hàm "`ExportGenerationService.generate(jobId)`" để giao tạo tệp trong nền.
15. Nếu hàng đợi đầy, dịch vụ xử lý gọi hàm "`ExportJobRepository.deleteById(jobId)`" để xóa yêu cầu vừa tạo.
16. Dịch vụ xử lý trả lỗi không tiếp nhận công việc cho bộ điều khiển.
17. Bộ điều khiển trả thông báo thử lại về giao diện tra cứu và xuất dữ liệu.
18. Nếu công việc được tiếp nhận, dịch vụ xử lý trả mã công việc và trạng thái ban đầu cho bộ điều khiển.
19. Bộ điều khiển trả thông tin theo dõi yêu cầu xuất về giao diện tra cứu và xuất dữ liệu.
20. Trong quá trình sinh tệp nền, tác vụ tạo tệp Excel gọi các hàm "`ExportJobRepository.markRunning(...)`", "`ObservedWeatherHistoryRepository.stream(...)`" để cập nhật RUNNING và đọc dữ liệu.
21. Kho dữ liệu trả dữ liệu xuất cho tác vụ ExportGenerationService.
22. Tác vụ tạo tệp Excel gọi các hàm "`Files.createDirectories(...)`", "`Files.newOutputStream(file)`" để tạo tệp Excel.
23. Nếu tạo tệp thành công, kho tệp trả đường dẫn và thông tin tệp cho tác vụ ExportGenerationService.
24. Tác vụ tạo tệp Excel gọi hàm "`ExportJobRepository.markCompleted(...)`" để cập nhật COMPLETED, số dòng và thời hạn.
25. Nếu tạo tệp thất bại, tác vụ tạo tệp Excel gọi hàm "`ExportJobRepository.markFailed(...)`" để cập nhật FAILED và lý do.
26. Song song với việc sinh tệp, giao diện tra cứu và xuất dữ liệu gọi hàm "`ExportController.get(user, id)`" để lấy trạng thái yêu cầu xuất.
27. Bộ điều khiển gọi hàm "`ExportService.get(user, id)`" để đọc công việc được phép truy cập.
28. Dịch vụ xử lý gọi hàm "`ExportJobRepository.findById(id)`" để đọc ExportJob.
29. Kho dữ liệu trả thông tin công việc cho dịch vụ xử lý.
30. Dịch vụ xử lý trả trạng thái hiện tại cho bộ điều khiển.
31. Bộ điều khiển trả tiến độ hoặc kết quả về giao diện tra cứu và xuất dữ liệu.
32. Khi tệp đã hoàn tất và muốn tải xuống, người dùng chọn tải tệp trên giao diện tra cứu và xuất dữ liệu.
33. Giao diện tra cứu và xuất dữ liệu gọi hàm "`ExportController.download(user, id)`" để yêu cầu tải theo mã công việc.
34. Bộ điều khiển gọi hàm "`ExportService.download(user, id)`" để kiểm tra quyền, trạng thái COMPLETED và tệp.
35. Dịch vụ xử lý gọi các hàm "`Files.isRegularFile(path)`", "`Files.size(path)`" để đọc tệp của công việc đã hoàn tất.
36. Kho tệp trả nội dung Excel hoặc lỗi tệp cho dịch vụ xử lý.
37. Dịch vụ xử lý trả tệp tải xuống hoặc lý do từ chối cho bộ điều khiển.
38. Bộ điều khiển trả kết quả tải tệp về giao diện tra cứu và xuất dữ liệu.
39. Giao diện tra cứu và xuất dữ liệu cho người dùng lưu tệp Excel hoặc hiển thị lỗi.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện tra cứu và xuất dữ liệu trên web
    participant C as «control» ObservationController / IngestionController / ExportController
    participant S as «control» ObservationService / IngestionService / ExportService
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
    alt Hàng đợi đầy
        S->>D: ExportJobRepository.deleteById(jobId)
        S-->>C: Lỗi không tiếp nhận công việc
        C-->>UI: Thông báo thử lại
    else Tiếp nhận công việc
        S-->>C: Mã công việc và trạng thái ban đầu
        C-->>UI: Theo dõi yêu cầu xuất
        par Sinh tệp trong nền
            W->>D: ExportJobRepository.markRunning(...)#59; ObservedWeatherHistoryRepository.stream(...)
            D-->>W: Dữ liệu xuất
            W->>F: Files.createDirectories(...)#59; Files.newOutputStream(file)
            alt Tạo tệp thành công
                F-->>W: Đường dẫn và thông tin tệp
                W->>D: ExportJobRepository.markCompleted(...)
            else Tạo tệp thất bại
                W->>D: ExportJobRepository.markFailed(...)
            end
        and Theo dõi trạng thái công việc
            loop Trong khi chờ công việc kết thúc
                UI->>C: ExportController.get(user, id)
                C->>S: ExportService.get(user, id)
                S->>D: ExportJobRepository.findById(id)
                D-->>S: Thông tin công việc
                S-->>C: Trạng thái hiện tại
                C-->>UI: Tiến độ hoặc kết quả
            end
        end
        opt Tệp hoàn tất và người dùng chọn Tải xuống
            U->>UI: Tải tệp
            UI->>C: ExportController.download(user, id)
            C->>S: ExportService.download(user, id)
            S->>F: Files.isRegularFile(path)#59; Files.size(path)
            F-->>S: Nội dung Excel hoặc lỗi tệp
            S-->>C: Tệp tải xuống hoặc lý do từ chối
            C-->>UI: Kết quả tải tệp
            UI-->>U: Lưu Excel hoặc hiển thị lỗi
        end
    end
```

**Hình 27a: Biểu đồ tuần tự module tra cứu và xuất dữ liệu khí tượng trên web**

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
participant "«control»\nObservationController /\nIngestionController /\nExportController" as C
participant "«control»\nObservationService /\nIngestionService /\nExportService" as S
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
alt Hàng đợi đầy
    S -> D : ExportJobRepository.deleteById(jobId)
    S --> C : Lỗi không tiếp nhận công việc
    C --> UI : Thông báo thử lại
else Tiếp nhận công việc
    S --> C : Mã công việc và trạng thái ban đầu
    C --> UI : Theo dõi yêu cầu xuất
    par Sinh tệp trong nền
        W -> D : ExportJobRepository.markRunning(...);\nObservedWeatherHistoryRepository.stream(...)
        activate D
        D --> W : Dữ liệu xuất
        deactivate D
        W -> F : Files.createDirectories(...);\nFiles.newOutputStream(file)
        alt Tạo tệp thành công
            F --> W : Đường dẫn và thông tin tệp
            W -> D : ExportJobRepository.markCompleted(...)
        else Tạo tệp thất bại
            W -> D : ExportJobRepository.markFailed(...)
        end
    else Theo dõi trạng thái công việc
        loop Trong khi chờ công việc kết thúc
            UI -> C : ExportController.get(user, id)
            C -> S : ExportService.get(user, id)
            S -> D : ExportJobRepository.findById(id)
            activate D
            D --> S : Thông tin công việc
            deactivate D
            S --> C : Trạng thái hiện tại
            C --> UI : Tiến độ hoặc kết quả
        end
    end
    opt Tệp hoàn tất và người dùng chọn Tải xuống
        U -> UI : Tải tệp
        UI -> C : ExportController.download(user, id)
        C -> S : ExportService.download(user, id)
        S -> F : Files.isRegularFile(path);\nFiles.size(path)
        activate F
        F --> S : Nội dung Excel hoặc lỗi tệp
        deactivate F
        S --> C : Tệp tải xuống hoặc lý do từ chối
        C --> UI : Kết quả tải tệp
        UI --> U : Lưu Excel hoặc hiển thị lỗi
    end
end
@enduml
```

**Kết quả:** Xuất tệp chạy trong nền; MongoDB lưu thông tin công việc, còn nội dung Excel được lưu ở kho tệp cấu hình. Khi tải, dịch vụ kiểm tra quyền, trạng thái COMPLETED và sự tồn tại của tệp; thời hạn được xử lý qua tác vụ dọn dẹp định kỳ.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `DataAiScreen`, `IngestionTab`, `ObservationsTab`, `ExportsTab`: Các thẻ Dữ liệu & AI trên app. |
| M | **Control** | Xử lý và giao tiếp API phía app | Trạng thái các thẻ, `DataAiService` và bộ phân trang `Pager`. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | Tầng API của `simulation-service` | `ObservationController`, `IngestionController`, `ExportController`: tiếp nhận tra cứu, tạo yêu cầu xuất, kiểm tra trạng thái và tải tệp. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ObservationService`, `IngestionService`, `ExportService`: kiểm tra bộ lọc, quyền và thông tin công việc. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `ExportJobRepository` → `export_jobs`; `ObservedWeatherHistoryRepository` → `observed_weather_history`; `RawWeatherIngestionRepository` → `raw_weather_ingestions`; `SimulationSessionRepository` → `simulation_sessions`; `SimulationResultRepository` → `simulation_results`; `WeatherDataSourceRepository` → `weather_data_sources`. |
| W | **Control** | Tác vụ nghiệp vụ bất đồng bộ trong `simulation-service` | `ExportGenerationServiceImpl`: đọc dữ liệu, dùng bộ ghi Excel để sinh tệp và cập nhật ExportJob qua repository. |
| F | **Lifeline thường** — kho tệp | Hệ thống tệp của môi trường chạy `simulation-service` | Thư mục cấu hình bởi `app.exports.dir` lưu tệp `.xlsx`; `export_jobs` trong MongoDB chỉ lưu metadata như đường dẫn, số dòng, trạng thái và thời hạn. |
| L | **Lifeline thường** | Hệ thống tệp trên thiết bị | Thư mục tạm do `getTemporaryDirectory` cung cấp, khác kho Excel trên backend. |
| H | **Boundary** | Bảng chia sẻ hệ điều hành | `SharePlus`: cho người dùng chọn lưu hoặc chuyển tệp sang ứng dụng khác. |

**Mục tiêu và điều kiện trên app:** Tài khoản RESEARCHER hoặc ADMIN tra cứu dữ liệu và xuất Excel. Quyền tải được backend kiểm tra theo người yêu cầu hoặc quản trị viên.

**Kịch bản trên app:**

1. Người dùng mở Dữ liệu và đặt bộ lọc trên giao diện Dữ liệu & AI trên app.
2. Giao diện tra cứu và xuất dữ liệu trên app gọi các hàm "`_IngestionTabState._reload()`" hoặc "`_ObservationsTabState._search()`" để kiểm tra quyền, tra cứu khi được phép.
3. Bộ xử lý tra cứu và xuất dữ liệu trên app gọi các hàm "`IngestionController.list(...)`" hoặc "`ObservationController.list(...)`" để lấy lượt thu thập hoặc thực đo theo bộ lọc và trang.
4. Bộ điều khiển gọi các hàm "`IngestionService.list(...)`" hoặc "`ObservationService.list(...)`" để kiểm tra quyền và điều kiện tra cứu.
5. Dịch vụ xử lý gọi các hàm "`RawWeatherIngestionRepository.findPage(...)`" hoặc "`ObservedWeatherHistoryRepository.findPage(...)`" để đọc dữ liệu phù hợp.
6. Dịch vụ tra cứu và xuất tệp trả dữ liệu hoặc lỗi cho bộ điều khiển dữ liệu và xuất tệp.
7. Bộ điều khiển dữ liệu và xuất tệp trả kết quả cho bộ xử lý dữ liệu trên app.
8. Bộ xử lý dữ liệu trên app trả danh sách / biểu đồ, trạng thái trống hoặc lỗi cho giao diện Dữ liệu & AI trên app.
9. Người dùng chọn Xuất Excel khi có dữ liệu trên giao diện Dữ liệu & AI trên app.
10. Giao diện tra cứu và xuất dữ liệu trên app gọi các hàm "`_IngestionTabState._export()`" hoặc "`_ObservationsTabState._export()`" để tạo yêu cầu xuất theo bộ lọc.
11. Bộ xử lý tra cứu và xuất dữ liệu trên app gọi hàm "`ExportController.create(user, request, locale)`" để tạo công việc xuất dữ liệu.
12. Bộ điều khiển gọi hàm "`ExportService.create(user, request, locale)`" để kiểm tra và tạo công việc xuất.
13. Dịch vụ xử lý gọi hàm "`ExportJobRepository.insert(job)`" để ghi công việc PENDING nếu yêu cầu hợp lệ.
14. Nếu đã tạo công việc, dịch vụ xử lý gọi hàm "`ExportGenerationService.generate(jobId)`" để giao sinh Excel trong nền.
15. Nếu hàng đợi từ chối sau khi tạo công việc, dịch vụ xử lý gọi hàm "`ExportJobRepository.deleteById(jobId)`" để xóa công việc vừa tạo.
16. Nếu không tiếp nhận công việc, dịch vụ tra cứu và xuất tệp trả lỗi không tiếp nhận cho bộ điều khiển dữ liệu và xuất tệp.
17. Bộ điều khiển dữ liệu và xuất tệp trả lý do từ chối cho bộ xử lý dữ liệu trên app.
18. Bộ xử lý dữ liệu trên app trả phản hồi để giao diện Dữ liệu & AI trên app thông báo lỗi.
19. Nếu công việc được tiếp nhận, dịch vụ tra cứu và xuất tệp trả công việc đã tiếp nhận cho bộ điều khiển dữ liệu và xuất tệp.
20. Bộ điều khiển dữ liệu và xuất tệp trả kết quả cho bộ xử lý dữ liệu trên app.
21. Bộ xử lý dữ liệu trên app trả phản hồi để giao diện Dữ liệu & AI trên app chuyển sang Xuất file.
22. Trong luồng backend tạo tệp chạy song song, tác vụ tạo tệp Excel gọi các hàm "`ExportJobRepository.markRunning(...)`", "`ObservedWeatherHistoryRepository.stream(...)`" hoặc "`RawWeatherIngestionRepository.stream(...)`" để đọc dữ liệu và cập nhật RUNNING.
23. Tác vụ tạo tệp Excel gọi các hàm "`Files.createDirectories(...)`", "`Files.newOutputStream(file)`" để ghi tệp Excel nếu sinh thành công.
24. Tác vụ tạo tệp Excel gọi các hàm "`ExportJobRepository.markCompleted(...)`" hoặc "`ExportJobRepository.markFailed(...)`" để lưu trạng thái, đường dẫn và thời hạn hoặc lý do lỗi.
25. Khi có công việc PENDING / RUNNING trong danh sách, bộ xử lý tra cứu và xuất dữ liệu trên app gọi hàm "`ExportController.list(user, all, page, size)`" để lấy danh sách yêu cầu xuất.
26. Bộ điều khiển gọi hàm "`ExportService.list(user, all, page, size)`" để tra cứu theo quyền người dùng.
27. Dịch vụ xử lý gọi hàm "`ExportJobRepository.findByRequestedBy(userId, pageable)`" để đọc công việc.
28. Dịch vụ tra cứu và xuất tệp trả danh sách và trạng thái cho bộ điều khiển dữ liệu và xuất tệp.
29. Bộ điều khiển dữ liệu và xuất tệp trả kết quả cho bộ xử lý dữ liệu trên app.
30. Bộ xử lý dữ liệu trên app trả phản hồi để giao diện Dữ liệu & AI trên app cập nhật trạng thái.
31. Nếu người dùng tải tệp của công việc đã hoàn tất, người dùng chọn tải tệp trên giao diện Dữ liệu & AI trên app.
32. Giao diện tra cứu và xuất dữ liệu trên app gọi hàm "`_ExportsTabState._download(job)`" để tải công việc đã chọn.
33. Bộ xử lý tra cứu và xuất dữ liệu trên app gọi hàm "`ExportController.download(user, id)`" để tải tệp Excel theo mã công việc.
34. Bộ điều khiển gọi hàm "`ExportService.download(user, id)`" để kiểm tra quyền, trạng thái COMPLETED và tệp.
35. Dịch vụ xử lý gọi các hàm "`Files.isRegularFile(path)`", "`Files.size(path)`" để đọc nội dung tệp của công việc đã hoàn tất.
36. Kho tệp Excel trên backend trả nội dung Excel hoặc lỗi cho dịch vụ tra cứu và xuất tệp.
37. Dịch vụ tra cứu và xuất tệp trả tệp hoặc lỗi cho bộ điều khiển dữ liệu và xuất tệp.
38. Bộ điều khiển dữ liệu và xuất tệp trả kết quả tải cho bộ xử lý dữ liệu trên app.
39. Nếu có nội dung tệp, bộ xử lý tra cứu và xuất dữ liệu trên app gọi hàm "`File.writeAsBytes(bytes)`" để ghi vào thư mục tạm.
40. Bộ xử lý tra cứu và xuất dữ liệu trên app gọi hàm "`SharePlus.instance.share(params)`" để mở chia sẻ với tệp vừa tải.
41. Bảng chia sẻ của thiết bị chọn nơi lưu / ứng dụng nhận hoặc đóng.
42. Nếu không tải được, bộ xử lý dữ liệu trên app trả phản hồi để giao diện Dữ liệu & AI trên app báo lỗi và tải lại danh sách công việc.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền dữ liệu trên app
    participant UI as «boundary» Dữ liệu & AI / Xuất file
    participant M as «control» Trạng thái thẻ / DataAiService
    participant C as «control» ObservationController / IngestionController / ExportController
    participant S as «control» ObservationService / IngestionService / ExportService
    participant D as Repository / weather_db
    participant W as «control» ExportGenerationService
    participant F as Kho Excel trên backend
    participant L as Thư mục tạm trên thiết bị
    participant H as «boundary» Bảng chia sẻ hệ điều hành
    U->>UI: Mở Dữ liệu và đặt bộ lọc
    UI->>M: _IngestionTabState._reload() / _ObservationsTabState._search()
    Note over UI,M: Thiếu quyền thì thông báo và không mở dữ liệu
    M->>C: IngestionController.list(...) / ObservationController.list(...)
    C->>S: IngestionService.list(...) / ObservationService.list(...)
    S->>D: RawWeatherIngestionRepository.findPage(...) / ObservedWeatherHistoryRepository.findPage(...)
    S-->>C: Dữ liệu hoặc lỗi
    C-->>M: Kết quả
    M-->>UI: Danh sách / biểu đồ, trạng thái trống hoặc lỗi
    U->>UI: Chọn Xuất Excel khi có dữ liệu
    UI->>M: _IngestionTabState._export() / _ObservationsTabState._export()
    M->>C: ExportController.create(user, request, locale)
    C->>S: ExportService.create(user, request, locale)
    S->>D: ExportJobRepository.insert(job)
    opt Đã tạo công việc
        S-)W: ExportGenerationService.generate(jobId)
    end
    alt Không tiếp nhận công việc
        opt Hàng đợi từ chối sau khi tạo công việc
            S->>D: ExportJobRepository.deleteById(jobId)
        end
        S-->>C: Lỗi không tiếp nhận
        C-->>M: Lý do từ chối
        M-->>UI: Thông báo lỗi
    else Công việc được tiếp nhận
        S-->>C: Công việc đã tiếp nhận
        C-->>M: Kết quả
        M-->>UI: Chuyển sang Xuất file
        par Backend tạo tệp
            W->>D: ExportJobRepository.markRunning(...)#59; ObservedWeatherHistoryRepository.stream(...) / RawWeatherIngestionRepository.stream(...)
            W->>F: Files.createDirectories(...)#59; Files.newOutputStream(file)
            W->>D: ExportJobRepository.markCompleted(...) / ExportJobRepository.markFailed(...)
        and App theo dõi
            loop Có công việc PENDING / RUNNING trong danh sách
                M->>C: ExportController.list(user, all, page, size)
                C->>S: ExportService.list(user, all, page, size)
                S->>D: ExportJobRepository.findByRequestedBy(userId, pageable)
                S-->>C: Danh sách và trạng thái
                C-->>M: Kết quả
                M-->>UI: Cập nhật trạng thái
            end
        end
        opt Người dùng tải tệp của công việc đã hoàn tất
            U->>UI: Chọn tải tệp
            UI->>M: _ExportsTabState._download(job)
            M->>C: ExportController.download(user, id)
            C->>S: ExportService.download(user, id)
            S->>F: Files.isRegularFile(path)#59; Files.size(path)
            F-->>S: Nội dung Excel hoặc lỗi
            S-->>C: Tệp hoặc lỗi
            C-->>M: Kết quả tải
            alt Có nội dung tệp
                M->>L: File.writeAsBytes(bytes)
                M->>H: SharePlus.instance.share(params)
                H-->>U: Chọn nơi lưu / ứng dụng nhận hoặc đóng
            else Không tải được
                M-->>UI: Báo lỗi và tải lại danh sách công việc
            end
        end
    end
```

**Hình 27b: Biểu đồ tuần tự tra cứu và xuất dữ liệu khí tượng trên ứng dụng di động**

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
participant "«control»\nObservationController /\nIngestionController /\nExportController" as C
participant "«control»\nObservationService /\nIngestionService /\nExportService" as S
participant "Repository / weather_db" as D
participant "«control»\nExportGenerationService" as W
participant "Kho Excel trên backend" as F
participant "Thư mục tạm trên thiết bị" as L
participant "«boundary»\nBảng chia sẻ hệ điều hành" as H
U -> UI : Mở Dữ liệu và đặt bộ lọc
UI -> M : _IngestionTabState._reload() /\n_ObservationsTabState._search()
note over UI,M : Thiếu quyền thì thông báo và không mở dữ liệu
M -> C : IngestionController.list(...) /\nObservationController.list(...)
C -> S : IngestionService.list(...) /\nObservationService.list(...)
S -> D : RawWeatherIngestionRepository.findPage(...) /\nObservedWeatherHistoryRepository.findPage(...)
S --> C : Dữ liệu hoặc lỗi
C --> M : Kết quả
M --> UI : Danh sách / biểu đồ, trạng thái trống hoặc\nlỗi
U -> UI : Chọn Xuất Excel khi có dữ liệu
UI -> M : _IngestionTabState._export() /\n_ObservationsTabState._export()
M -> C : ExportController.create(user, request, locale)
C -> S : ExportService.create(user, request, locale)
S -> D : ExportJobRepository.insert(job)
opt Đã tạo công việc
    S ->> W : ExportGenerationService.generate(jobId)
end
alt Không tiếp nhận công việc
    opt Hàng đợi từ chối sau khi tạo công việc
        S -> D : ExportJobRepository.deleteById(jobId)
    end
    S --> C : Lỗi không tiếp nhận
    C --> M : Lý do từ chối
    M --> UI : Thông báo lỗi
else Công việc được tiếp nhận
    S --> C : Công việc đã tiếp nhận
    C --> M : Kết quả
    M --> UI : Chuyển sang Xuất file
    par Backend tạo tệp
        W -> D : ExportJobRepository.markRunning(...);\nObservedWeatherHistoryRepository.stream(...) /\nRawWeatherIngestionRepository.stream(...)
        W -> F : Files.createDirectories(...);\nFiles.newOutputStream(file)
        W -> D : ExportJobRepository.markCompleted(...) /\nExportJobRepository.markFailed(...)
    else App theo dõi
        loop Có công việc PENDING / RUNNING trong danh sách
            M -> C : ExportController.list(user, all, page, size)
            C -> S : ExportService.list(user, all, page, size)
            S -> D : ExportJobRepository.findByRequestedBy(userId, pageable)
            S --> C : Danh sách và trạng thái
            C --> M : Kết quả
            M --> UI : Cập nhật trạng thái
        end
    end
    opt Người dùng tải tệp của công việc đã hoàn tất
        U -> UI : Chọn tải tệp
        UI -> M : _ExportsTabState._download(job)
        M -> C : ExportController.download(user, id)
        C -> S : ExportService.download(user, id)
        S -> F : Files.isRegularFile(path);\nFiles.size(path)
        activate F
        F --> S : Nội dung Excel hoặc lỗi
        deactivate F
        S --> C : Tệp hoặc lỗi
        C --> M : Kết quả tải
        alt Có nội dung tệp
            M -> L : File.writeAsBytes(bytes)
            M -> H : SharePlus.instance.share(params)
            H --> U : Chọn nơi lưu / ứng dụng nhận hoặc đóng
        else Không tải được
            M --> UI : Báo lỗi và tải lại danh sách công việc
        end
    end
end
@enduml
```

**Kết quả trên app:** Kho tệp backend chứa Excel đã sinh; thư mục tạm của app chứa bản tải về. Bảng chia sẻ là bước riêng và không bảo đảm người dùng đã lưu ra nơi khác.

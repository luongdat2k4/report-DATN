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
2. Giao diện tra cứu và xuất dữ liệu gửi yêu cầu tra cứu dữ liệu kèm JWT đến API dữ liệu và xuất tệp.
3. API yêu cầu dịch vụ xử lý kiểm tra quyền và bộ lọc.
4. Dịch vụ xử lý yêu cầu kho dữ liệu truy vấn dữ liệu có phân trang.
5. Kho dữ liệu trả các bản ghi và tổng số cho dịch vụ xử lý.
6. Dịch vụ xử lý trả kết quả tra cứu cho API.
7. API trả bảng dữ liệu về giao diện tra cứu và xuất dữ liệu.
8. Giao diện tra cứu và xuất dữ liệu hiển thị kết quả cho người dùng.
9. Người dùng chọn Xuất Excel trên giao diện tra cứu và xuất dữ liệu.
10. Giao diện tra cứu và xuất dữ liệu gửi yêu cầu xuất theo bộ lọc đến API.
11. API yêu cầu dịch vụ xử lý kiểm tra và tạo yêu cầu xuất.
12. Dịch vụ xử lý yêu cầu kho dữ liệu lưu ExportJob ở trạng thái PENDING.
13. Kho dữ liệu trả mã công việc cho dịch vụ xử lý.
14. Dịch vụ xử lý giao việc tạo tệp cho tác vụ ExportGenerationService chạy trong nền.
15. Nếu hàng đợi đầy, dịch vụ xử lý yêu cầu kho dữ liệu xóa yêu cầu vừa tạo.
16. Dịch vụ xử lý trả lỗi không tiếp nhận công việc cho API.
17. API trả thông báo thử lại về giao diện tra cứu và xuất dữ liệu.
18. Nếu công việc được tiếp nhận, dịch vụ xử lý trả mã công việc và trạng thái ban đầu cho API.
19. API trả thông tin theo dõi yêu cầu xuất về giao diện tra cứu và xuất dữ liệu.
20. Trong quá trình sinh tệp nền, tác vụ ExportGenerationService yêu cầu kho dữ liệu cập nhật trạng thái RUNNING và đọc dữ liệu.
21. Kho dữ liệu trả dữ liệu xuất cho tác vụ ExportGenerationService.
22. Tác vụ ExportGenerationService yêu cầu kho tệp tạo tệp Excel.
23. Nếu tạo tệp thành công, kho tệp trả đường dẫn và thông tin tệp cho tác vụ ExportGenerationService.
24. Tác vụ ExportGenerationService yêu cầu kho dữ liệu cập nhật trạng thái COMPLETED, số dòng và thời hạn.
25. Nếu tạo tệp thất bại, tác vụ ExportGenerationService yêu cầu kho dữ liệu cập nhật trạng thái FAILED và lý do.
26. Song song với việc sinh tệp, giao diện tra cứu và xuất dữ liệu lặp lại yêu cầu lấy trạng thái xuất gửi đến API trong khi chờ công việc kết thúc.
27. API yêu cầu dịch vụ xử lý đọc công việc mà người dùng được phép truy cập.
28. Dịch vụ xử lý yêu cầu kho dữ liệu đọc ExportJob.
29. Kho dữ liệu trả thông tin công việc cho dịch vụ xử lý.
30. Dịch vụ xử lý trả trạng thái hiện tại cho API.
31. API trả tiến độ hoặc kết quả về giao diện tra cứu và xuất dữ liệu.
32. Khi tệp đã hoàn tất và muốn tải xuống, người dùng chọn tải tệp trên giao diện tra cứu và xuất dữ liệu.
33. Giao diện tra cứu và xuất dữ liệu gửi yêu cầu tải theo mã công việc đến API.
34. API yêu cầu dịch vụ xử lý kiểm tra quyền, trạng thái COMPLETED và sự tồn tại của tệp.
35. Dịch vụ xử lý yêu cầu kho tệp đọc tệp của công việc đã hoàn tất.
36. Kho tệp trả nội dung Excel hoặc lỗi tệp cho dịch vụ xử lý.
37. Dịch vụ xử lý trả tệp tải xuống hoặc lý do từ chối cho API.
38. API trả kết quả tải tệp về giao diện tra cứu và xuất dữ liệu.
39. Giao diện tra cứu và xuất dữ liệu cho người dùng lưu tệp Excel hoặc hiển thị lỗi.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện tra cứu và xuất dữ liệu trên web
    participant C as «control» API dữ liệu và xuất tệp
    participant S as «control» Dịch vụ tra cứu / ExportService
    participant D as Repository / weather_db (Lifeline gộp)
    participant W as «control» ExportGenerationService
    participant F as Kho tệp Excel (Lifeline kho tệp)
    U->>UI: Chọn bộ lọc và Áp dụng
    UI->>C: Tra cứu dữ liệu kèm JWT
    C->>S: Kiểm tra quyền và bộ lọc
    S->>D: Truy vấn dữ liệu có phân trang
    D-->>S: Các bản ghi và tổng số
    S-->>C: Kết quả tra cứu
    C-->>UI: Bảng dữ liệu
    UI-->>U: Hiển thị kết quả
    U->>UI: Chọn Xuất Excel
    UI->>C: Gửi yêu cầu xuất theo bộ lọc
    C->>S: Kiểm tra và tạo yêu cầu xuất
    S->>D: Lưu ExportJob PENDING
    D-->>S: Mã công việc
    S-)W: Giao tạo tệp trong nền
    alt Hàng đợi đầy
        S->>D: Xóa yêu cầu vừa tạo
        S-->>C: Lỗi không tiếp nhận công việc
        C-->>UI: Thông báo thử lại
    else Tiếp nhận công việc
        S-->>C: Mã công việc và trạng thái ban đầu
        C-->>UI: Theo dõi yêu cầu xuất
        par Sinh tệp trong nền
            W->>D: Cập nhật RUNNING và đọc dữ liệu
            D-->>W: Dữ liệu xuất
            W->>F: Tạo tệp Excel
            alt Tạo tệp thành công
                F-->>W: Đường dẫn và thông tin tệp
                W->>D: Cập nhật COMPLETED, số dòng và thời hạn
            else Tạo tệp thất bại
                W->>D: Cập nhật FAILED và lý do
            end
        and Theo dõi trạng thái công việc
            loop Trong khi chờ công việc kết thúc
                UI->>C: Lấy trạng thái yêu cầu xuất
                C->>S: Đọc công việc được phép truy cập
                S->>D: Đọc ExportJob
                D-->>S: Thông tin công việc
                S-->>C: Trạng thái hiện tại
                C-->>UI: Tiến độ hoặc kết quả
            end
        end
        opt Tệp hoàn tất và người dùng chọn Tải xuống
            U->>UI: Tải tệp
            UI->>C: Yêu cầu tải theo mã công việc
            C->>S: Kiểm tra quyền, trạng thái COMPLETED và tệp
            S->>F: Đọc tệp của công việc đã hoàn tất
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
participant "«control»\nAPI dữ liệu và xuất tệp" as C
participant "«control»\nDịch vụ tra cứu /\nExportService" as S
participant "Repository / weather_db\n(Lifeline gộp)" as D
participant "«control»\nExportGenerationService" as W
participant "Kho tệp Excel (Lifeline kho\ntệp)" as F
U -> UI : Chọn bộ lọc và Áp dụng
UI -> C : Tra cứu dữ liệu kèm JWT
C -> S : Kiểm tra quyền và bộ lọc
S -> D : Truy vấn dữ liệu có phân trang
activate D
D --> S : Các bản ghi và tổng số
deactivate D
S --> C : Kết quả tra cứu
C --> UI : Bảng dữ liệu
UI --> U : Hiển thị kết quả
U -> UI : Chọn Xuất Excel
UI -> C : Gửi yêu cầu xuất theo bộ lọc
C -> S : Kiểm tra và tạo yêu cầu xuất
S -> D : Lưu ExportJob PENDING
activate D
D --> S : Mã công việc
deactivate D
S ->> W : Giao tạo tệp trong nền
alt Hàng đợi đầy
    S -> D : Xóa yêu cầu vừa tạo
    S --> C : Lỗi không tiếp nhận công việc
    C --> UI : Thông báo thử lại
else Tiếp nhận công việc
    S --> C : Mã công việc và trạng thái ban đầu
    C --> UI : Theo dõi yêu cầu xuất
    par Sinh tệp trong nền
        W -> D : Cập nhật RUNNING và đọc dữ liệu
        activate D
        D --> W : Dữ liệu xuất
        deactivate D
        W -> F : Tạo tệp Excel
        alt Tạo tệp thành công
            F --> W : Đường dẫn và thông tin tệp
            W -> D : Cập nhật COMPLETED, số dòng và thời hạn
        else Tạo tệp thất bại
            W -> D : Cập nhật FAILED và lý do
        end
    else Theo dõi trạng thái công việc
        loop Trong khi chờ công việc kết thúc
            UI -> C : Lấy trạng thái yêu cầu xuất
            C -> S : Đọc công việc được phép truy cập
            S -> D : Đọc ExportJob
            activate D
            D --> S : Thông tin công việc
            deactivate D
            S --> C : Trạng thái hiện tại
            C --> UI : Tiến độ hoặc kết quả
        end
    end
    opt Tệp hoàn tất và người dùng chọn Tải xuống
        U -> UI : Tải tệp
        UI -> C : Yêu cầu tải theo mã công việc
        C -> S : Kiểm tra quyền, trạng thái COMPLETED và tệp
        S -> F : Đọc tệp của công việc đã hoàn tất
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
2. Giao diện Dữ liệu & AI trên app yêu cầu bộ xử lý dữ liệu trên app kiểm tra quyền, tra cứu khi được phép.
3. Bộ xử lý dữ liệu trên app yêu cầu API dữ liệu và xuất tệp lấy lượt thu thập hoặc thực đo theo bộ lọc và trang.
4. API dữ liệu và xuất tệp yêu cầu dịch vụ tra cứu và xuất tệp kiểm tra quyền và điều kiện tra cứu.
5. Dịch vụ tra cứu và xuất tệp yêu cầu kho dữ liệu đọc dữ liệu phù hợp.
6. Dịch vụ tra cứu và xuất tệp trả dữ liệu hoặc lỗi cho API dữ liệu và xuất tệp.
7. API dữ liệu và xuất tệp trả kết quả cho bộ xử lý dữ liệu trên app.
8. Bộ xử lý dữ liệu trên app trả danh sách / biểu đồ, trạng thái trống hoặc lỗi cho giao diện Dữ liệu & AI trên app.
9. Người dùng chọn Xuất Excel khi có dữ liệu trên giao diện Dữ liệu & AI trên app.
10. Giao diện Dữ liệu & AI trên app yêu cầu bộ xử lý dữ liệu trên app tạo yêu cầu xuất theo bộ lọc.
11. Bộ xử lý dữ liệu trên app gửi yêu cầu POST /data/exports đến API dữ liệu và xuất tệp.
12. API dữ liệu và xuất tệp yêu cầu dịch vụ tra cứu và xuất tệp kiểm tra và tạo công việc xuất.
13. Dịch vụ tra cứu và xuất tệp yêu cầu kho dữ liệu ghi công việc PENDING nếu yêu cầu hợp lệ.
14. Nếu đã tạo công việc, dịch vụ tra cứu và xuất tệp giao nhiệm vụ sinh Excel trong nền cho tác vụ tạo tệp Excel.
15. Nếu hàng đợi từ chối sau khi tạo công việc, dịch vụ tra cứu và xuất tệp yêu cầu kho dữ liệu xóa công việc vừa tạo.
16. Nếu không tiếp nhận công việc, dịch vụ tra cứu và xuất tệp trả lỗi không tiếp nhận cho API dữ liệu và xuất tệp.
17. API dữ liệu và xuất tệp trả lý do từ chối cho bộ xử lý dữ liệu trên app.
18. Bộ xử lý dữ liệu trên app trả phản hồi để giao diện Dữ liệu & AI trên app thông báo lỗi.
19. Nếu công việc được tiếp nhận, dịch vụ tra cứu và xuất tệp trả công việc đã tiếp nhận cho API dữ liệu và xuất tệp.
20. API dữ liệu và xuất tệp trả kết quả cho bộ xử lý dữ liệu trên app.
21. Bộ xử lý dữ liệu trên app trả phản hồi để giao diện Dữ liệu & AI trên app chuyển sang Xuất file.
22. Trong luồng backend tạo tệp chạy song song, tác vụ tạo tệp Excel yêu cầu kho dữ liệu đọc dữ liệu và cập nhật RUNNING.
23. Tác vụ tạo tệp Excel yêu cầu kho tệp Excel trên backend ghi tệp Excel nếu sinh thành công.
24. Tác vụ tạo tệp Excel yêu cầu kho dữ liệu lưu trạng thái, đường dẫn và thời hạn hoặc lý do lỗi.
25. Khi có công việc PENDING / RUNNING trong danh sách, bộ xử lý dữ liệu trên app yêu cầu API dữ liệu và xuất tệp lấy danh sách yêu cầu xuất.
26. API dữ liệu và xuất tệp yêu cầu dịch vụ tra cứu và xuất tệp tra cứu theo quyền người dùng.
27. Dịch vụ tra cứu và xuất tệp yêu cầu kho dữ liệu đọc công việc.
28. Dịch vụ tra cứu và xuất tệp trả danh sách và trạng thái cho API dữ liệu và xuất tệp.
29. API dữ liệu và xuất tệp trả kết quả cho bộ xử lý dữ liệu trên app.
30. Bộ xử lý dữ liệu trên app trả phản hồi để giao diện Dữ liệu & AI trên app cập nhật trạng thái.
31. Nếu người dùng tải tệp của công việc đã hoàn tất, người dùng chọn tải tệp trên giao diện Dữ liệu & AI trên app.
32. Giao diện Dữ liệu & AI trên app yêu cầu bộ xử lý dữ liệu trên app tải công việc đã chọn.
33. Bộ xử lý dữ liệu trên app gửi yêu cầu GET /data/exports theo mã /download đến API dữ liệu và xuất tệp.
34. API dữ liệu và xuất tệp yêu cầu dịch vụ tra cứu và xuất tệp kiểm tra quyền, trạng thái COMPLETED và sự tồn tại của tệp.
35. Dịch vụ tra cứu và xuất tệp yêu cầu kho tệp Excel trên backend đọc nội dung tệp của công việc đã hoàn tất.
36. Kho tệp Excel trên backend trả nội dung Excel hoặc lỗi cho dịch vụ tra cứu và xuất tệp.
37. Dịch vụ tra cứu và xuất tệp trả tệp hoặc lỗi cho API dữ liệu và xuất tệp.
38. API dữ liệu và xuất tệp trả kết quả tải cho bộ xử lý dữ liệu trên app.
39. Nếu có nội dung tệp, bộ xử lý dữ liệu trên app yêu cầu kho lưu trữ tệp trên thiết bị ghi nội dung Excel vào thư mục tạm.
40. Bộ xử lý dữ liệu trên app yêu cầu bảng chia sẻ của thiết bị mở chia sẻ với tệp vừa tải.
41. Bảng chia sẻ của thiết bị chọn nơi lưu / ứng dụng nhận hoặc đóng.
42. Nếu không tải được, bộ xử lý dữ liệu trên app trả phản hồi để giao diện Dữ liệu & AI trên app báo lỗi và tải lại danh sách công việc.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền dữ liệu trên app
    participant UI as «boundary» Dữ liệu & AI / Xuất file
    participant M as «control» Trạng thái thẻ / DataAiService
    participant C as «control» API dữ liệu / ExportController
    participant S as «control» Dịch vụ tra cứu / ExportService
    participant D as Repository / weather_db
    participant W as «control» ExportGenerationService
    participant F as Kho Excel trên backend
    participant L as Thư mục tạm trên thiết bị
    participant H as «boundary» Bảng chia sẻ hệ điều hành
    U->>UI: Mở Dữ liệu và đặt bộ lọc
    UI->>M: Kiểm tra quyền, tra cứu khi được phép
    Note over UI,M: Thiếu quyền thì thông báo và không mở dữ liệu
    M->>C: Lấy lượt thu thập hoặc thực đo theo bộ lọc và trang
    C->>S: Kiểm tra quyền và điều kiện tra cứu
    S->>D: Đọc dữ liệu phù hợp
    S-->>C: Dữ liệu hoặc lỗi
    C-->>M: Kết quả
    M-->>UI: Danh sách / biểu đồ, trạng thái trống hoặc lỗi
    U->>UI: Chọn Xuất Excel khi có dữ liệu
    UI->>M: Tạo yêu cầu xuất theo bộ lọc
    M->>C: POST /data/exports
    C->>S: Kiểm tra và tạo công việc xuất
    S->>D: Ghi công việc PENDING nếu yêu cầu hợp lệ
    opt Đã tạo công việc
        S-)W: Giao sinh Excel trong nền
    end
    alt Không tiếp nhận công việc
        opt Hàng đợi từ chối sau khi tạo công việc
            S->>D: Xóa công việc vừa tạo
        end
        S-->>C: Lỗi không tiếp nhận
        C-->>M: Lý do từ chối
        M-->>UI: Thông báo lỗi
    else Công việc được tiếp nhận
        S-->>C: Công việc đã tiếp nhận
        C-->>M: Kết quả
        M-->>UI: Chuyển sang Xuất file
        par Backend tạo tệp
            W->>D: Đọc dữ liệu và cập nhật RUNNING
            W->>F: Ghi tệp Excel nếu sinh thành công
            W->>D: Lưu trạng thái, đường dẫn và thời hạn hoặc lý do lỗi
        and App theo dõi
            loop Có công việc PENDING / RUNNING trong danh sách
                M->>C: Lấy danh sách yêu cầu xuất
                C->>S: Tra cứu theo quyền người dùng
                S->>D: Đọc công việc
                S-->>C: Danh sách và trạng thái
                C-->>M: Kết quả
                M-->>UI: Cập nhật trạng thái
            end
        end
        opt Người dùng tải tệp của công việc đã hoàn tất
            U->>UI: Chọn tải tệp
            UI->>M: Tải công việc đã chọn
            M->>C: GET /data/exports theo mã /download
            C->>S: Kiểm tra quyền, trạng thái COMPLETED và tệp
            S->>F: Đọc nội dung tệp của công việc đã hoàn tất
            F-->>S: Nội dung Excel hoặc lỗi
            S-->>C: Tệp hoặc lỗi
            C-->>M: Kết quả tải
            alt Có nội dung tệp
                M->>L: Ghi vào thư mục tạm
                M->>H: Mở chia sẻ với tệp vừa tải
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
participant "«control»\nAPI dữ liệu /\nExportController" as C
participant "«control»\nDịch vụ tra cứu /\nExportService" as S
participant "Repository / weather_db" as D
participant "«control»\nExportGenerationService" as W
participant "Kho Excel trên backend" as F
participant "Thư mục tạm trên thiết bị" as L
participant "«boundary»\nBảng chia sẻ hệ điều hành" as H
U -> UI : Mở Dữ liệu và đặt bộ lọc
UI -> M : Kiểm tra quyền, tra cứu khi được phép
note over UI,M : Thiếu quyền thì thông báo và không mở dữ liệu
M -> C : Lấy lượt thu thập hoặc thực đo theo bộ lọc\nvà trang
C -> S : Kiểm tra quyền và điều kiện tra cứu
S -> D : Đọc dữ liệu phù hợp
S --> C : Dữ liệu hoặc lỗi
C --> M : Kết quả
M --> UI : Danh sách / biểu đồ, trạng thái trống hoặc\nlỗi
U -> UI : Chọn Xuất Excel khi có dữ liệu
UI -> M : Tạo yêu cầu xuất theo bộ lọc
M -> C : POST /data/exports
C -> S : Kiểm tra và tạo công việc xuất
S -> D : Ghi công việc PENDING nếu yêu cầu hợp lệ
opt Đã tạo công việc
    S ->> W : Giao sinh Excel trong nền
end
alt Không tiếp nhận công việc
    opt Hàng đợi từ chối sau khi tạo công việc
        S -> D : Xóa công việc vừa tạo
    end
    S --> C : Lỗi không tiếp nhận
    C --> M : Lý do từ chối
    M --> UI : Thông báo lỗi
else Công việc được tiếp nhận
    S --> C : Công việc đã tiếp nhận
    C --> M : Kết quả
    M --> UI : Chuyển sang Xuất file
    par Backend tạo tệp
        W -> D : Đọc dữ liệu và cập nhật RUNNING
        W -> F : Ghi tệp Excel nếu sinh thành công
        W -> D : Lưu trạng thái, đường dẫn và thời hạn hoặc\nlý do lỗi
    else App theo dõi
        loop Có công việc PENDING / RUNNING trong danh sách
            M -> C : Lấy danh sách yêu cầu xuất
            C -> S : Tra cứu theo quyền người dùng
            S -> D : Đọc công việc
            S --> C : Danh sách và trạng thái
            C --> M : Kết quả
            M --> UI : Cập nhật trạng thái
        end
    end
    opt Người dùng tải tệp của công việc đã hoàn tất
        U -> UI : Chọn tải tệp
        UI -> M : Tải công việc đã chọn
        M -> C : GET /data/exports theo mã /download
        C -> S : Kiểm tra quyền, trạng thái COMPLETED và tệp
        S -> F : Đọc nội dung tệp của công việc đã hoàn tất
        activate F
        F --> S : Nội dung Excel hoặc lỗi
        deactivate F
        S --> C : Tệp hoặc lỗi
        C --> M : Kết quả tải
        alt Có nội dung tệp
            M -> L : Ghi vào thư mục tạm
            M -> H : Mở chia sẻ với tệp vừa tải
            H --> U : Chọn nơi lưu / ứng dụng nhận hoặc đóng
        else Không tải được
            M --> UI : Báo lỗi và tải lại danh sách công việc
        end
    end
end
@enduml
```

**Kết quả trên app:** Kho tệp backend chứa Excel đã sinh; thư mục tạm của app chứa bản tải về. Bảng chia sẻ là bước riêng và không bảo đảm người dùng đã lưu ra nơi khác.

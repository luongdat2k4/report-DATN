### 4.7. Module xem kết quả và đánh giá sai số của mô phỏng

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.7 cùng biểu đồ hoạt động tại mục 3.7. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.7.

**Phạm vi đối chiếu với use case:** Hình mô tả xem kết quả phiên và yêu cầu tính đánh giá tại mục 2.7. Quan trắc là điều kiện để tính đánh giá, không phải điều kiện để xem kết quả mô phỏng đã hoàn tất. Lưu ghi chú và đọc lại đánh giá có sẵn là các tương tác khác của cùng use case; giải thích qua trợ lý được liên hệ với mục 4.13.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện kết quả và đánh giá mô phỏng: bộ chọn phiên và tỉnh, bản đồ, bảng, biểu đồ kết quả cùng đường nền; thao tác yêu cầu đánh giá và phần hiển thị sai số, mức độ phủ. |
| C | **Control** | Tầng API của `simulation-service` | `SessionController`: cung cấp thông tin phiên, kết quả và đánh giá. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `SessionService` và `EvaluationService`: kiểm tra truy cập, đọc kết quả, ghép quan trắc và tính đánh giá. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `SimulationSessionRepository` → `simulation_sessions`; `SimulationResultRepository` → `simulation_results`; `SimulationEvaluationRepository` → `simulation_evaluations`; `ObservedWeatherHistoryRepository` → `observed_weather_history`; `AdministrativeBoundaryRepository` → `administrative_boundaries`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Xem chuỗi kết quả theo tỉnh/giờ và tính đánh giá với quan trắc khi đã đủ dữ liệu. Có vai trò nghiên cứu hoặc quản trị; phiên thuộc người dùng hoặc được ADMIN truy cập. Giao diện chỉ mở phần kết quả khi phiên ở trạng thái COMPLETED. Dịch vụ đọc kết quả kiểm tra quyền truy cập; yêu cầu tính đánh giá kiểm tra thêm trạng thái hoàn tất và cần quan trắc phù hợp.

**Kịch bản trên web:**

Kịch bản bắt đầu khi giao diện đã xác định phiên ở trạng thái COMPLETED và mở phần kết quả. Điều kiện hiển thị này được xử lý ở giao diện; API đọc kết quả kiểm tra quyền truy cập phiên.

1. Người dùng chọn phiên và tỉnh cần xem trên giao diện kết quả và đánh giá mô phỏng.
2. Giao diện kết quả mô phỏng gọi hàm "`SessionController.regionSeries(user, id, regionCode)`" để lấy phiên và kết quả kèm JWT.
3. Bộ điều khiển gọi hàm "`SessionService.regionSeries(user, id, regionCode)`" để kiểm tra quyền truy cập phiên.
4. Dịch vụ xử lý gọi hàm "`SimulationSessionRepository.findById(id)`" để đọc thông tin phiên.
5. Kho dữ liệu trả thông tin phiên hoặc kết quả không tìm thấy cho dịch vụ xử lý.
6. Dịch vụ xử lý thực hiện lời gọi "`SecurityUtils.canAccess(user, runBy)`" để kiểm tra phiên và quyền người chạy hoặc ADMIN.
7. Nếu phiên không tồn tại hoặc người dùng không được truy cập, dịch vụ xử lý trả lỗi không tìm thấy hoặc lỗi quyền cho bộ điều khiển.
8. Bộ điều khiển chuyển thông tin phản hồi về giao diện kết quả và đánh giá mô phỏng.
9. Giao diện kết quả và đánh giá mô phỏng hiển thị trạng thái hoặc lý do cho người dùng.
10. Nếu phiên tồn tại và người dùng được phép truy cập, dịch vụ xử lý gọi hàm "`SimulationResultRepository.findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)`" để đọc kết quả theo tỉnh, giờ.
11. Kho dữ liệu trả giá trị mô phỏng và đường nền cho dịch vụ xử lý.
12. Dịch vụ xử lý trả kết quả và đường nền cho bộ điều khiển.
13. Bộ điều khiển trả dữ liệu hiển thị về giao diện kết quả và đánh giá mô phỏng.
14. Giao diện kết quả và đánh giá mô phỏng hiển thị bản đồ, bảng và biểu đồ cho người dùng.
15. Khi muốn tính đánh giá, người dùng chọn Đánh giá trên giao diện kết quả và đánh giá mô phỏng.
16. Giao diện kết quả mô phỏng gọi hàm "`SessionController.evaluate(user, id)`" để yêu cầu đánh giá phiên.
17. Bộ điều khiển gọi hàm "`EvaluationService.evaluate(user, sessionId)`" để kiểm tra quyền, phiên COMPLETED và đối chiếu quan trắc.
18. Dịch vụ xử lý gọi các hàm "`SimulationResultRepository.findBySessionIdOrderByRegionCodeAscForecastHourAsc(...)`", "`ObservedWeatherHistoryRepository.findHourly(...)`" để đọc kết quả và quan trắc cho giờ đã qua.
19. Kho dữ liệu trả các chuỗi dữ liệu liên quan cho dịch vụ xử lý.
20. Nếu không đủ quan trắc phù hợp, dịch vụ xử lý thông báo chưa thể đánh giá cho bộ điều khiển.
21. Bộ điều khiển trả trạng thái thiếu dữ liệu về giao diện kết quả và đánh giá mô phỏng.
22. Giao diện kết quả và đánh giá mô phỏng giữ kết quả mô phỏng mà người dùng đang xem.
23. Nếu có các cặp dữ liệu hợp lệ, dịch vụ xử lý thực hiện lời gọi "`EvaluationServiceImpl.summarize(rows, hoursTotal, now)`" để ghép cặp, tính sai số và mức độ phủ.
24. Dịch vụ xử lý gọi các hàm "`SimulationEvaluationRepository.insert(rows)`", "`SimulationSessionRepository.saveEvaluation(...)`" để lưu đánh giá và thông tin tổng hợp.
25. Dịch vụ xử lý trả kết quả đánh giá cho bộ điều khiển.
26. Bộ điều khiển trả các chỉ số và mức độ phủ về giao diện kết quả và đánh giá mô phỏng.
27. Giao diện kết quả và đánh giá mô phỏng hiển thị đánh giá cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện kết quả và đánh giá mô phỏng trên web
    participant C as «control» SessionController
    participant S as «control» SessionService / EvaluationService
    participant D as Repository / weather_db (Lifeline gộp)
    U->>UI: Chọn phiên và tỉnh cần xem
    UI->>C: SessionController.regionSeries(user, id, regionCode)
    C->>S: SessionService.regionSeries(user, id, regionCode)
    S->>D: SimulationSessionRepository.findById(id)
    D-->>S: Thông tin phiên hoặc không tìm thấy
    S->>S: SecurityUtils.canAccess(user, runBy)
    alt Phiên không tồn tại hoặc người dùng không được truy cập
        S-->>C: Lỗi không tìm thấy hoặc lỗi quyền
        C-->>UI: Thông tin phản hồi
        UI-->>U: Hiển thị trạng thái hoặc lý do
    else Phiên tồn tại và người dùng được phép truy cập
        S->>D: SimulationResultRepository.findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)
        D-->>S: Giá trị mô phỏng và đường nền
        S-->>C: Kết quả và đường nền
        C-->>UI: Dữ liệu hiển thị
        UI-->>U: Bản đồ, bảng và biểu đồ
        opt Người dùng yêu cầu tính đánh giá
            U->>UI: Chọn Đánh giá
            UI->>C: SessionController.evaluate(user, id)
            C->>S: EvaluationService.evaluate(user, sessionId)
            S->>D: SimulationResultRepository.findBySessionIdOrderByRegionCodeAscForecastHourAsc(...)#59; ObservedWeatherHistoryRepository.findHourly(...)
            D-->>S: Các chuỗi dữ liệu liên quan
            alt Không đủ quan trắc phù hợp
                S-->>C: Thông báo chưa thể đánh giá
                C-->>UI: Trạng thái thiếu dữ liệu
                UI-->>U: Giữ kết quả mô phỏng đang xem
            else Có các cặp dữ liệu hợp lệ
                S->>S: EvaluationServiceImpl.summarize(rows, hoursTotal, now)
                S->>D: SimulationEvaluationRepository.insert(rows)#59; SimulationSessionRepository.saveEvaluation(...)
                S-->>C: Kết quả đánh giá
                C-->>UI: Các chỉ số và mức độ phủ
                UI-->>U: Hiển thị đánh giá
            end
        end
    end
```

**Hình 26a: Biểu đồ tuần tự module xem kết quả và đánh giá sai số của mô phỏng trên web**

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
participant "«boundary»\nGiao diện kết quả và đánh\ngiá mô phỏng trên web" as UI
participant "«control»\nSessionController" as C
participant "«control»\nSessionService /\nEvaluationService" as S
participant "Repository / weather_db\n(Lifeline gộp)" as D
U -> UI : Chọn phiên và tỉnh cần xem
UI -> C : SessionController.regionSeries(user, id, regionCode)
C -> S : SessionService.regionSeries(user, id, regionCode)
S -> D : SimulationSessionRepository.findById(id)
activate D
D --> S : Thông tin phiên hoặc không tìm thấy
deactivate D
activate S
S -> S : SecurityUtils.canAccess(user, runBy)
deactivate S
alt Phiên không tồn tại hoặc người dùng không được truy cập
    S --> C : Lỗi không tìm thấy hoặc lỗi quyền
    C --> UI : Thông tin phản hồi
    UI --> U : Hiển thị trạng thái hoặc lý do
else Phiên tồn tại và người dùng được phép truy cập
    S -> D : SimulationResultRepository.findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)
    activate D
    D --> S : Giá trị mô phỏng và đường nền
    deactivate D
    S --> C : Kết quả và đường nền
    C --> UI : Dữ liệu hiển thị
    UI --> U : Bản đồ, bảng và biểu đồ
    opt Người dùng yêu cầu tính đánh giá
        U -> UI : Chọn Đánh giá
        UI -> C : SessionController.evaluate(user, id)
        C -> S : EvaluationService.evaluate(user, sessionId)
        S -> D : SimulationResultRepository.findBySessionIdOrderByRegionCodeAscForecastHourAsc(...);\nObservedWeatherHistoryRepository.findHourly(...)
        activate D
        D --> S : Các chuỗi dữ liệu liên quan
        deactivate D
        alt Không đủ quan trắc phù hợp
            S --> C : Thông báo chưa thể đánh giá
            C --> UI : Trạng thái thiếu dữ liệu
            UI --> U : Giữ kết quả mô phỏng đang xem
        else Có các cặp dữ liệu hợp lệ
            activate S
            S -> S : EvaluationServiceImpl.summarize(rows, hoursTotal, now)
            deactivate S
            S -> D : SimulationEvaluationRepository.insert(rows);\nSimulationSessionRepository.saveEvaluation(...)
            S --> C : Kết quả đánh giá
            C --> UI : Các chỉ số và mức độ phủ
            UI --> U : Hiển thị đánh giá
        end
    end
end
@enduml
```

**Kết quả:** Dữ liệu mô phỏng, đường nền và đánh giá quan trắc được phân biệt; chỉ dữ liệu ghép cặp hợp lệ tham gia đánh giá.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `MapDetailSheetWidget`, thanh thời gian mô phỏng và lớp màu bản đồ: Kết quả mô phỏng trực tiếp trên Bản đồ. |
| M | **Control** | Xử lý và giao tiếp API phía app | `MapSimulationMixin`, `WeatherMapService`. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | API simulation-service | SessionController: đọc chuỗi kết quả theo phiên và tỉnh. |
| S | **Control** | Nghiệp vụ simulation-service | SessionService: kiểm tra quyền truy cập và cung cấp chuỗi kết quả. |
| D | **Lifeline thường** | Repository và MongoDB weather_db | SimulationSessionRepository và SimulationResultRepository; dữ liệu nền đi cùng kết quả phiên. |

**Mục tiêu và điều kiện trên app:** Phiên app đang theo dõi đã hoàn tất. Tài khoản được phép đọc phiên và chuỗi kết quả của tỉnh đang mô phỏng.

**Kịch bản trên app:**

1. Bộ xử lý kết quả mô phỏng trên app thực hiện lời gọi "`MapSimulationMixin._loadResult(token, session)`" để nhận phiên COMPLETED đang theo dõi.
2. Bộ xử lý kết quả mô phỏng trên app gọi hàm "`SessionController.regionSeries(user, id, regionCode)`" để lấy chuỗi kết quả của phiên và tỉnh.
3. Bộ điều khiển gọi hàm "`SessionService.regionSeries(user, id, regionCode)`" để kiểm tra truy cập và lấy chuỗi.
4. Dịch vụ xử lý gọi hàm "`SimulationSessionRepository.findById(id)`" để đọc thông tin phiên.
5. Kho dữ liệu trả thông tin phiên hoặc kết quả không tìm thấy cho dịch vụ "`SessionService`".
6. Dịch vụ xử lý thực hiện các lời gọi "`SecurityUtils.canAccess(user, runBy)`", "`session.getRegionCodes().contains(regionCode)`" để kiểm tra phiên, quyền truy cập và tỉnh được yêu cầu.
7. Nếu phiên tồn tại, dịch vụ xử lý gọi hàm "`SimulationResultRepository.findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)`" để đọc kết quả theo tỉnh.
8. Kho dữ liệu trả kết quả và dữ liệu nền cho dịch vụ "`SessionService`".
9. Dịch vụ "`SessionService`" trả chuỗi hoặc lỗi cho bộ điều khiển "`SessionController`".
10. Bộ điều khiển "`SessionController`" trả kết quả cho bộ xử lý kết quả trên app.
11. Nếu tải lỗi hoặc chuỗi rỗng, bộ xử lý kết quả trên app trả phản hồi để giao diện kết quả mô phỏng trên app thông báo chưa lấy được kết quả.
12. Nếu có chuỗi, bộ xử lý kết quả mô phỏng trên app thực hiện phép gán "`simSeries = series`", "`simHourIndex = 0`", "`simPlaying = false`" để lưu chuỗi, chọn giờ đầu, dừng tự phát.
13. Bộ xử lý kết quả trên app trả chỉ số, chênh lệch với nền và màu tỉnh cho giao diện kết quả mô phỏng trên app.
14. Khi người dùng còn xem kết quả, người dùng đổi giờ / lớp hoặc phát / dừng trên giao diện kết quả mô phỏng trên app.
15. Giao diện kết quả mô phỏng trên app gọi các hàm "`MapSimulationMixin.seekSimulationHour(index)`" hoặc "`MapSimulationMixin.toggleSimulationPlay()`" để thay lựa chọn hiển thị.
16. Bộ xử lý kết quả mô phỏng trên app thực hiện lời gọi "`SimulationMetrics.byLayerField(field)`" để lấy giờ và chỉ số trong chuỗi đã tải.
17. Nếu chỉ số có trong kết quả, bộ xử lý kết quả trên app trả phản hồi để giao diện kết quả mô phỏng trên app cập nhật bảng và màu tỉnh.
18. Nếu chỉ số không có, bộ xử lý kết quả trên app trả ghi chú chưa có số liệu mô phỏng cho lớp này cho giao diện kết quả mô phỏng trên app.
19. Nếu có chuỗi, người dùng chọn Dừng mô phỏng trên giao diện kết quả mô phỏng trên app.
20. Giao diện kết quả mô phỏng trên app gọi hàm "`MapSimulationMixin.cancelSimulation()`" để bỏ trạng thái xem kết quả và dừng phát.
21. Bộ xử lý kết quả trên app trả phản hồi để giao diện kết quả mô phỏng trên app khôi phục bản đồ thời tiết.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Kết quả trên Bản đồ
    participant M as «control» MapSimulationMixin / WeatherMapService
    participant C as «control» SessionController
    participant S as «control» SessionService
    participant D as Repository phiên / kết quả weather_db
    M->>M: MapSimulationMixin._loadResult(token, session)
    M->>C: SessionController.regionSeries(user, id, regionCode)
    C->>S: SessionService.regionSeries(user, id, regionCode)
    S->>D: SimulationSessionRepository.findById(id)
    D-->>S: Thông tin phiên hoặc không tìm thấy
    S->>S: SecurityUtils.canAccess(user, runBy)#59; session.getRegionCodes().contains(regionCode)
    opt Phiên tồn tại, người dùng được truy cập và tỉnh thuộc phiên
        S->>D: SimulationResultRepository.findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)
        D-->>S: Kết quả và dữ liệu nền
    end
    S-->>C: Chuỗi hoặc lỗi
    C-->>M: Kết quả
    alt Tải lỗi hoặc chuỗi rỗng
        M-->>UI: Thông báo chưa lấy được kết quả
    else Có chuỗi
        M->>M: simSeries = series#59; simHourIndex = 0#59; simPlaying = false
        M-->>UI: Chỉ số, chênh lệch với nền và màu tỉnh
        loop Khi người dùng còn xem kết quả
            U->>UI: Đổi giờ / lớp hoặc phát / dừng
            UI->>M: MapSimulationMixin.seekSimulationHour(index) / MapSimulationMixin.toggleSimulationPlay()
            M->>M: SimulationMetrics.byLayerField(field)
            alt Chỉ số có trong kết quả
                M-->>UI: Cập nhật bảng và màu tỉnh
            else Chỉ số không có
                M-->>UI: Ghi chú chưa có số liệu mô phỏng cho lớp này
            end
        end
        U->>UI: Chọn Dừng mô phỏng
        UI->>M: MapSimulationMixin.cancelSimulation()
        M-->>UI: Khôi phục bản đồ thời tiết
    end
```

**Hình 26b: Biểu đồ tuần tự xem kết quả và đánh giá sai số của mô phỏng trên ứng dụng di động**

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
actor "Người dùng trên app" as U
participant "«boundary»\nKết quả trên Bản đồ" as UI
participant "«control»\nMapSimulationMixin /\nWeatherMapService" as M
participant "«control»\nSessionController" as C
participant "«control»\nSessionService" as S
participant "Repository phiên / kết quả\nweather_db" as D
activate M
M -> M : MapSimulationMixin._loadResult(token, session)
deactivate M
M -> C : SessionController.regionSeries(user, id, regionCode)
C -> S : SessionService.regionSeries(user, id, regionCode)
S -> D : SimulationSessionRepository.findById(id)
activate D
D --> S : Thông tin phiên hoặc không tìm thấy
deactivate D
activate S
S -> S : SecurityUtils.canAccess(user, runBy);\nsession.getRegionCodes().contains(regionCode)
deactivate S
opt Phiên tồn tại, người dùng được truy cập và tỉnh thuộc phiên
    S -> D : SimulationResultRepository.findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)
    activate D
    D --> S : Kết quả và dữ liệu nền
    deactivate D
end
S --> C : Chuỗi hoặc lỗi
C --> M : Kết quả
alt Tải lỗi hoặc chuỗi rỗng
    M --> UI : Thông báo chưa lấy được kết quả
else Có chuỗi
    activate M
    M -> M : simSeries = series;\nsimHourIndex = 0;\nsimPlaying = false
    deactivate M
    M --> UI : Chỉ số, chênh lệch với nền và màu tỉnh
    loop Khi người dùng còn xem kết quả
        U -> UI : Đổi giờ / lớp hoặc phát / dừng
        UI -> M : MapSimulationMixin.seekSimulationHour(index) /\nMapSimulationMixin.toggleSimulationPlay()
        activate M
        M -> M : SimulationMetrics.byLayerField(field)
        deactivate M
        alt Chỉ số có trong kết quả
            M --> UI : Cập nhật bảng và màu tỉnh
        else Chỉ số không có
            M --> UI : Ghi chú chưa có số liệu mô phỏng cho lớp\nnày
        end
    end
    U -> UI : Chọn Dừng mô phỏng
    UI -> M : MapSimulationMixin.cancelSimulation()
    activate M
    M --> UI : Khôi phục bản đồ thời tiết
    deactivate M
end
@enduml
```

**Kết quả trên app:** Thao tác đổi giờ/lớp dùng chuỗi kết quả đã tải. App chưa gọi nghiệp vụ đánh giá sai số với quan trắc trong luồng này; không nhầm so với nền thành đánh giá thực đo.

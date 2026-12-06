### 4.7. Module xem kết quả và đánh giá sai số của mô phỏng

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Mỗi hình dưới đây chọn một kịch bản chính thành công và trình bày thứ tự gọi hàm đến khi nhận được kết quả. Các điều kiện về dữ liệu, quyền truy cập và dịch vụ được xác định trước trong phần mục tiêu và điều kiện. Các hình dùng hậu tố a cho web và b cho app, đối chiếu chức năng tại mục 2.7 và biểu đồ hoạt động tại mục 3.7.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.7.

**Phạm vi biểu đồ:** Người dùng xem kết quả của một phiên mô phỏng đã hoàn tất và tính đánh giá sai số với quan trắc.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện kết quả và đánh giá mô phỏng trên web: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| C | **Control** | Tầng API của `simulation-service` | `SessionController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `SessionService / EvaluationService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `SimulationSessionRepository`, `SimulationResultRepository`, `ObservedWeatherHistoryRepository`, `SimulationEvaluationRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Người dùng xem kết quả của một phiên mô phỏng đã hoàn tất và tính đánh giá sai số với quan trắc. Người dùng được phép truy cập phiên COMPLETED; tỉnh thuộc phiên và có đủ các cặp dữ liệu mô phỏng, quan trắc hợp lệ để tính đánh giá.

**Kịch bản trên web:**

Kịch bản bắt đầu khi giao diện đã mở phần kết quả của một phiên COMPLETED và dữ liệu quan trắc phù hợp đã có để tính đánh giá.

1. Người dùng chọn phiên và tỉnh cần xem trên giao diện.
2. Giao diện gọi hàm "`SessionController.regionSeries(user, id, regionCode)`" để lấy phiên và kết quả kèm JWT.
3. Bộ điều khiển gọi hàm "`SessionService.regionSeries(user, id, regionCode)`" để kiểm tra quyền truy cập phiên.
4. Dịch vụ xử lý gọi hàm "`SimulationSessionRepository.findById(id)`" để đọc thông tin phiên.
5. Kho dữ liệu trả thông tin phiên COMPLETED cho dịch vụ xử lý.
6. Dịch vụ xử lý thực hiện lời gọi "`SecurityUtils.canAccess(user, runBy)`" để kiểm tra quyền truy cập của người dùng đối với phiên.
7. Dịch vụ xử lý gọi hàm "`SimulationResultRepository.findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)`" để đọc kết quả theo tỉnh, giờ.
8. Kho dữ liệu trả giá trị mô phỏng và đường nền cho dịch vụ xử lý.
9. Dịch vụ xử lý trả kết quả và đường nền cho bộ điều khiển.
10. Bộ điều khiển trả dữ liệu hiển thị cho giao diện.
11. Giao diện hiển thị bản đồ, bảng và biểu đồ cho người dùng.
12. Người dùng chọn Đánh giá trên giao diện.
13. Giao diện gọi hàm "`SessionController.evaluate(user, id)`" để yêu cầu đánh giá phiên.
14. Bộ điều khiển gọi hàm "`EvaluationService.evaluate(user, sessionId)`" để kiểm tra quyền, phiên COMPLETED và đối chiếu quan trắc.
15. Dịch vụ xử lý gọi các hàm "`SimulationResultRepository.findBySessionIdOrderByRegionCodeAscForecastHourAsc(...)`", "`ObservedWeatherHistoryRepository.findHourly(...)`" để đọc kết quả và quan trắc cho giờ đã qua.
16. Kho dữ liệu trả các chuỗi dữ liệu liên quan cho dịch vụ xử lý.
17. Dịch vụ xử lý thực hiện lời gọi "`EvaluationServiceImpl.summarize(rows, hoursTotal, now)`" để ghép cặp, tính sai số và mức độ phủ.
18. Dịch vụ xử lý gọi các hàm "`SimulationEvaluationRepository.insert(rows)`", "`SimulationSessionRepository.saveEvaluation(...)`" để lưu đánh giá và thông tin tổng hợp.
19. Dịch vụ xử lý trả kết quả đánh giá cho bộ điều khiển.
20. Bộ điều khiển trả các chỉ số và mức độ phủ cho giao diện.
21. Giao diện hiển thị đánh giá cho người dùng.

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
    D-->>S: Thông tin phiên COMPLETED
    S->>S: SecurityUtils.canAccess(user, runBy)
    S->>D: SimulationResultRepository.findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)
    D-->>S: Giá trị mô phỏng và đường nền
    S-->>C: Kết quả và đường nền
    C-->>UI: Dữ liệu hiển thị
    UI-->>U: Bản đồ, bảng và biểu đồ
    U->>UI: Chọn Đánh giá
    UI->>C: SessionController.evaluate(user, id)
    C->>S: EvaluationService.evaluate(user, sessionId)
    S->>D: SimulationResultRepository.findBySessionIdOrderByRegionCodeAscForecastHourAsc(...)#59; ObservedWeatherHistoryRepository.findHourly(...)
    D-->>S: Các chuỗi dữ liệu liên quan
    S->>S: EvaluationServiceImpl.summarize(rows, hoursTotal, now)
    S->>D: SimulationEvaluationRepository.insert(rows)#59; SimulationSessionRepository.saveEvaluation(...)
    S-->>C: Kết quả đánh giá
    C-->>UI: Các chỉ số và mức độ phủ
    UI-->>U: Hiển thị đánh giá
```

**Hình 26a: Biểu đồ tuần tự xem kết quả và tính đánh giá sai số trên web**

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
D --> S : Thông tin phiên COMPLETED
deactivate D
activate S
S -> S : SecurityUtils.canAccess(user, runBy)
deactivate S
S -> D : SimulationResultRepository.findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)
activate D
D --> S : Giá trị mô phỏng và đường nền
deactivate D
S --> C : Kết quả và đường nền
C --> UI : Dữ liệu hiển thị
UI --> U : Bản đồ, bảng và biểu đồ
U -> UI : Chọn Đánh giá
UI -> C : SessionController.evaluate(user, id)
C -> S : EvaluationService.evaluate(user, sessionId)
S -> D : SimulationResultRepository.findBySessionIdOrderByRegionCodeAscForecastHourAsc(...);\nObservedWeatherHistoryRepository.findHourly(...)
activate D
D --> S : Các chuỗi dữ liệu liên quan
deactivate D
activate S
S -> S : EvaluationServiceImpl.summarize(rows, hoursTotal, now)
deactivate S
S -> D : SimulationEvaluationRepository.insert(rows);\nSimulationSessionRepository.saveEvaluation(...)
S --> C : Kết quả đánh giá
C --> UI : Các chỉ số và mức độ phủ
UI --> U : Hiển thị đánh giá
@enduml
```

**Kết quả:** Giao diện hiển thị kết quả mô phỏng, đường nền, các chỉ số sai số và mức độ phủ của đánh giá.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | Kết quả trên Bản đồ: nhận thao tác và hiển thị kết quả của kịch bản chính. |
| M | **Control** | Xử lý và giao tiếp API phía app | `MapSimulationMixin / WeatherMapService`: kiểm tra dữ liệu, giữ trạng thái và gọi các hàm xử lý phía app. |
| C | **Control** | API simulation-service | `SessionController`: tiếp nhận lời gọi và chuyển yêu cầu đến dịch vụ xử lý. |
| S | **Control** | Nghiệp vụ simulation-service | `SessionService`: kiểm tra các điều kiện hợp lệ và điều phối nghiệp vụ của kịch bản. |
| D | **Lifeline thường** | Repository và MongoDB weather_db | `SimulationSessionRepository`, `SimulationResultRepository`; biểu diễn gộp các thao tác đọc, ghi của kịch bản. |

**Mục tiêu và điều kiện trên app:** App tải chuỗi kết quả của phiên vừa hoàn tất và hiển thị chỉ số mô phỏng trên bản đồ tại giờ đầu tiên. Phiên app đang theo dõi đã COMPLETED, người dùng được phép đọc phiên và tỉnh được yêu cầu có chuỗi kết quả đầy đủ.

**Kịch bản trên app:**

1. Bộ xử lý trên app thực hiện lời gọi "`MapSimulationMixin._loadResult(token, session)`" để nhận phiên COMPLETED đang theo dõi.
2. Bộ xử lý trên app gọi hàm "`SessionController.regionSeries(user, id, regionCode)`" để lấy chuỗi kết quả của phiên và tỉnh.
3. Bộ điều khiển gọi hàm "`SessionService.regionSeries(user, id, regionCode)`" để kiểm tra truy cập và lấy chuỗi.
4. Dịch vụ xử lý gọi hàm "`SimulationSessionRepository.findById(id)`" để đọc thông tin phiên.
5. Kho dữ liệu trả thông tin phiên COMPLETED cho dịch vụ xử lý.
6. Dịch vụ xử lý thực hiện các lời gọi "`SecurityUtils.canAccess(user, runBy)`", "`session.getRegionCodes().contains(regionCode)`" để kiểm tra phiên, quyền truy cập và tỉnh được yêu cầu.
7. Dịch vụ xử lý gọi hàm "`SimulationResultRepository.findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)`" để đọc kết quả theo tỉnh.
8. Kho dữ liệu trả kết quả và dữ liệu nền cho dịch vụ xử lý.
9. Dịch vụ xử lý trả chuỗi kết quả và dữ liệu nền cho bộ điều khiển.
10. Bộ điều khiển trả kết quả cho bộ xử lý trên app.
11. Bộ xử lý trên app thực hiện phép gán "`simSeries = series`", "`simHourIndex = 0`", "`simPlaying = false`" để lưu chuỗi, chọn giờ đầu, dừng tự phát.
12. Bộ xử lý trên app trả chỉ số, chênh lệch với nền và màu tỉnh cho giao diện.
13. Giao diện hiển thị kết quả mô phỏng trên bản đồ cho người dùng.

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
    D-->>S: Thông tin phiên COMPLETED
    S->>S: SecurityUtils.canAccess(user, runBy)#59; session.getRegionCodes().contains(regionCode)
    S->>D: SimulationResultRepository.findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)
    D-->>S: Kết quả và dữ liệu nền
    S-->>C: Chuỗi kết quả và dữ liệu nền
    C-->>M: Kết quả
    M->>M: simSeries = series#59; simHourIndex = 0#59; simPlaying = false
    M-->>UI: Chỉ số, chênh lệch với nền và màu tỉnh
    UI-->>U: Hiển thị kết quả mô phỏng trên bản đồ
```

**Hình 26b: Biểu đồ tuần tự xem kết quả mô phỏng trên bản đồ trên ứng dụng di động**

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
D --> S : Thông tin phiên COMPLETED
deactivate D
activate S
S -> S : SecurityUtils.canAccess(user, runBy);\nsession.getRegionCodes().contains(regionCode)
deactivate S
S -> D : SimulationResultRepository.findBySessionIdAndRegionCodeOrderByForecastHourAsc(...)
activate D
D --> S : Kết quả và dữ liệu nền
deactivate D
S --> C : Chuỗi kết quả và dữ liệu nền
C --> M : Kết quả
activate M
M -> M : simSeries = series;\nsimHourIndex = 0;\nsimPlaying = false
deactivate M
M --> UI : Chỉ số, chênh lệch với nền và màu tỉnh
UI --> U : Hiển thị kết quả mô phỏng trên bản đồ
@enduml
```

**Kết quả trên app:** App lưu chuỗi kết quả, chọn giờ đầu tiên và hiển thị chỉ số, chênh lệch với đường nền cùng màu của tỉnh trên bản đồ.

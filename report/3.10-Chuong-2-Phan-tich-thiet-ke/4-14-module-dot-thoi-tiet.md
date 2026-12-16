### 4.14. Module mô phỏng trên đợt thời tiết có thật

> **Phần trình bày rút gọn đề xuất:** Đưa biểu đồ tuần tự trên web vào báo cáo. Giao diện gửi yêu cầu mô phỏng đợt thời tiết; hệ thống tạo phiên, xử lý trong nền, sau đó giao diện theo dõi trạng thái và lấy kết quả cùng số tỉnh rét hại.
>
> **Phần đầy đủ:** Biểu đồ và mô tả hiện có được giữ bên dưới để đối chiếu khi dàn trang.


**Luồng trên web**

**Kịch bản chuẩn:** Người dùng có quyền chọn một đợt thời tiết và độ mạnh khối khí; mô hình và dữ liệu đợt sẵn sàng, phiên chạy thành công.

**Các đối tượng chính:** Giao diện web, WeatherEventController, WeatherEventService, SimulationExecutionService và SessionController. Yêu cầu từ giao diện được chuyển qua API Gateway.

1. Người dùng mở thẻ đợt thời tiết, chọn đợt và độ mạnh, sau đó bắt đầu mô phỏng.
2. Hệ thống tạo phiên, thực hiện mô phỏng trong nền và trả mã phiên cho giao diện.
3. Giao diện theo dõi trạng thái; khi phiên hoàn tất, giao diện lấy kết quả và số tỉnh rét hại để hiển thị.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện web
    participant EC as «control» WeatherEventController
    participant ES as «control» WeatherEventService
    participant EX as «control» SimulationExecutionService
    participant SC as «control» SessionController
    U->>UI: Mở thẻ đợt thời tiết
    UI->>EC: list()
    EC->>ES: list()
    ES-->>UI: Danh sách đợt
    U->>UI: Chọn đợt, độ mạnh và bắt đầu
    UI->>EC: run(user, eventId, request)
    EC->>ES: run(user, eventId, request)
    ES-)EX: execute(sessionId)
    ES-->>UI: Phiên QUEUED
    par Xử lý nền
        Note over EX: Chạy mô hình và lưu kết quả
    and Theo dõi phiên
        loop Đến khi phiên hoàn tất
            UI->>SC: get(user, sessionId)
            SC-->>UI: Trạng thái và tiến độ
        end
    end
    UI->>SC: resultsAt(user, sessionId, time)
    SC-->>UI: Kết quả theo giờ
    UI->>SC: severeCold(user, sessionId)
    SC-->>UI: Số tỉnh rét hại theo ngày
    UI-->>U: Hiển thị kết quả và đối chiếu
```

**Hình 2.58: Biểu đồ tuần tự mô phỏng trên đợt thời tiết có thật**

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
    ActorBackgroundColor #87CEEB
    ActorBorderColor #407B91
    ParticipantBackgroundColor #87CEEB
    ParticipantBorderColor #407B91
    ParticipantFontColor Black
    LifeLineBorderColor Black
    LifeLineBackgroundColor #E8F5FC
    GroupBackgroundColor White
    GroupBorderColor Black
    MessageAlign center
}
hide footbox
autonumber
actor "Người dùng" as U
boundary "Giao diện web" as UI
control "WeatherEventController" as EC
control "WeatherEventService" as ES
control "SimulationExecutionService" as EX
control "SessionController" as SC
U -> UI : Mở thẻ đợt thời tiết
UI -> EC : list()
EC -> ES : list()
ES --> UI : Danh sách đợt
U -> UI : Chọn đợt, độ mạnh và bắt đầu
UI -> EC : run(user, eventId, request)
EC -> ES : run(user, eventId, request)
ES ->> EX : execute(sessionId)
ES --> UI : Phiên QUEUED
par Xử lý nền
    note over EX : Chạy mô hình và lưu kết quả
else Theo dõi phiên
    loop Đến khi phiên hoàn tất
        UI -> SC : get(user, sessionId)
        SC --> UI : Trạng thái và tiến độ
    end
end
UI -> SC : resultsAt(user, sessionId, time)
SC --> UI : Kết quả theo giờ
UI -> SC : severeCold(user, sessionId)
SC --> UI : Số tỉnh rét hại theo ngày
UI --> U : Hiển thị kết quả và đối chiếu
@enduml
```

**Kết quả:** Phiên hoàn tất; người dùng xem bản đồ, kết quả đối chiếu và số tỉnh rét hại theo ngày.

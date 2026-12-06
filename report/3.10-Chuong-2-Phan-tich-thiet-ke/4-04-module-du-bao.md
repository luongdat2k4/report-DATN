### 4.4. Module xem dự báo thời tiết theo vị trí

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.4 cùng biểu đồ hoạt động tại mục 3.4. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.4.

**Phạm vi đối chiếu với use case:** Hình chi tiết hóa luồng dự báo theo giờ/ngày và hai lựa chọn thay thế tại mục 2.4: xem thời tiết đã qua, đối chiếu hôm qua. Tra cứu lịch sử là chức năng công khai; quyền nghiên cứu của mục 2.8 không áp dụng cho nhánh này. Chọn địa điểm yêu thích và xem chất lượng không khí được mô tả trong use case, không vẽ riêng ở hình này.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện dự báo và tra cứu thời tiết: bộ chọn vị trí, chế độ dự báo theo giờ/ngày, lịch sử hoặc đối chiếu hôm qua; hiển thị bảng, biểu đồ và thông tin dữ liệu còn thiếu. |
| C | **Control** | Tầng API của `service2` | `ForecastController`: tiếp nhận yêu cầu dự báo, lịch sử và đối chiếu. |
| S | **Control** | Tầng nghiệp vụ của `service2` | Nhóm `HourlyForecastService`, `DailyForecastService`, `WeatherHistoryService`, `CompareYesterdayService`; phối hợp `ForecastSnapshotService` để đọc dự báo đã lưu. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `service2` và MongoDB `weather_db` | `AdministrativeBoundaryRepository` → `administrative_boundaries`; `HourlyForecastRepository` → `hourly_forecasts`; `DailyForecastRepository` → `daily_forecasts`; `ObservedWeatherHistoryRepository` → `observed_weather_history`. Cache và cơ chế làm mới dự báo được lược giản ở mức kịch bản. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Tra cứu dự báo theo giờ/ngày hoặc dữ liệu thời tiết đã qua của một vị trí. Chức năng công khai; vị trí tồn tại. Tra cứu lịch sử cần khoảng ngày hợp lệ và có dữ liệu quan trắc tương ứng.

**Kịch bản trên web:**

1. Người dùng chọn vị trí và chế độ xem trên giao diện dự báo và tra cứu thời tiết.
2. Giao diện dự báo và tra cứu thời tiết gửi vị trí, chế độ và tham số thời gian đến ForecastController.
3. ForecastController yêu cầu dịch vụ xử lý tra cứu thông tin thời tiết.
4. Dịch vụ xử lý yêu cầu kho dữ liệu đọc thông tin vị trí.
5. Kho dữ liệu trả vị trí phù hợp cho dịch vụ xử lý.
6. Nếu vị trí hoặc khoảng thời gian không hợp lệ, dịch vụ xử lý trả lỗi kiểm tra đầu vào cho ForecastController.
7. ForecastController trả thông báo cần sửa về giao diện dự báo và tra cứu thời tiết.
8. Giao diện dự báo và tra cứu thời tiết cho phép người dùng chọn lại vị trí hoặc thời gian.
9. Nếu yêu cầu hợp lệ và người dùng xem dự báo theo giờ hoặc ngày, dịch vụ xử lý yêu cầu kho dữ liệu đọc dự báo theo vị trí và thời gian.
10. Nếu người dùng xem thời tiết đã qua, dịch vụ xử lý yêu cầu kho dữ liệu đọc quan trắc lịch sử theo khoảng ngày.
11. Nếu người dùng đối chiếu hôm qua, dịch vụ xử lý yêu cầu kho dữ liệu đọc dự báo lưu trữ và quan trắc tương ứng.
12. Kho dữ liệu trả các bản ghi phù hợp với chế độ đã chọn cho dịch vụ xử lý.
13. Dịch vụ xử lý tổng hợp và ánh xạ dữ liệu phản hồi.
14. Dịch vụ xử lý trả chuỗi chỉ số và thông tin thời gian cho ForecastController.
15. ForecastController trả kết quả tra cứu về giao diện dự báo và tra cứu thời tiết.
16. Giao diện dự báo và tra cứu thời tiết hiển thị biểu đồ, bảng và ghi chú phần dữ liệu còn thiếu cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện dự báo và tra cứu thời tiết trên web
    participant C as «control» ForecastController (service2)
    participant S as «control» Dịch vụ dự báo / lịch sử / đối chiếu
    participant D as Repository / weather_db (Lifeline gộp)
    U->>UI: Chọn vị trí và chế độ xem
    UI->>C: Gửi vị trí, chế độ và tham số thời gian
    C->>S: Tra cứu thông tin thời tiết
    S->>D: Đọc thông tin vị trí
    D-->>S: Vị trí phù hợp
    alt Vị trí hoặc khoảng thời gian không hợp lệ
        S-->>C: Lỗi kiểm tra đầu vào
        C-->>UI: Thông báo cần sửa
        UI-->>U: Cho chọn lại vị trí hoặc thời gian
    else Yêu cầu hợp lệ
        alt Xem dự báo theo giờ hoặc theo ngày
            S->>D: Đọc dự báo theo vị trí và thời gian
        else Xem thời tiết đã qua
            S->>D: Đọc quan trắc lịch sử theo khoảng ngày
        else Đối chiếu hôm qua
            S->>D: Đọc dự báo lưu trữ và quan trắc tương ứng
        end
        D-->>S: Các bản ghi phù hợp
        S->>S: Tổng hợp và ánh xạ dữ liệu phản hồi
        S-->>C: Chuỗi chỉ số và thông tin thời gian
        C-->>UI: Kết quả tra cứu
        UI-->>U: Biểu đồ, bảng và ghi chú phần thiếu
    end
```

**Hình 23a: Biểu đồ tuần tự module xem dự báo thời tiết theo vị trí trên web**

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
participant "«boundary»\nGiao diện dự báo và tra cứu\nthời tiết trên web" as UI
participant "«control»\nForecastController\n(service2)" as C
participant "«control»\nDịch vụ dự báo / lịch sử /\nđối chiếu" as S
participant "Repository / weather_db\n(Lifeline gộp)" as D
U -> UI : Chọn vị trí và chế độ xem
UI -> C : Gửi vị trí, chế độ và tham số thời gian
C -> S : Tra cứu thông tin thời tiết
S -> D : Đọc thông tin vị trí
activate D
D --> S : Vị trí phù hợp
deactivate D
alt Vị trí hoặc khoảng thời gian không hợp lệ
    S --> C : Lỗi kiểm tra đầu vào
    C --> UI : Thông báo cần sửa
    UI --> U : Cho chọn lại vị trí hoặc thời gian
else Yêu cầu hợp lệ
    alt Xem dự báo theo giờ hoặc theo ngày
        S -> D : Đọc dự báo theo vị trí và thời gian
    else Xem thời tiết đã qua
        S -> D : Đọc quan trắc lịch sử theo khoảng ngày
    else Đối chiếu hôm qua
        S -> D : Đọc dự báo lưu trữ và quan trắc tương ứng
    end
    D --> S : Các bản ghi phù hợp
    activate S
    S -> S : Tổng hợp và ánh xạ dữ liệu phản hồi
    deactivate S
    S --> C : Chuỗi chỉ số và thông tin thời gian
    C --> UI : Kết quả tra cứu
    UI --> U : Biểu đồ, bảng và ghi chú phần thiếu
end
@enduml
```

**Kết quả:** Trả đúng loại dữ liệu và thời gian; dự báo thông thường dùng dữ liệu Open-Meteo, không gọi mô hình mô phỏng AI.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `WeatherScreen`, `BodyWeatherWidget`, `HourlyDetailScreen`, `DailyDetailScreen`: Dự báo và các màn hình chi tiết trên app. |
| M | **Control** | Xử lý và giao tiếp API phía app | `WeatherRepositories`, `WeatherService`. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | API service2 | Các controller vị trí và dự báo: xác định địa điểm, dự báo giờ/ngày và đối chiếu. |
| S | **Control** | Nghiệp vụ service2 | Dịch vụ địa điểm, HourlyForecastService, DailyForecastService và CompareYesterdayService. |
| D | **Lifeline thường** | Repository và MongoDB weather_db | Dữ liệu đơn vị hành chính, dự báo giờ/ngày và số liệu đối chiếu. |
| G | **Lifeline thường** | Định vị thiết bị | `LocationHelper`: lấy tọa độ, xử lý quyền và dịch vụ vị trí. |

**Mục tiêu và điều kiện trên app:** Người dùng đã vào app và cấp quyền định vị. App xác định địa điểm từ tọa độ thiết bị để hiển thị dự báo giờ/ngày và thẻ so sánh khi có dữ liệu.

**Kịch bản trên app:**

1. Người dùng mở Dự báo trên giao diện dự báo trên app.
2. Giao diện dự báo trên app yêu cầu bộ xử lý dự báo trên app tải dự báo.
3. Bộ xử lý dự báo trên app yêu cầu thành phần định vị thiết bị lấy vị trí thiết bị.
4. Thành phần định vị thiết bị trả tọa độ hoặc lỗi quyền / vị trí cho bộ xử lý dự báo trên app.
5. Nếu không có tọa độ, bộ xử lý dự báo trên app trả lỗi vị trí và nút Thử lại cho giao diện dự báo trên app.
6. Nếu có tọa độ, bộ xử lý dự báo trên app yêu cầu API vị trí và dự báo resolve địa điểm theo tọa độ.
7. API vị trí và dự báo yêu cầu dịch vụ vị trí, dự báo và đối chiếu xác định địa điểm.
8. Dịch vụ vị trí, dự báo và đối chiếu yêu cầu kho dữ liệu đọc đơn vị hành chính.
9. Dịch vụ vị trí, dự báo và đối chiếu trả địa điểm hoặc lỗi cho API vị trí và dự báo.
10. API vị trí và dự báo trả kết quả xác định cho bộ xử lý dự báo trên app.
11. Nếu xác định địa điểm thất bại, bộ xử lý dự báo trên app trả phản hồi để giao diện dự báo trên app báo lỗi và cho thử lại.
12. Trong luồng dự báo giờ chạy song song, bộ xử lý dự báo trên app yêu cầu API vị trí và dự báo lấy dự báo 24 giờ.
13. API vị trí và dự báo yêu cầu dịch vụ vị trí, dự báo và đối chiếu tra cứu dự báo giờ.
14. Dịch vụ vị trí, dự báo và đối chiếu yêu cầu kho dữ liệu đọc dự báo giờ.
15. Dịch vụ vị trí, dự báo và đối chiếu trả kết quả cho API vị trí và dự báo.
16. API vị trí và dự báo trả dự báo giờ hoặc lỗi cho bộ xử lý dự báo trên app.
17. Trong luồng dự báo ngày chạy song song, bộ xử lý dự báo trên app yêu cầu API vị trí và dự báo lấy dự báo 7 ngày.
18. API vị trí và dự báo yêu cầu dịch vụ vị trí, dự báo và đối chiếu tra cứu dự báo ngày.
19. Dịch vụ vị trí, dự báo và đối chiếu yêu cầu kho dữ liệu đọc dự báo ngày.
20. Dịch vụ vị trí, dự báo và đối chiếu trả kết quả cho API vị trí và dự báo.
21. API vị trí và dự báo trả dự báo ngày hoặc lỗi cho bộ xử lý dự báo trên app.
22. Nếu tải dự báo lỗi, bộ xử lý dự báo trên app trả lỗi và nút Thử lại cho giao diện dự báo trên app.
23. Nếu không có dữ liệu dự báo, bộ xử lý dự báo trên app trả trạng thái chưa có dữ liệu cho giao diện dự báo trên app.
24. Nếu có dự báo, bộ xử lý dự báo trên app trả thời tiết, danh sách giờ / ngày và biểu đồ cho giao diện dự báo trên app.
25. Bộ xử lý dự báo trên app yêu cầu API vị trí và dự báo lấy so sánh hôm qua / hôm nay.
26. API vị trí và dự báo yêu cầu dịch vụ vị trí, dự báo và đối chiếu đối chiếu dữ liệu.
27. Dịch vụ vị trí, dự báo và đối chiếu yêu cầu kho dữ liệu đọc số liệu tương ứng.
28. Dịch vụ vị trí, dự báo và đối chiếu trả kết quả đối chiếu cho API vị trí và dự báo.
29. API vị trí và dự báo trả số liệu hoặc trạng thái thiếu / lỗi cho bộ xử lý dự báo trên app.
30. Nếu có số liệu so sánh, bộ xử lý dự báo trên app trả phản hồi để giao diện dự báo trên app hiển thị thêm thẻ so sánh.
31. Nếu không có hoặc tải lỗi, bộ xử lý dự báo trên app trả phản hồi để giao diện dự báo trên app giữ dự báo, không hiển thị thẻ.
32. Nếu người dùng xem chi tiết, người dùng chạm phần dự báo giờ hoặc ngày trên giao diện dự báo trên app.
33. Giao diện dự báo trên app mở màn hình chi tiết bằng dữ liệu đã tải.
34. Giao diện dự báo trên app hiển thị chi tiết.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Dự báo / chi tiết
    participant M as «control» WeatherRepositories / WeatherService
    participant G as Định vị thiết bị
    participant C as «control» API vị trí / dự báo service2
    participant S as «control» Dịch vụ vị trí / dự báo / đối chiếu
    participant D as Repository / weather_db
    U->>UI: Mở Dự báo
    UI->>M: Tải dự báo
    M->>G: Lấy vị trí thiết bị
    G-->>M: Tọa độ hoặc lỗi quyền / vị trí
    alt Không có tọa độ
        M-->>UI: Lỗi vị trí và nút Thử lại
    else Có tọa độ
        M->>C: Resolve địa điểm theo tọa độ
        C->>S: Xác định địa điểm
        S->>D: Đọc đơn vị hành chính
        S-->>C: Địa điểm hoặc lỗi
        C-->>M: Kết quả xác định
        alt Xác định địa điểm thất bại
            M-->>UI: Báo lỗi và cho thử lại
        else Có địa điểm
            par Dự báo giờ
                M->>C: Lấy dự báo 24 giờ
                C->>S: Tra cứu dự báo giờ
                S->>D: Đọc dự báo giờ
                S-->>C: Kết quả
                C-->>M: Dự báo giờ hoặc lỗi
            and Dự báo ngày
                M->>C: Lấy dự báo 7 ngày
                C->>S: Tra cứu dự báo ngày
                S->>D: Đọc dự báo ngày
                S-->>C: Kết quả
                C-->>M: Dự báo ngày hoặc lỗi
            end
            alt Tải dự báo lỗi
                M-->>UI: Lỗi và nút Thử lại
            else Không có dữ liệu dự báo
                M-->>UI: Trạng thái chưa có dữ liệu
            else Có dự báo
                M-->>UI: Thời tiết, danh sách giờ / ngày và biểu đồ
                M->>C: Lấy so sánh hôm qua / hôm nay
                C->>S: Đối chiếu dữ liệu
                S->>D: Đọc số liệu tương ứng
                S-->>C: Kết quả đối chiếu
                C-->>M: Số liệu hoặc trạng thái thiếu / lỗi
                alt Có số liệu so sánh
                    M-->>UI: Hiển thị thêm thẻ so sánh
                else Không có hoặc tải lỗi
                    M-->>UI: Giữ dự báo, không hiển thị thẻ
                end
                opt Người dùng xem chi tiết
                    U->>UI: Chạm phần dự báo giờ hoặc ngày
                    UI->>UI: Mở màn hình chi tiết bằng dữ liệu đã tải
                    UI-->>U: Hiển thị chi tiết
                end
            end
        end
    end
```

**Hình 23b: Biểu đồ tuần tự xem dự báo thời tiết theo vị trí trên ứng dụng di động**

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
participant "«boundary»\nDự báo / chi tiết" as UI
participant "«control»\nWeatherRepositories /\nWeatherService" as M
participant "Định vị thiết bị" as G
participant "«control»\nAPI vị trí / dự báo\nservice2" as C
participant "«control»\nDịch vụ vị trí / dự báo /\nđối chiếu" as S
participant "Repository / weather_db" as D
U -> UI : Mở Dự báo
UI -> M : Tải dự báo
M -> G : Lấy vị trí thiết bị
activate G
G --> M : Tọa độ hoặc lỗi quyền / vị trí
deactivate G
alt Không có tọa độ
    M --> UI : Lỗi vị trí và nút Thử lại
else Có tọa độ
    M -> C : Resolve địa điểm theo tọa độ
    C -> S : Xác định địa điểm
    S -> D : Đọc đơn vị hành chính
    S --> C : Địa điểm hoặc lỗi
    C --> M : Kết quả xác định
    alt Xác định địa điểm thất bại
        M --> UI : Báo lỗi và cho thử lại
    else Có địa điểm
        par Dự báo giờ
            M -> C : Lấy dự báo 24 giờ
            C -> S : Tra cứu dự báo giờ
            S -> D : Đọc dự báo giờ
            S --> C : Kết quả
            C --> M : Dự báo giờ hoặc lỗi
        else Dự báo ngày
            M -> C : Lấy dự báo 7 ngày
            C -> S : Tra cứu dự báo ngày
            S -> D : Đọc dự báo ngày
            S --> C : Kết quả
            C --> M : Dự báo ngày hoặc lỗi
        end
        alt Tải dự báo lỗi
            M --> UI : Lỗi và nút Thử lại
        else Không có dữ liệu dự báo
            M --> UI : Trạng thái chưa có dữ liệu
        else Có dự báo
            M --> UI : Thời tiết, danh sách giờ / ngày và biểu đồ
            M -> C : Lấy so sánh hôm qua / hôm nay
            C -> S : Đối chiếu dữ liệu
            S -> D : Đọc số liệu tương ứng
            S --> C : Kết quả đối chiếu
            C --> M : Số liệu hoặc trạng thái thiếu / lỗi
            alt Có số liệu so sánh
                M --> UI : Hiển thị thêm thẻ so sánh
            else Không có hoặc tải lỗi
                M --> UI : Giữ dự báo, không hiển thị thẻ
            end
            opt Người dùng xem chi tiết
                U -> UI : Chạm phần dự báo giờ hoặc ngày
                activate UI
                UI -> UI : Mở màn hình chi tiết bằng dữ liệu đã tải
                deactivate UI
                UI --> U : Hiển thị chi tiết
            end
        end
    end
end
@enduml
```

**Kết quả trên app:** App dùng vị trí thiết bị và dữ liệu đã tải để mở chi tiết; không gộp luồng chọn vị trí thủ công hoặc tra cứu lịch sử của web.

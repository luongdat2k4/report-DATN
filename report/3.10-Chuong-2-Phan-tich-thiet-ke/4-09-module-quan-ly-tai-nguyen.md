### 4.9. Module quản lý nguồn dữ liệu và phiên bản mô hình AI

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.9 cùng biểu đồ hoạt động tại mục 3.9. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.9.

**Phạm vi đối chiếu với use case:** Hình chọn các tương tác cập nhật nguồn và chuyển trạng thái mô hình trong mục 2.9 để thể hiện thứ tự xử lý. Thêm phiên bản, đồng bộ ngay và xóa nguồn thuộc các luồng của mục 2.9, không được vẽ thành lời gọi riêng. Trạng thái quản lý đã lưu và khả năng suy luận thực tế được kiểm tra riêng.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện quản lý nguồn dữ liệu và mô hình AI dành cho quản trị viên: danh sách nguồn, danh sách phiên bản mô hình, biểu mẫu chỉnh sửa, thao tác chuyển trạng thái và phần đối chiếu trạng thái engine thực tế. |
| C | **Control** | Tầng API của `simulation-service` | `DataSourceController`, `ModelVersionController`: quản lý nguồn và phiên bản mô hình. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `DataSourceService`, `ModelVersionService`, phối hợp `EngineStatusService`: kiểm tra, cập nhật danh mục và đối chiếu trạng thái engine. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `WeatherDataSourceRepository` → `weather_data_sources`; `AiModelVersionRepository` → `ai_model_versions`; `RawWeatherIngestionRepository` → `raw_weather_ingestions` và `SimulationSessionRepository` → `simulation_sessions` phục vụ kiểm tra các ràng buộc liên quan. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` của hệ thống | Nhận yêu cầu nạp lại mô hình và cung cấp trạng thái suy luận qua HTTP. Nhãn trạng thái trong MongoDB và mô hình đang nạp ở tiến trình này là hai thông tin cần đối chiếu. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Cập nhật nguồn dữ liệu hoặc chuyển trạng thái phiên bản mô hình và kiểm tra mô hình thực tế đã nạp. Tài khoản ADMIN hợp lệ. Thông tin nguồn và mô hình đáp ứng quy tắc kiểm tra; triển khai cần đường dẫn artifact.

**Kịch bản trên web:**

1. Quản trị viên mở phần nguồn dữ liệu hoặc mô hình trên giao diện quản lý nguồn dữ liệu và mô hình AI.
2. Giao diện quản lý nguồn dữ liệu và mô hình AI gửi yêu cầu lấy danh sách kèm JWT quản trị đến API nguồn dữ liệu và mô hình.
3. API yêu cầu dịch vụ xử lý kiểm tra quyền và đọc danh mục.
4. Dịch vụ xử lý yêu cầu kho dữ liệu truy vấn nguồn dữ liệu hoặc mô hình.
5. Kho dữ liệu trả danh sách hiện tại cho dịch vụ xử lý.
6. Dịch vụ xử lý trả dữ liệu danh mục cho API.
7. API trả danh sách về giao diện quản lý nguồn dữ liệu và mô hình AI để hiển thị.
8. Quản trị viên nhập thay đổi và xác nhận trên giao diện quản lý nguồn dữ liệu và mô hình AI.
9. Giao diện quản lý nguồn dữ liệu và mô hình AI gửi yêu cầu lưu hoặc chuyển trạng thái đến API.
10. API yêu cầu dịch vụ xử lý kiểm tra và xử lý cập nhật.
11. Nếu thông tin hoặc thao tác không hợp lệ, dịch vụ xử lý trả lỗi nghiệp vụ cho API.
12. API trả thông báo về giao diện quản lý nguồn dữ liệu và mô hình AI, cho biết thay đổi bị từ chối không được ghi.
13. Giao diện quản lý nguồn dữ liệu và mô hình AI yêu cầu quản trị viên chỉnh sửa.
14. Nếu cập nhật nguồn dữ liệu hợp lệ, dịch vụ xử lý yêu cầu kho dữ liệu lưu thông tin hoặc trạng thái nguồn.
15. Kho dữ liệu trả nguồn sau cập nhật cho dịch vụ xử lý.
16. Dịch vụ xử lý trả kết quả lưu cho API.
17. API trả danh sách nguồn đã cập nhật về giao diện quản lý nguồn dữ liệu và mô hình AI.
18. Nếu chuyển trạng thái mô hình hợp lệ, dịch vụ xử lý yêu cầu kho dữ liệu lưu trạng thái và thời điểm triển khai nếu có.
19. Nếu phiên bản mới được triển khai, dịch vụ xử lý yêu cầu kho dữ liệu chuyển các bản DEPLOYED khác cùng mục đích sang RETIRED.
20. Dịch vụ xử lý yêu cầu ai-engine nạp lại mô hình.
21. ai-engine trả kết quả gọi hoặc lỗi kết nối cho dịch vụ xử lý.
22. Dịch vụ xử lý vô hiệu hóa trạng thái engine đã lưu trong bộ nhớ đệm.
23. Dịch vụ xử lý trả thông tin phiên bản đã lưu cho API.
24. API trả trạng thái quản lý đã cập nhật về giao diện quản lý nguồn dữ liệu và mô hình AI.
25. Giao diện quản lý nguồn dữ liệu và mô hình AI yêu cầu API kiểm tra trạng thái mô hình thực tế.
26. API yêu cầu dịch vụ xử lý lấy trạng thái engine.
27. Dịch vụ xử lý truy vấn ai-engine khi cần làm mới trạng thái.
28. ai-engine trả thông tin mô hình đã nạp hoặc tình trạng không khả dụng cho dịch vụ xử lý.
29. Dịch vụ xử lý trả trạng thái thực tế cho API.
30. API trả thông tin đối chiếu về giao diện quản lý nguồn dữ liệu và mô hình AI.
31. Giao diện quản lý nguồn dữ liệu và mô hình AI hiển thị mô hình sẵn sàng hoặc cảnh báo cho quản trị viên.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện quản lý nguồn dữ liệu và mô hình AI trên web
    participant C as «control» API nguồn dữ liệu và mô hình
    participant S as «control» DataSourceService / ModelVersionService
    participant D as Repository / weather_db (Lifeline gộp)
    participant AI as «service» ai-engine
    U->>UI: Mở nguồn dữ liệu hoặc mô hình
    UI->>C: Lấy danh sách kèm JWT quản trị
    C->>S: Kiểm tra quyền và đọc danh mục
    S->>D: Truy vấn nguồn hoặc mô hình
    D-->>S: Danh sách hiện tại
    S-->>C: Dữ liệu danh mục
    C-->>UI: Hiển thị danh sách
    U->>UI: Nhập thay đổi và xác nhận
    UI->>C: Yêu cầu lưu hoặc chuyển trạng thái
    C->>S: Kiểm tra và xử lý cập nhật
    alt Thông tin hoặc thao tác không hợp lệ
        S-->>C: Lỗi nghiệp vụ
        C-->>UI: Thông báo, không ghi thay đổi bị từ chối
        UI-->>U: Yêu cầu chỉnh sửa
    else Cập nhật nguồn dữ liệu
        S->>D: Lưu thông tin hoặc trạng thái nguồn
        D-->>S: Nguồn sau cập nhật
        S-->>C: Kết quả lưu
        C-->>UI: Cập nhật danh sách nguồn
    else Chuyển trạng thái mô hình
        S->>D: Lưu trạng thái và thời điểm triển khai nếu có
        opt Phiên bản mới được triển khai
            S->>D: Chuyển bản DEPLOYED khác cùng mục đích sang RETIRED
        end
        S->>AI: Yêu cầu nạp lại mô hình
        AI-->>S: Kết quả gọi hoặc lỗi kết nối
        S->>S: Vô hiệu hóa trạng thái engine đã đệm
        S-->>C: Thông tin phiên bản đã lưu
        C-->>UI: Cập nhật trạng thái quản lý
        UI->>C: Kiểm tra trạng thái mô hình thực tế
        C->>S: Lấy trạng thái engine
        S->>AI: Truy vấn khi cần làm mới
        AI-->>S: Mô hình đã nạp hoặc tình trạng không khả dụng
        S-->>C: Trạng thái thực tế
        C-->>UI: Thông tin đối chiếu
        UI-->>U: Hiển thị mô hình sẵn sàng hoặc cảnh báo
    end
```

**Hình 28a: Biểu đồ tuần tự module quản lý nguồn dữ liệu và phiên bản mô hình AI trên web**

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
participant "«boundary»\nGiao diện quản lý nguồn dữ\nliệu và mô hình AI trên web" as UI
participant "«control»\nAPI nguồn dữ liệu và mô\nhình" as C
participant "«control»\nDataSourceService /\nModelVersionService" as S
participant "Repository / weather_db\n(Lifeline gộp)" as D
participant "«service»\nai-engine" as AI
U -> UI : Mở nguồn dữ liệu hoặc mô hình
UI -> C : Lấy danh sách kèm JWT quản trị
C -> S : Kiểm tra quyền và đọc danh mục
S -> D : Truy vấn nguồn hoặc mô hình
activate D
D --> S : Danh sách hiện tại
deactivate D
S --> C : Dữ liệu danh mục
C --> UI : Hiển thị danh sách
U -> UI : Nhập thay đổi và xác nhận
UI -> C : Yêu cầu lưu hoặc chuyển trạng thái
C -> S : Kiểm tra và xử lý cập nhật
alt Thông tin hoặc thao tác không hợp lệ
    S --> C : Lỗi nghiệp vụ
    C --> UI : Thông báo, không ghi thay đổi bị từ chối
    UI --> U : Yêu cầu chỉnh sửa
else Cập nhật nguồn dữ liệu
    S -> D : Lưu thông tin hoặc trạng thái nguồn
    activate D
    D --> S : Nguồn sau cập nhật
    deactivate D
    S --> C : Kết quả lưu
    C --> UI : Cập nhật danh sách nguồn
else Chuyển trạng thái mô hình
    S -> D : Lưu trạng thái và thời điểm triển khai nếu\ncó
    opt Phiên bản mới được triển khai
        S -> D : Chuyển bản DEPLOYED khác cùng mục đích sang\nRETIRED
    end
    S -> AI : Yêu cầu nạp lại mô hình
    activate AI
    AI --> S : Kết quả gọi hoặc lỗi kết nối
    deactivate AI
    activate S
    S -> S : Vô hiệu hóa trạng thái engine đã đệm
    deactivate S
    S --> C : Thông tin phiên bản đã lưu
    C --> UI : Cập nhật trạng thái quản lý
    UI -> C : Kiểm tra trạng thái mô hình thực tế
    C -> S : Lấy trạng thái engine
    S -> AI : Truy vấn khi cần làm mới
    activate AI
    AI --> S : Mô hình đã nạp hoặc tình trạng không khả\ndụng
    deactivate AI
    S --> C : Trạng thái thực tế
    C --> UI : Thông tin đối chiếu
    UI --> U : Hiển thị mô hình sẵn sàng hoặc cảnh báo
end
@enduml
```

**Kết quả:** Lưu cấu hình và trạng thái quản lý; tính sẵn sàng suy luận được xác minh riêng, không suy ra chỉ từ nhãn DEPLOYED.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `SourcesTab`, `ModelsTab`, các biểu mẫu và bảng chi tiết mobile: Nguồn và Model AI trong Dữ liệu & AI trên app. |
| M | **Control** | Xử lý và giao tiếp API phía app | Trạng thái các thẻ và `DataAiService`. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | Tầng API của `simulation-service` | `DataSourceController`, `ModelVersionController`: quản lý nguồn và phiên bản mô hình. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `DataSourceService`, `ModelVersionService`, phối hợp `EngineStatusService`: kiểm tra, cập nhật danh mục và đối chiếu trạng thái engine. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `WeatherDataSourceRepository` → `weather_data_sources`; `AiModelVersionRepository` → `ai_model_versions`; `RawWeatherIngestionRepository` → `raw_weather_ingestions` và `SimulationSessionRepository` → `simulation_sessions` phục vụ kiểm tra các ràng buộc liên quan. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` của hệ thống | Nhận yêu cầu nạp lại mô hình và cung cấp trạng thái suy luận qua HTTP. Nhãn trạng thái trong MongoDB và mô hình đang nạp ở tiến trình này là hai thông tin cần đối chiếu. |

**Mục tiêu và điều kiện trên app:** Tài khoản nghiên cứu hoặc quản trị được mở Dữ liệu & AI. Chỉ quản trị viên có các thao tác thay đổi nguồn và mô hình.

**Kịch bản trên app:**

1. Người dùng mở Nguồn hoặc Model AI trên giao diện quản lý nguồn và mô hình trên app.
2. Giao diện quản lý nguồn và mô hình trên app yêu cầu bộ xử lý tài nguyên trên app tải tài nguyên khi có quyền dữ liệu.
3. Bộ xử lý tài nguyên trên app yêu cầu API quản lý nguồn và mô hình lấy danh sách tài nguyên.
4. API quản lý nguồn và mô hình yêu cầu dịch vụ quản lý nguồn, mô hình và trạng thái engine kiểm tra quyền và tra cứu.
5. Dịch vụ quản lý nguồn, mô hình và trạng thái engine yêu cầu kho dữ liệu đọc nguồn hoặc mô hình.
6. Dịch vụ quản lý nguồn, mô hình và trạng thái engine trả danh sách hoặc lỗi cho API quản lý nguồn và mô hình.
7. API quản lý nguồn và mô hình trả kết quả cho bộ xử lý tài nguyên trên app.
8. Bộ xử lý tài nguyên trên app trả danh sách / lỗi và các thao tác theo vai trò cho giao diện quản lý nguồn và mô hình trên app.
9. Nếu đang ở Model AI, bộ xử lý tài nguyên trên app yêu cầu API quản lý nguồn và mô hình lấy trạng thái engine.
10. API quản lý nguồn và mô hình yêu cầu dịch vụ quản lý nguồn, mô hình và trạng thái engine đối chiếu trạng thái mô hình thực tế.
11. Dịch vụ quản lý nguồn, mô hình và trạng thái engine yêu cầu máy chủ suy luận AI lấy trạng thái.
12. Máy chủ suy luận AI trả trạng thái hoặc lỗi cho dịch vụ quản lý nguồn, mô hình và trạng thái engine.
13. Dịch vụ quản lý nguồn, mô hình và trạng thái engine trả kết quả cho API quản lý nguồn và mô hình.
14. API quản lý nguồn và mô hình trả kết quả engine riêng cho bộ xử lý tài nguyên trên app.
15. Bộ xử lý tài nguyên trên app trả trạng thái hoặc lỗi engine cho giao diện quản lý nguồn và mô hình trên app.
16. Nếu người dùng chỉ có quyền nghiên cứu, người dùng mở chi tiết để xem trên giao diện quản lý nguồn và mô hình trên app.
17. Giao diện quản lý nguồn và mô hình trên app hiển thị thông tin tài nguyên, không có nút thay đổi cho người dùng.
18. Nếu quản trị viên thực hiện thay đổi, người dùng chọn thao tác quản lý nguồn hoặc model trên giao diện quản lý nguồn và mô hình trên app.
19. Giao diện quản lý nguồn và mô hình trên app hiển thị biểu mẫu hoặc yêu cầu xác nhận khi cần cho người dùng.
20. Nếu người dùng lưu / xác nhận, giao diện quản lý nguồn và mô hình trên app chuyển thông tin thao tác đến bộ xử lý tài nguyên trên app.
21. Bộ xử lý tài nguyên trên app yêu cầu API quản lý nguồn và mô hình thêm / sửa / đổi trạng thái / xóa hoặc đồng bộ.
22. API quản lý nguồn và mô hình yêu cầu dịch vụ quản lý nguồn, mô hình và trạng thái engine kiểm tra ADMIN và ràng buộc nghiệp vụ.
23. Dịch vụ quản lý nguồn, mô hình và trạng thái engine yêu cầu kho dữ liệu cập nhật tài nguyên nếu hợp lệ.
24. Nếu thao tác yêu cầu nạp lại mô hình, dịch vụ quản lý nguồn, mô hình và trạng thái engine yêu cầu máy chủ suy luận AI nạp lại.
25. Máy chủ suy luận AI trả kết quả yêu cầu cho dịch vụ quản lý nguồn, mô hình và trạng thái engine.
26. Nếu người dùng lưu / xác nhận, dịch vụ quản lý nguồn, mô hình và trạng thái engine trả kết quả xử lý cho API quản lý nguồn và mô hình.
27. API quản lý nguồn và mô hình thông báo thành công hoặc lỗi cho bộ xử lý tài nguyên trên app.
28. Nếu thành công, bộ xử lý tài nguyên trên app yêu cầu API quản lý nguồn và mô hình tải lại danh sách.
29. API quản lý nguồn và mô hình trả danh sách mới cho bộ xử lý tài nguyên trên app.
30. Nếu đang ở Model AI, bộ xử lý tài nguyên trên app yêu cầu API quản lý nguồn và mô hình lấy lại trạng thái engine.
31. API quản lý nguồn và mô hình trả trạng thái hoặc lỗi riêng cho bộ xử lý tài nguyên trên app.
32. Nếu thành công, bộ xử lý tài nguyên trên app trả phản hồi để giao diện quản lý nguồn và mô hình trên app cập nhật hiển thị.
33. Nếu thất bại, bộ xử lý tài nguyên trên app trả phản hồi để giao diện quản lý nguồn và mô hình trên app thông báo lỗi, giữ dữ liệu đã có.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Nguồn / Model AI trên app
    participant M as «control» Trạng thái thẻ / DataAiService
    participant C as «control» DataSourceController / ModelVersionController
    participant S as «control» Dịch vụ nguồn / mô hình / trạng thái engine
    participant D as Repository / weather_db
    participant AI as «service» ai-engine
    U->>UI: Mở Nguồn hoặc Model AI
    UI->>M: Tải tài nguyên khi có quyền dữ liệu
    M->>C: Lấy danh sách tài nguyên
    C->>S: Kiểm tra quyền và tra cứu
    S->>D: Đọc nguồn hoặc mô hình
    S-->>C: Danh sách hoặc lỗi
    C-->>M: Kết quả
    M-->>UI: Danh sách / lỗi và các thao tác theo vai trò
    opt Đang ở Model AI
        M->>C: Lấy trạng thái engine
        C->>S: Đối chiếu trạng thái mô hình thực tế
        S->>AI: Lấy trạng thái
        AI-->>S: Trạng thái hoặc lỗi
        S-->>C: Kết quả
        C-->>M: Kết quả engine riêng
        M-->>UI: Trạng thái hoặc lỗi engine
    end
    alt Người dùng chỉ có quyền nghiên cứu
        U->>UI: Mở chi tiết để xem
        UI-->>U: Thông tin tài nguyên, không có nút thay đổi
    else Quản trị viên thực hiện thay đổi
        U->>UI: Chọn thao tác quản lý nguồn hoặc model
        UI-->>U: Biểu mẫu hoặc yêu cầu xác nhận khi cần
        opt Người dùng lưu / xác nhận
            UI->>M: Gửi thông tin thao tác
            M->>C: Yêu cầu thêm / sửa / đổi trạng thái / xóa hoặc đồng bộ
            C->>S: Kiểm tra ADMIN và ràng buộc nghiệp vụ
            S->>D: Cập nhật tài nguyên nếu hợp lệ
            opt Thao tác yêu cầu nạp lại mô hình
                S->>AI: Yêu cầu nạp lại
                AI-->>S: Kết quả yêu cầu
            end
            S-->>C: Kết quả xử lý
            C-->>M: Thành công hoặc lỗi
            alt Thành công
                M->>C: Tải lại danh sách
                C-->>M: Danh sách mới
                opt Đang ở Model AI
                    M->>C: Lấy lại trạng thái engine
                    C-->>M: Trạng thái hoặc lỗi riêng
                end
                M-->>UI: Cập nhật hiển thị
            else Thất bại
                M-->>UI: Thông báo lỗi, giữ dữ liệu đã có
            end
        end
    end
```

**Hình 28b: Biểu đồ tuần tự quản lý nguồn dữ liệu và phiên bản mô hình AI trên ứng dụng di động**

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
participant "«boundary»\nNguồn / Model AI trên app" as UI
participant "«control»\nTrạng thái thẻ /\nDataAiService" as M
participant "«control»\nDataSourceController /\nModelVersionController" as C
participant "«control»\nDịch vụ nguồn / mô hình /\ntrạng thái engine" as S
participant "Repository / weather_db" as D
participant "«service»\nai-engine" as AI
U -> UI : Mở Nguồn hoặc Model AI
UI -> M : Tải tài nguyên khi có quyền dữ liệu
M -> C : Lấy danh sách tài nguyên
C -> S : Kiểm tra quyền và tra cứu
S -> D : Đọc nguồn hoặc mô hình
S --> C : Danh sách hoặc lỗi
C --> M : Kết quả
M --> UI : Danh sách / lỗi và các thao tác theo vai\ntrò
opt Đang ở Model AI
    M -> C : Lấy trạng thái engine
    C -> S : Đối chiếu trạng thái mô hình thực tế
    S -> AI : Lấy trạng thái
    activate AI
    AI --> S : Trạng thái hoặc lỗi
    deactivate AI
    S --> C : Kết quả
    C --> M : Kết quả engine riêng
    M --> UI : Trạng thái hoặc lỗi engine
end
alt Người dùng chỉ có quyền nghiên cứu
    U -> UI : Mở chi tiết để xem
    activate UI
    UI --> U : Thông tin tài nguyên, không có nút thay đổi
    deactivate UI
else Quản trị viên thực hiện thay đổi
    U -> UI : Chọn thao tác quản lý nguồn hoặc model
    activate UI
    UI --> U : Biểu mẫu hoặc yêu cầu xác nhận khi cần
    deactivate UI
    opt Người dùng lưu / xác nhận
        UI -> M : Gửi thông tin thao tác
        M -> C : Yêu cầu thêm / sửa / đổi trạng thái / xóa\nhoặc đồng bộ
        C -> S : Kiểm tra ADMIN và ràng buộc nghiệp vụ
        S -> D : Cập nhật tài nguyên nếu hợp lệ
        opt Thao tác yêu cầu nạp lại mô hình
            S -> AI : Yêu cầu nạp lại
            activate AI
            AI --> S : Kết quả yêu cầu
            deactivate AI
        end
        S --> C : Kết quả xử lý
        C --> M : Thành công hoặc lỗi
        alt Thao tác quản lý tài nguyên thành công
            M -> C : Tải lại danh sách
            activate C
            C --> M : Danh sách mới
            deactivate C
            opt Đang ở Model AI
                M -> C : Lấy lại trạng thái engine
                activate C
                C --> M : Trạng thái hoặc lỗi riêng
                deactivate C
            end
            M --> UI : Cập nhật hiển thị
        else Thao tác quản lý tài nguyên thất bại
            M --> UI : Thông báo lỗi, giữ dữ liệu đã có
        end
    end
end
@enduml
```

**Kết quả trên app:** App đã có các thao tác quản lý nguồn/model dành cho ADMIN; dữ liệu danh mục và tình trạng engine vẫn là hai kết quả được kiểm tra riêng.

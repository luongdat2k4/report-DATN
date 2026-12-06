### 4.13. Module trao đổi với trợ lý thời tiết

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.13 cùng biểu đồ hoạt động tại mục 3.13. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Chức năng tại mục 2.13 được trình bày bằng hai kịch bản: hỏi đáp dữ liệu thời tiết và đề xuất, xác nhận mô phỏng. Hai kịch bản dùng chung hội thoại của tài khoản nhưng có điều kiện phân quyền và tác động dữ liệu khác nhau.

**Phạm vi đối chiếu với use case:** Hai hình chi tiết hóa luồng hỏi đáp chính và luồng thay thế đề xuất/chạy mô phỏng của mục 2.13. Chuỗi hỏi đáp bắt đầu sau khi đã chọn hoặc tạo hội thoại; tạo, liệt kê và xóa hội thoại không được vẽ riêng. Hình xác nhận mô phỏng xét người dùng đã có quyền nghiên cứu hoặc quản trị, sau đó kiểm tra lại quyền ở bước xác nhận. Đề xuất mới chưa tạo kịch bản; chỉ xác nhận hợp lệ mới được thực thi.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Khung hội thoại trợ lý thời tiết: phần chọn hội thoại, nhập câu hỏi, hiển thị phản hồi và thẻ đề xuất mô phỏng với nút Xác nhận hoặc Hủy; hiển thị kết quả hoặc hướng dẫn theo dõi phiên. |
| C | **Control** | Tầng API của `chatbot-service` | `ChatController`: hội thoại, tin nhắn và xác nhận/hủy đề xuất. |
| S | **Control** | Nghiệp vụ chatbot-service | ChatServiceImpl điều phối ChatAgent; khi agent không khả dụng dùng RuleBasedResponder; SimulationActionRunner thực thi sau xác nhận. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `chatbot-service` và MongoDB `weather_db` | `ChatConversationRepository` → `chat_conversations`; `ChatMessageRepository` → `chat_messages`. `pendingAction` chứa `PendingSimulationAction` là đối tượng nhúng trong tin nhắn, không phải collection riêng. Việc đối chiếu địa danh còn dùng `AdministrativeProvinceRepository` trên `administrative_boundaries`, được lược giản ở đường sống nhận diện. |
| LLM | **Lifeline thường, «service»** | Dịch vụ mô hình ngôn ngữ | Hỗ trợ chọn công cụ/diễn đạt cho agent; Ollama hỗ trợ luồng dự phòng. Không phải nguồn số liệu thời tiết. |
| API | **Lifeline thường**, ghi `«service»` | Các dịch vụ `service1` và `service2` của hệ thống | `WeatherPlatformClient` gọi API thời tiết, AQI và cảnh báo; mỗi dịch vụ có các tầng xử lý và repository riêng. Tên API ở đây là dịch vụ phối hợp, khác với C là ChatController. |
| SIM | **Lifeline thường**, ghi `«service»` | Dịch vụ `simulation-service` của hệ thống | `WeatherPlatformClient` gọi danh mục tham số/giới hạn, tạo kịch bản, chạy, lấy trạng thái và kết quả bằng token người dùng. Việc suy luận trong ai-engine nằm sau dịch vụ này, không do chatbot truy cập repository mô phỏng trực tiếp. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Kịch bản A trên web — hỏi đáp theo ngữ cảnh**

**Mục tiêu và điều kiện:** Người dùng đã đăng nhập hỏi về thời tiết, chất lượng không khí hoặc hiện tượng nguy hiểm trong hội thoại thuộc tài khoản của mình. Backend cần truy cập được dịch vụ dữ liệu tương ứng; nhóm agent hoặc luồng luật phối hợp mô hình ngôn ngữ khi cần, không coi mô hình là nguồn số liệu thời tiết.

**Kịch bản trên web:**

1. Người dùng chọn hội thoại và nhập câu hỏi trong khung hội thoại trợ lý thời tiết.
2. Khung hội thoại trợ lý thời tiết gửi tin nhắn kèm JWT đến ChatController.
3. ChatController yêu cầu ChatService xử lý câu hỏi.
4. ChatService yêu cầu kho hội thoại đọc hội thoại theo mã và chủ sở hữu.
5. Kho hội thoại trả hội thoại hoặc kết quả không tìm thấy cho ChatService.
6. Nếu hội thoại không được phép truy cập, ChatService thông báo không tìm thấy hội thoại cho ChatController.
7. ChatController trả phản hồi lỗi về khung hội thoại trợ lý thời tiết.
8. Khung hội thoại trợ lý thời tiết yêu cầu người dùng chọn lại hội thoại.
9. Nếu hội thoại hợp lệ, ChatService yêu cầu kho hội thoại lưu tin nhắn USER.
10. ChatService điều phối ChatAgent, dùng RuleBasedResponder khi agent không khả dụng; hai nhánh dùng ngữ cảnh hội thoại.
11. Khi cần mô hình ngôn ngữ, nhóm xử lý gửi yêu cầu hiểu câu hỏi, chọn công cụ hoặc diễn đạt.
12. Dịch vụ mô hình trả kết quả xử lý hoặc trạng thái không khả dụng cho nhóm điều phối.
13. ChatService đối chiếu địa danh và thông tin cần thiết.
14. Nếu thiếu thông tin hoặc câu hỏi ngoài phạm vi, ChatService tạo câu hỏi bổ sung hoặc hướng dẫn.
15. Nếu có thể truy vấn dữ liệu, ChatService yêu cầu các dịch vụ service1 hoặc service2 cung cấp dữ liệu nghiệp vụ bằng token người dùng.
16. Dịch vụ được gọi trả dữ liệu nguồn hoặc trạng thái thiếu dữ liệu cho ChatService.
17. ChatService tạo phản hồi từ dữ liệu thực tế.
18. ChatService yêu cầu kho hội thoại lưu tin nhắn ASSISTANT và cập nhật ngữ cảnh hội thoại.
19. Kho hội thoại trả hội thoại và tin nhắn sau cập nhật cho ChatService.
20. ChatService trả cặp tin nhắn và hội thoại mới nhất cho ChatController.
21. ChatController trả phản hồi của trợ lý về khung hội thoại trợ lý thời tiết.
22. Khung hội thoại trợ lý thời tiết hiển thị câu trả lời hoặc câu hỏi bổ sung cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Khung hội thoại trợ lý thời tiết trên web
    participant C as «control» ChatController
    participant S as «control» ChatService / agent và luồng dự phòng
    participant D as Repository hội thoại / weather_db (Lifeline gộp)
    participant LLM as «service» Dịch vụ mô hình ngôn ngữ
    participant API as «service» service1 / service2
    U->>UI: Chọn hội thoại và nhập câu hỏi
    UI->>C: Gửi tin nhắn kèm JWT
    C->>S: Xử lý câu hỏi
    S->>D: Đọc hội thoại theo mã và chủ sở hữu
    D-->>S: Hội thoại hoặc không tìm thấy
    alt Hội thoại không được phép truy cập
        S-->>C: Không tìm thấy hội thoại
        C-->>UI: Phản hồi lỗi
        UI-->>U: Yêu cầu chọn lại hội thoại
    else Hội thoại hợp lệ
        S->>D: Lưu tin nhắn USER
        S->>S: Điều phối agent, dùng luồng luật khi agent không khả dụng
        opt Cần mô hình hỗ trợ hiểu câu hỏi
            S->>LLM: Yêu cầu hiểu câu hỏi / chọn công cụ / diễn đạt
            LLM-->>S: Kết quả xử lý hoặc không khả dụng
        end
        S->>S: Đối chiếu địa danh và thông tin cần thiết
        alt Thiếu thông tin hoặc ngoài phạm vi
            S->>S: Tạo câu hỏi bổ sung hoặc hướng dẫn
        else Có thể truy vấn dữ liệu
            S->>API: Lấy dữ liệu nghiệp vụ bằng token người dùng
            API-->>S: Dữ liệu nguồn hoặc trạng thái thiếu dữ liệu
            S->>S: Tạo phản hồi từ dữ liệu thực tế
        end
        S->>D: Lưu ASSISTANT và cập nhật ngữ cảnh hội thoại
        D-->>S: Hội thoại và tin nhắn sau cập nhật
        S-->>C: Cặp tin nhắn và hội thoại mới nhất
        C-->>UI: Phản hồi của trợ lý
        UI-->>U: Hiển thị câu trả lời hoặc câu hỏi bổ sung
    end
```

**Hình 32a: Biểu đồ tuần tự module trao đổi với trợ lý thời tiết — kịch bản hỏi đáp trên web**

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
participant "«boundary»\nKhung hội thoại trợ lý thời\ntiết trên web" as UI
participant "«control»\nChatController" as C
participant "«control»\nChatService / agent và\nluồng dự phòng" as S
participant "Repository hội thoại /\nweather_db (Lifeline gộp)" as D
participant "«service»\nDịch vụ mô hình ngôn ngữ" as LLM
participant "«service»\nservice1 / service2" as API
U -> UI : Chọn hội thoại và nhập câu hỏi
UI -> C : Gửi tin nhắn kèm JWT
C -> S : Xử lý câu hỏi
S -> D : Đọc hội thoại theo mã và chủ sở hữu
activate D
D --> S : Hội thoại hoặc không tìm thấy
deactivate D
alt Hội thoại không được phép truy cập
    S --> C : Không tìm thấy hội thoại
    C --> UI : Phản hồi lỗi
    UI --> U : Yêu cầu chọn lại hội thoại
else Hội thoại hợp lệ
    S -> D : Lưu tin nhắn USER
    activate S
    S -> S : Điều phối agent, dùng luồng luật khi agent\nkhông khả dụng
    deactivate S
    opt Cần mô hình hỗ trợ hiểu câu hỏi
        S -> LLM : Yêu cầu hiểu câu hỏi / chọn công cụ / diễn\nđạt
        activate LLM
        LLM --> S : Kết quả xử lý hoặc không khả dụng
        deactivate LLM
    end
    activate S
    S -> S : Đối chiếu địa danh và thông tin cần thiết
    deactivate S
    alt Thiếu thông tin hoặc ngoài phạm vi
        activate S
        S -> S : Tạo câu hỏi bổ sung hoặc hướng dẫn
        deactivate S
    else Có thể truy vấn dữ liệu
        S -> API : Lấy dữ liệu nghiệp vụ bằng token người dùng
        activate API
        API --> S : Dữ liệu nguồn hoặc trạng thái thiếu dữ liệu
        deactivate API
        activate S
        S -> S : Tạo phản hồi từ dữ liệu thực tế
        deactivate S
    end
    S -> D : Lưu ASSISTANT và cập nhật ngữ cảnh hội\nthoại
    activate D
    D --> S : Hội thoại và tin nhắn sau cập nhật
    deactivate D
    S --> C : Cặp tin nhắn và hội thoại mới nhất
    C --> UI : Phản hồi của trợ lý
    UI --> U : Hiển thị câu trả lời hoặc câu hỏi bổ sung
end
@enduml
```

**Kịch bản B trên web — đề xuất và xác nhận mô phỏng**

**Mục tiêu và điều kiện:** Tài khoản RESEARCHER hoặc ADMIN mô tả một mô phỏng theo tỉnh và quyết định thực thi sau khi xem thông số. Hội thoại và tin nhắn đề xuất phải thuộc tài khoản; thao tác xác nhận hoặc hủy chỉ chấp nhận thẻ đang PENDING. Khi thực thi, simulation-service tiếp tục kiểm tra mô hình và quyền của người dùng.

**Kịch bản trên web:**

1. Người dùng có quyền mô phỏng nhập yêu cầu mô phỏng trong khung hội thoại trợ lý thời tiết.
2. Khung hội thoại trợ lý thời tiết gửi tin nhắn kèm JWT đến ChatController.
3. ChatController yêu cầu ChatService hiểu đề xuất và kiểm tra vai trò.
4. ChatService yêu cầu simulation-service cung cấp tham số và giới hạn bằng token người dùng.
5. simulation-service trả danh mục tham số và giới hạn cho ChatService.
6. ChatService kiểm tra tỉnh, thời lượng và các điều chỉnh.
7. Nếu đề xuất chưa hợp lệ, ChatService trả câu hỏi bổ sung hoặc lý do từ chối cho ChatController.
8. ChatController trả phản hồi cần chỉnh về khung hội thoại trợ lý thời tiết.
9. Khung hội thoại trợ lý thời tiết hiển thị hướng dẫn cho người dùng.
10. Nếu đề xuất hợp lệ, ChatService yêu cầu kho hội thoại lưu tin nhắn với pendingAction ở trạng thái PENDING.
11. ChatService trả thẻ thông số chờ xác nhận cho ChatController.
12. ChatController chuyển thẻ về khung hội thoại trợ lý thời tiết để hiển thị.
13. Khung hội thoại trợ lý thời tiết hiển thị lựa chọn Xác nhận hoặc Hủy cho người dùng.
14. Nếu quyết định hủy, người dùng chọn Hủy trong khung hội thoại trợ lý thời tiết.
15. Khung hội thoại trợ lý thời tiết gửi yêu cầu hủy thẻ đến ChatController.
16. ChatController yêu cầu ChatService kiểm tra chủ sở hữu và trạng thái PENDING.
17. ChatService yêu cầu kho hội thoại cập nhật trạng thái CANCELLED nếu thẻ hợp lệ.
18. ChatService trả thẻ đã hủy hoặc lỗi trạng thái cho ChatController.
19. ChatController trả thông tin cập nhật thẻ về khung hội thoại trợ lý thời tiết.
20. Nếu quyết định thực thi, người dùng chọn Xác nhận trong khung hội thoại trợ lý thời tiết.
21. Khung hội thoại trợ lý thời tiết gửi yêu cầu xác nhận thẻ đến ChatController.
22. ChatController yêu cầu ChatService kiểm tra lại chủ sở hữu, trạng thái PENDING và vai trò.
23. Nếu xác nhận không hợp lệ, ChatService trả lỗi quyền hoặc trạng thái thẻ cho ChatController.
24. ChatController trả phản hồi không thực thi lại đề xuất về khung hội thoại trợ lý thời tiết.
25. Nếu xác nhận hợp lệ, ChatService yêu cầu simulation-service tạo kịch bản bằng token người dùng.
26. simulation-service trả mã kịch bản hoặc lỗi cho ChatService.
27. Nếu tạo kịch bản thành công, ChatService yêu cầu simulation-service chạy kịch bản.
28. simulation-service trả mã phiên hoặc lỗi khởi chạy cho ChatService.
29. Nếu đã khởi chạy phiên, ChatService lặp lại yêu cầu lấy trạng thái gửi đến simulation-service khi phiên chưa kết thúc và còn thời gian chờ.
30. simulation-service trả trạng thái hiện tại cho ChatService ở mỗi lần kiểm tra.
31. Nếu phiên hoàn tất, ChatService yêu cầu simulation-service lấy kết quả theo tỉnh.
32. simulation-service trả đường nền và chuỗi kết quả cho ChatService.
33. ChatService tạo phần giải thích, thông tin mã phiên đang chạy hoặc lý do lỗi theo kết quả xử lý.
34. ChatService yêu cầu kho hội thoại lưu thẻ ở trạng thái CONFIRMED hoặc FAILED cùng các mã đã tạo.
35. ChatService trả tin nhắn đã cập nhật cho ChatController.
36. ChatController trả kết quả xử lý xác nhận về khung hội thoại trợ lý thời tiết.
37. Khung hội thoại trợ lý thời tiết hiển thị kết quả hoặc hướng dẫn theo dõi phiên cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền mô phỏng
    participant UI as «boundary» Khung hội thoại trợ lý thời tiết trên web
    participant C as «control» ChatController
    participant S as «control» ChatService
    participant D as Repository hội thoại / weather_db (Lifeline gộp)
    participant SIM as «service» simulation-service
    U->>UI: Nhập yêu cầu mô phỏng
    UI->>C: Gửi tin nhắn kèm JWT
    C->>S: Hiểu đề xuất và kiểm tra vai trò
    S->>SIM: Lấy tham số và giới hạn bằng token người dùng
    SIM-->>S: Danh mục và giới hạn
    S->>S: Kiểm tra tỉnh, thời lượng và điều chỉnh
    alt Đề xuất chưa hợp lệ
        S-->>C: Hỏi bổ sung hoặc nêu lý do từ chối
        C-->>UI: Phản hồi cần chỉnh
        UI-->>U: Hiển thị hướng dẫn
    else Đề xuất hợp lệ
        S->>D: Lưu tin nhắn với pendingAction PENDING
        S-->>C: Thẻ thông số chờ xác nhận
        C-->>UI: Hiển thị thẻ
        UI-->>U: Chọn Xác nhận hoặc Hủy
        alt Người dùng hủy
            U->>UI: Chọn Hủy
            UI->>C: Yêu cầu hủy thẻ
            C->>S: Kiểm tra chủ sở hữu và trạng thái PENDING
            S->>D: Cập nhật CANCELLED nếu hợp lệ
            S-->>C: Thẻ đã hủy hoặc lỗi trạng thái
            C-->>UI: Cập nhật thẻ
        else Người dùng xác nhận
            U->>UI: Chọn Xác nhận
            UI->>C: Yêu cầu xác nhận thẻ
            C->>S: Kiểm tra lại chủ sở hữu, PENDING và vai trò
            alt Xác nhận không hợp lệ
                S-->>C: Lỗi quyền hoặc trạng thái thẻ
                C-->>UI: Không thực thi lại đề xuất
            else Xác nhận hợp lệ
                S->>SIM: Tạo kịch bản bằng token người dùng
                SIM-->>S: Mã kịch bản hoặc lỗi
                opt Tạo kịch bản thành công
                    S->>SIM: Yêu cầu chạy kịch bản
                    SIM-->>S: Mã phiên hoặc lỗi khởi chạy
                    opt Đã khởi chạy phiên
                        loop Phiên chưa kết thúc và còn thời gian chờ
                            S->>SIM: Lấy trạng thái phiên
                            SIM-->>S: Trạng thái hiện tại
                        end
                        opt Phiên hoàn tất
                            S->>SIM: Lấy kết quả theo tỉnh
                            SIM-->>S: Đường nền và chuỗi kết quả
                        end
                    end
                end
                S->>S: Tạo giải thích, mã phiên đang chạy hoặc lý do lỗi
                S->>D: Lưu thẻ CONFIRMED hoặc FAILED và mã đã tạo
                S-->>C: Tin nhắn đã cập nhật
                C-->>UI: Kết quả xử lý xác nhận
                UI-->>U: Hiển thị kết quả hoặc hướng dẫn theo dõi phiên
            end
        end
    end
```

**Hình 33a: Biểu đồ tuần tự module trao đổi với trợ lý thời tiết — kịch bản đề xuất và xác nhận mô phỏng trên web**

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
actor "Người dùng có quyền mô\nphỏng" as U
participant "«boundary»\nKhung hội thoại trợ lý thời\ntiết trên web" as UI
participant "«control»\nChatController" as C
participant "«control»\nChatService" as S
participant "Repository hội thoại /\nweather_db (Lifeline gộp)" as D
participant "«service»\nsimulation-service" as SIM
U -> UI : Nhập yêu cầu mô phỏng
UI -> C : Gửi tin nhắn kèm JWT
C -> S : Hiểu đề xuất và kiểm tra vai trò
S -> SIM : Lấy tham số và giới hạn bằng token người\ndùng
activate SIM
SIM --> S : Danh mục và giới hạn
deactivate SIM
activate S
S -> S : Kiểm tra tỉnh, thời lượng và điều chỉnh
deactivate S
alt Đề xuất chưa hợp lệ
    S --> C : Hỏi bổ sung hoặc nêu lý do từ chối
    C --> UI : Phản hồi cần chỉnh
    UI --> U : Hiển thị hướng dẫn
else Đề xuất hợp lệ
    S -> D : Lưu tin nhắn với pendingAction PENDING
    S --> C : Thẻ thông số chờ xác nhận
    C --> UI : Hiển thị thẻ
    UI --> U : Chọn Xác nhận hoặc Hủy
    alt Người dùng hủy
        U -> UI : Chọn Hủy
        UI -> C : Yêu cầu hủy thẻ
        C -> S : Kiểm tra chủ sở hữu và trạng thái PENDING
        S -> D : Cập nhật CANCELLED nếu hợp lệ
        S --> C : Thẻ đã hủy hoặc lỗi trạng thái
        C --> UI : Cập nhật thẻ
    else Người dùng xác nhận
        U -> UI : Chọn Xác nhận
        UI -> C : Yêu cầu xác nhận thẻ
        C -> S : Kiểm tra lại chủ sở hữu, PENDING và vai trò
        alt Xác nhận không hợp lệ
            S --> C : Lỗi quyền hoặc trạng thái thẻ
            C --> UI : Không thực thi lại đề xuất
        else Xác nhận hợp lệ
            S -> SIM : Tạo kịch bản bằng token người dùng
            activate SIM
            SIM --> S : Mã kịch bản hoặc lỗi
            deactivate SIM
            opt Tạo kịch bản thành công
                S -> SIM : Yêu cầu chạy kịch bản
                activate SIM
                SIM --> S : Mã phiên hoặc lỗi khởi chạy
                deactivate SIM
                opt Đã khởi chạy phiên
                    loop Phiên chưa kết thúc và còn thời gian chờ
                        S -> SIM : Lấy trạng thái phiên
                        activate SIM
                        SIM --> S : Trạng thái hiện tại
                        deactivate SIM
                    end
                    opt Phiên hoàn tất
                        S -> SIM : Lấy kết quả theo tỉnh
                        activate SIM
                        SIM --> S : Đường nền và chuỗi kết quả
                        deactivate SIM
                    end
                end
            end
            activate S
            S -> S : Tạo giải thích, mã phiên đang chạy hoặc lý\ndo lỗi
            deactivate S
            S -> D : Lưu thẻ CONFIRMED hoặc FAILED và mã đã tạo
            S --> C : Tin nhắn đã cập nhật
            C --> UI : Kết quả xử lý xác nhận
            UI --> U : Hiển thị kết quả hoặc hướng dẫn theo dõi\nphiên
        end
    end
end
@enduml
```

**Kết quả:** Hỏi đáp sử dụng dữ liệu nghiệp vụ; thực thi mô phỏng chỉ diễn ra sau xác nhận hợp lệ và vẫn tuân theo phân quyền của simulation-service. Hai luồng cùng lưu dấu vết trong hội thoại của người dùng.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `ChatbotScreen`, `BodyChatbotWidget`, các bảng lịch sử và thẻ hành động: Màn hình trợ lý riêng trên app. |
| M | **Control** | Xử lý và giao tiếp API phía app | `ChatRepositories`, `ChatService` phía Flutter. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | API chatbot-service | ChatController: hội thoại, tin nhắn và xác nhận/hủy đề xuất. |
| S | **Control** | Nghiệp vụ chatbot-service | ChatServiceImpl điều phối ChatAgent hoặc RuleBasedResponder; SimulationActionRunner xử lý xác nhận mô phỏng. |
| D | **Lifeline thường** | Repository và MongoDB weather_db | ChatConversationRepository và ChatMessageRepository; pendingAction là đối tượng nhúng trong tin nhắn. |
| API | **Lifeline thường, «service»** | Dịch vụ phối hợp | Các dịch vụ dữ liệu của hệ thống, được gọi bằng quyền của người dùng. |
| SIM | **Lifeline thường, «service»** | simulation-service | Tạo và chạy kịch bản, lấy trạng thái và kết quả; app gọi qua chatbot-service trong luồng chat. |

**Mục tiêu và điều kiện trên app:** Người dùng đã đăng nhập và truy cập hội thoại của chính mình. App mở từ Tài khoản, tạo hội thoại trên server ở lần gửi đầu và hiển thị tin nhắn tạm trong khi chờ.

**Kịch bản A trên app — hỏi đáp và quản lý hội thoại**

1. Người dùng mở trợ lý từ Tài khoản trên giao diện trợ lý trên app.
2. Giao diện trợ lý trên app yêu cầu bộ xử lý hội thoại trên app tải hội thoại.
3. Bộ xử lý hội thoại trên app yêu cầu bộ điều khiển `ChatController` lấy danh sách hội thoại.
4. Bộ điều khiển `ChatController` yêu cầu dịch vụ xử lý hội thoại liệt kê hội thoại của tài khoản.
5. Dịch vụ xử lý hội thoại yêu cầu kho dữ liệu đọc hội thoại theo người dùng.
6. Dịch vụ xử lý hội thoại trả danh sách cho bộ điều khiển `ChatController`.
7. Bộ điều khiển `ChatController` trả hội thoại hoặc lỗi cho bộ xử lý hội thoại trên app.
8. Nếu có hội thoại và tải danh sách thành công, bộ xử lý hội thoại trên app yêu cầu bộ điều khiển `ChatController` lấy tin nhắn hội thoại đầu tiên.
9. Bộ điều khiển `ChatController` trả tin nhắn hoặc lỗi cho bộ xử lý hội thoại trên app.
10. Bộ xử lý hội thoại trên app trả tin nhắn, lời chào hoặc lỗi tải cho giao diện trợ lý trên app.
11. Người dùng chọn hội thoại khác hoặc tạo mới trên giao diện trợ lý trên app.
12. Giao diện trợ lý trên app chuyển lựa chọn đến bộ xử lý hội thoại trên app.
13. Nếu chọn hội thoại khác đã có, bộ xử lý hội thoại trên app yêu cầu bộ điều khiển `ChatController` lấy tin nhắn của hội thoại được chọn.
14. Bộ điều khiển `ChatController` trả tin nhắn hoặc lỗi cho bộ xử lý hội thoại trên app.
15. Bộ xử lý hội thoại trên app trả tin nhắn hoặc lỗi tải cho giao diện trợ lý trên app.
16. Nếu chọn tạo mới, bộ xử lý hội thoại trên app xóa mã hội thoại đang chọn và danh sách tin nhắn cục bộ, chưa tạo bản ghi trên server.
17. Người dùng nhập câu hỏi / chọn gợi ý và gửi trên giao diện trợ lý trên app.
18. Giao diện trợ lý trên app chuyển nội dung không rỗng đến bộ xử lý hội thoại trên app.
19. Bộ xử lý hội thoại trên app trả tin nhắn tạm và trạng thái đang trả lời cho giao diện trợ lý trên app.
20. Nếu chưa có mã hội thoại, bộ xử lý hội thoại trên app gửi yêu cầu POST /chat/conversations đến bộ điều khiển `ChatController`.
21. Bộ điều khiển `ChatController` yêu cầu dịch vụ xử lý hội thoại tạo hội thoại theo tài khoản.
22. Dịch vụ xử lý hội thoại yêu cầu kho dữ liệu lưu hội thoại mới.
23. Dịch vụ xử lý hội thoại trả hội thoại cho bộ điều khiển `ChatController`.
24. Bộ điều khiển `ChatController` trả mã hội thoại hoặc lỗi cho bộ xử lý hội thoại trên app.
25. Nếu có mã hội thoại để gửi, bộ xử lý hội thoại trên app chuyển câu hỏi và ngôn ngữ đến bộ điều khiển `ChatController`.
26. Bộ điều khiển `ChatController` yêu cầu dịch vụ xử lý hội thoại xử lý tin nhắn.
27. Dịch vụ xử lý hội thoại yêu cầu kho dữ liệu kiểm tra quyền sở hữu, lưu câu hỏi nếu hợp lệ.
28. Nếu hội thoại không được phép truy cập, dịch vụ xử lý hội thoại trả lỗi quyền sở hữu hoặc không tìm thấy cho bộ điều khiển `ChatController`.
29. Bộ điều khiển `ChatController` trả kết quả lỗi cho bộ xử lý hội thoại trên app.
30. Nếu hội thoại hợp lệ, dịch vụ xử lý hội thoại điều phối agent, dùng luồng luật khi agent không khả dụng.
31. Nếu câu hỏi cần dữ liệu nghiệp vụ và đủ thông tin, dịch vụ xử lý hội thoại yêu cầu các dịch vụ dữ liệu nghiệp vụ lấy số liệu bằng quyền người dùng.
32. Các dịch vụ dữ liệu nghiệp vụ trả dữ liệu hoặc trạng thái thiếu cho dịch vụ xử lý hội thoại.
33. Nếu hội thoại hợp lệ, dịch vụ xử lý hội thoại yêu cầu kho dữ liệu lưu phản hồi và cập nhật hội thoại nếu xử lý thành công.
34. Dịch vụ xử lý hội thoại trả cặp tin nhắn / hội thoại hoặc lỗi cho bộ điều khiển `ChatController`.
35. Bộ điều khiển `ChatController` trả kết quả gửi cho bộ xử lý hội thoại trên app.
36. Nếu gửi thành công, bộ xử lý hội thoại trên app trả phản hồi để giao diện trợ lý trên app thay tin tạm bằng cặp tin nhắn đã lưu, cập nhật lịch sử.
37. Giao diện trợ lý trên app hiển thị phản hồi hoặc thẻ đề xuất.
38. Nếu tạo hội thoại hoặc gửi thất bại, bộ xử lý hội thoại trên app trả phản hồi để giao diện trợ lý trên app bỏ tin tạm, hiển thị lỗi.
39. Giao diện trợ lý trên app phục hồi nội dung nếu ô nhập chưa có câu khác.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Trợ lý trên app
    participant M as «control» ChatRepositories / ChatService Flutter
    participant C as «control» ChatController
    participant S as «control» ChatServiceImpl và thành phần trả lời
    participant D as Repository hội thoại / weather_db
    participant API as «service» Dịch vụ dữ liệu nghiệp vụ
    U->>UI: Mở trợ lý từ Tài khoản
    UI->>M: Tải hội thoại
    M->>C: Lấy danh sách hội thoại
    C->>S: Liệt kê hội thoại của tài khoản
    S->>D: Đọc hội thoại theo người dùng
    S-->>C: Danh sách
    C-->>M: Hội thoại hoặc lỗi
    opt Có hội thoại và tải danh sách thành công
        M->>C: Lấy tin nhắn hội thoại đầu tiên
        C-->>M: Tin nhắn hoặc lỗi
    end
    M-->>UI: Tin nhắn, lời chào hoặc lỗi tải
    U->>UI: Chọn hội thoại khác hoặc tạo mới
    UI->>M: Chuyển lựa chọn hội thoại
    alt Chọn hội thoại khác đã có
        M->>C: Lấy tin nhắn hội thoại được chọn
        C-->>M: Tin nhắn hoặc lỗi
        M-->>UI: Tin nhắn hoặc lỗi tải
    else Chọn tạo mới
        M->>M: Xóa mã hội thoại và tin nhắn cục bộ, chưa tạo bản ghi
    end
    U->>UI: Nhập câu hỏi / chọn gợi ý và gửi
    UI->>M: Gửi nội dung không rỗng
    M-->>UI: Tin nhắn tạm và trạng thái đang trả lời
    opt Chưa có mã hội thoại
        M->>C: POST /chat/conversations
        C->>S: Tạo hội thoại theo tài khoản
        S->>D: Lưu hội thoại mới
        S-->>C: Hội thoại
        C-->>M: Mã hội thoại hoặc lỗi
    end
    opt Có mã hội thoại để gửi
        M->>C: Gửi câu hỏi và ngôn ngữ
        C->>S: Xử lý tin nhắn
        S->>D: Kiểm tra quyền sở hữu, lưu câu hỏi nếu hợp lệ
        alt Hội thoại không được phép truy cập
            S-->>C: Lỗi quyền sở hữu hoặc không tìm thấy
            C-->>M: Kết quả lỗi
        else Hội thoại hợp lệ
            S->>S: Điều phối agent, dùng luồng luật khi agent không khả dụng
            opt Câu hỏi cần dữ liệu nghiệp vụ và đủ thông tin
                S->>API: Lấy số liệu bằng quyền người dùng
                API-->>S: Dữ liệu hoặc trạng thái thiếu
            end
            S->>D: Lưu phản hồi và cập nhật hội thoại nếu xử lý thành công
            S-->>C: Cặp tin nhắn / hội thoại hoặc lỗi
            C-->>M: Kết quả gửi
        end
    end
    alt Gửi thành công
        M-->>UI: Thay tin tạm bằng cặp tin nhắn đã lưu, cập nhật lịch sử
        UI-->>U: Hiển thị phản hồi hoặc thẻ đề xuất
    else Tạo hội thoại hoặc gửi thất bại
        M-->>UI: Bỏ tin tạm, hiển thị lỗi
        UI->>UI: Phục hồi nội dung nếu ô nhập chưa có câu khác
    end
```

**Hình 32b: Biểu đồ tuần tự trao đổi với trợ lý thời tiết trên ứng dụng di động — kịch bản hỏi đáp**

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
participant "«boundary»\nTrợ lý trên app" as UI
participant "«control»\nChatRepositories /\nChatService Flutter" as M
participant "«control»\nChatController" as C
participant "«control»\nChatServiceImpl và thành\nphần trả lời" as S
participant "Repository hội thoại /\nweather_db" as D
participant "«service»\nDịch vụ dữ liệu nghiệp vụ" as API
U -> UI : Mở trợ lý từ Tài khoản
UI -> M : Tải hội thoại
M -> C : Lấy danh sách hội thoại
C -> S : Liệt kê hội thoại của tài khoản
S -> D : Đọc hội thoại theo người dùng
S --> C : Danh sách
C --> M : Hội thoại hoặc lỗi
opt Có hội thoại và tải danh sách thành công
    M -> C : Lấy tin nhắn hội thoại đầu tiên
    activate C
    C --> M : Tin nhắn hoặc lỗi
    deactivate C
end
M --> UI : Tin nhắn, lời chào hoặc lỗi tải
U -> UI : Chọn hội thoại khác hoặc tạo mới
UI -> M : Chuyển lựa chọn hội thoại
alt Chọn hội thoại khác đã có
    M -> C : Lấy tin nhắn hội thoại được chọn
    activate C
    C --> M : Tin nhắn hoặc lỗi
    deactivate C
    M --> UI : Tin nhắn hoặc lỗi tải
else Chọn tạo mới
    activate M
    M -> M : Xóa mã hội thoại và tin nhắn cục bộ, chưa\ntạo bản ghi
    deactivate M
end
U -> UI : Nhập câu hỏi / chọn gợi ý và gửi
UI -> M : Gửi nội dung không rỗng
activate M
M --> UI : Tin nhắn tạm và trạng thái đang trả lời
deactivate M
opt Chưa có mã hội thoại
    M -> C : POST /chat/conversations
    C -> S : Tạo hội thoại theo tài khoản
    S -> D : Lưu hội thoại mới
    S --> C : Hội thoại
    C --> M : Mã hội thoại hoặc lỗi
end
opt Có mã hội thoại để gửi
    M -> C : Gửi câu hỏi và ngôn ngữ
    C -> S : Xử lý tin nhắn
    S -> D : Kiểm tra quyền sở hữu, lưu câu hỏi nếu hợp\nlệ
    alt Hội thoại không được phép truy cập
        S --> C : Lỗi quyền sở hữu hoặc không tìm thấy
        C --> M : Kết quả lỗi
    else Hội thoại hợp lệ
        activate S
        S -> S : Điều phối agent, dùng luồng luật khi agent\nkhông khả dụng
        deactivate S
        opt Câu hỏi cần dữ liệu nghiệp vụ và đủ thông tin
            S -> API : Lấy số liệu bằng quyền người dùng
            activate API
            API --> S : Dữ liệu hoặc trạng thái thiếu
            deactivate API
        end
        S -> D : Lưu phản hồi và cập nhật hội thoại nếu xử\nlý thành công
        S --> C : Cặp tin nhắn / hội thoại hoặc lỗi
        C --> M : Kết quả gửi
    end
end
alt Gửi thành công
    M --> UI : Thay tin tạm bằng cặp tin nhắn đã lưu, cập\nnhật lịch sử
    UI --> U : Hiển thị phản hồi hoặc thẻ đề xuất
else Tạo hội thoại hoặc gửi thất bại
    M --> UI : Bỏ tin tạm, hiển thị lỗi
    activate UI
    UI -> UI : Phục hồi nội dung nếu ô nhập chưa có câu\nkhác
    deactivate UI
end
@enduml
```

**Kịch bản B trên app — xác nhận hoặc hủy đề xuất mô phỏng**

1. Người dùng chọn Xác nhận hoặc Hủy trên giao diện trợ lý trên app.
2. Giao diện trợ lý trên app chuyển thao tác theo hội thoại và mã tin nhắn đến bộ xử lý hội thoại trên app.
3. Bộ xử lý hội thoại trên app trả khóa thao tác của thẻ khi đang gửi cho giao diện trợ lý trên app.
4. Nếu chọn Hủy, bộ xử lý hội thoại trên app yêu cầu bộ điều khiển `ChatController` hủy đề xuất.
5. Bộ điều khiển `ChatController` yêu cầu dịch vụ xử lý hội thoại kiểm tra chủ sở hữu và trạng thái PENDING.
6. Dịch vụ xử lý hội thoại yêu cầu kho dữ liệu cập nhật CANCELLED nếu hợp lệ.
7. Dịch vụ xử lý hội thoại trả tin nhắn đã cập nhật hoặc lỗi cho bộ điều khiển `ChatController`.
8. Bộ điều khiển `ChatController` trả kết quả cho bộ xử lý hội thoại trên app.
9. Nếu chọn Xác nhận, bộ xử lý hội thoại trên app yêu cầu bộ điều khiển `ChatController` xác nhận đề xuất.
10. Bộ điều khiển `ChatController` yêu cầu dịch vụ xử lý hội thoại kiểm tra chủ sở hữu, trạng thái và quyền.
11. Nếu không hợp lệ, dịch vụ xử lý hội thoại trả lỗi quyền / hội thoại / trạng thái cho bộ điều khiển `ChatController`.
12. Bộ điều khiển `ChatController` trả không thực thi đề xuất cho bộ xử lý hội thoại trên app.
13. Nếu hợp lệ, dịch vụ xử lý hội thoại yêu cầu dịch vụ mô phỏng tạo kịch bản bằng token người dùng.
14. Dịch vụ mô phỏng trả mã kịch bản hoặc lỗi cho dịch vụ xử lý hội thoại.
15. Nếu tạo kịch bản thành công, dịch vụ xử lý hội thoại yêu cầu dịch vụ mô phỏng chạy.
16. Dịch vụ mô phỏng trả mã phiên hoặc lỗi cho dịch vụ xử lý hội thoại.
17. Khi phiên chưa kết thúc và còn thời gian chờ backend, dịch vụ xử lý hội thoại yêu cầu dịch vụ mô phỏng lấy trạng thái phiên.
18. Dịch vụ mô phỏng trả trạng thái cho dịch vụ xử lý hội thoại.
19. Nếu phiên hoàn tất, dịch vụ xử lý hội thoại yêu cầu dịch vụ mô phỏng lấy kết quả theo tỉnh.
20. Dịch vụ mô phỏng trả kết quả và dữ liệu nền cho dịch vụ xử lý hội thoại.
21. Nếu hợp lệ, dịch vụ xử lý hội thoại yêu cầu kho dữ liệu lưu tin nhắn cập nhật với kết quả / mã phiên / lý do lỗi.
22. Dịch vụ xử lý hội thoại trả tin nhắn chứa thẻ đã cập nhật cho bộ điều khiển `ChatController`.
23. Bộ điều khiển `ChatController` trả kết quả xác nhận cho bộ xử lý hội thoại trên app.
24. Nếu API trả tin nhắn đã cập nhật, bộ xử lý hội thoại trên app trả phản hồi để giao diện trợ lý trên app thay tin nhắn cũ và mở khóa trạng thái gửi.
25. Giao diện trợ lý trên app hiển thị trạng thái và nội dung, bỏ nút nếu không còn PENDING.
26. Nếu API lỗi hoặc kết nối thất bại, bộ xử lý hội thoại trên app trả phản hồi để giao diện trợ lý trên app mở khóa và hiển thị lỗi thao tác.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền mô phỏng trên app
    participant UI as «boundary» Thẻ đề xuất trong màn hình chat
    participant M as «control» ChatRepositories / ChatService Flutter
    participant C as «control» ChatController
    participant S as «control» ChatService / SimulationActionRunner
    participant D as Repository hội thoại / weather_db
    participant SIM as «service» simulation-service
    Note over U,D: Bắt đầu khi tin nhắn đã có thẻ PENDING từ luồng hỏi đáp
    U->>UI: Chọn Xác nhận hoặc Hủy
    UI->>M: Gửi thao tác theo hội thoại và mã tin nhắn
    M-->>UI: Khóa thao tác của thẻ khi đang gửi
    alt Chọn Hủy
        M->>C: Yêu cầu hủy đề xuất
        C->>S: Kiểm tra chủ sở hữu và trạng thái PENDING
        S->>D: Cập nhật CANCELLED nếu hợp lệ
        S-->>C: Tin nhắn đã cập nhật hoặc lỗi
        C-->>M: Kết quả
    else Chọn Xác nhận
        M->>C: Yêu cầu xác nhận đề xuất
        C->>S: Kiểm tra chủ sở hữu, trạng thái và quyền
        alt Chủ sở hữu, trạng thái PENDING hoặc quyền xác nhận không hợp lệ
            S-->>C: Lỗi quyền / hội thoại / trạng thái
            C-->>M: Không thực thi đề xuất
        else Chủ sở hữu, trạng thái PENDING và quyền xác nhận hợp lệ
            S->>SIM: Tạo kịch bản bằng token người dùng
            SIM-->>S: Mã kịch bản hoặc lỗi
            opt Tạo kịch bản thành công
                S->>SIM: Yêu cầu chạy
                SIM-->>S: Mã phiên hoặc lỗi
                opt Đã tiếp nhận phiên
                    loop Phiên chưa kết thúc và còn thời gian chờ backend
                        S->>SIM: Lấy trạng thái phiên
                        SIM-->>S: Trạng thái
                    end
                    opt Phiên hoàn tất
                        S->>SIM: Lấy kết quả theo tỉnh
                        SIM-->>S: Kết quả và dữ liệu nền
                    end
                end
            end
            S->>D: Lưu tin nhắn cập nhật với kết quả / mã phiên / lý do lỗi
            S-->>C: Tin nhắn chứa thẻ đã cập nhật
            C-->>M: Kết quả xác nhận
        end
    end
    alt API trả tin nhắn đã cập nhật
        M-->>UI: Thay tin nhắn cũ và mở khóa trạng thái gửi
        UI-->>U: Hiển thị trạng thái và nội dung, bỏ nút nếu không còn PENDING
    else API lỗi hoặc kết nối thất bại
        M-->>UI: Mở khóa và hiển thị lỗi thao tác
    end
    Note over UI,M: Không có vòng tự cập nhật tiếp thẻ sau phản hồi xác nhận
    Note over M,SIM: App không gọi API mô phỏng trực tiếp trong luồng chat
```

**Hình 33b: Biểu đồ tuần tự xác nhận hoặc hủy đề xuất mô phỏng trên ứng dụng di động**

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
actor "Người dùng có quyền mô\nphỏng trên app" as U
participant "«boundary»\nThẻ đề xuất trong màn hình\nchat" as UI
participant "«control»\nChatRepositories /\nChatService Flutter" as M
participant "«control»\nChatController" as C
participant "«control»\nChatService /\nSimulationActionRunner" as S
participant "Repository hội thoại /\nweather_db" as D
participant "«service»\nsimulation-service" as SIM
note over U,D : Bắt đầu khi tin nhắn đã có thẻ PENDING từ luồng hỏi đáp
note over U,D : Bắt đầu khi tin nhắn đã có thẻ PENDING từ luồng hỏi đáp
note over U,D : Bắt đầu khi tin nhắn đã có thẻ PENDING từ luồng hỏi đáp
U -> UI : Chọn Xác nhận hoặc Hủy
UI -> M : Gửi thao tác theo hội thoại và mã tin nhắn
activate M
M --> UI : Khóa thao tác của thẻ khi đang gửi
deactivate M
alt Chọn Hủy
    M -> C : Yêu cầu hủy đề xuất
    C -> S : Kiểm tra chủ sở hữu và trạng thái PENDING
    S -> D : Cập nhật CANCELLED nếu hợp lệ
    S --> C : Tin nhắn đã cập nhật hoặc lỗi
    C --> M : Kết quả
else Chọn Xác nhận
    M -> C : Yêu cầu xác nhận đề xuất
    C -> S : Kiểm tra chủ sở hữu, trạng thái và quyền
    alt Chủ sở hữu, trạng thái PENDING hoặc quyền xác nhận không hợp lệ
        S --> C : Lỗi quyền / hội thoại / trạng thái
        C --> M : Không thực thi đề xuất
    else Chủ sở hữu, trạng thái PENDING và quyền xác nhận hợp lệ
        S -> SIM : Tạo kịch bản bằng token người dùng
        activate SIM
        SIM --> S : Mã kịch bản hoặc lỗi
        deactivate SIM
        opt Tạo kịch bản thành công
            S -> SIM : Yêu cầu chạy
            activate SIM
            SIM --> S : Mã phiên hoặc lỗi
            deactivate SIM
            opt Đã tiếp nhận phiên
                loop Phiên chưa kết thúc và còn thời gian chờ backend
                    S -> SIM : Lấy trạng thái phiên
                    activate SIM
                    SIM --> S : Trạng thái
                    deactivate SIM
                end
                opt Phiên hoàn tất
                    S -> SIM : Lấy kết quả theo tỉnh
                    activate SIM
                    SIM --> S : Kết quả và dữ liệu nền
                    deactivate SIM
                end
            end
        end
        S -> D : Lưu tin nhắn cập nhật với kết quả / mã\nphiên / lý do lỗi
        S --> C : Tin nhắn chứa thẻ đã cập nhật
        C --> M : Kết quả xác nhận
    end
end
alt API trả tin nhắn đã cập nhật
    M --> UI : Thay tin nhắn cũ và mở khóa trạng thái gửi
    UI --> U : Hiển thị trạng thái và nội dung, bỏ nút nếu\nkhông còn PENDING
else API lỗi hoặc kết nối thất bại
    M --> UI : Mở khóa và hiển thị lỗi thao tác
end
note over UI,M : Không có vòng tự cập nhật tiếp thẻ sau phản hồi xác nhận
note over M,SIM : App không gọi API mô phỏng trực tiếp trong luồng chat
@enduml
```

**Kết quả trên app:** Màn hình chat riêng của app có vòng đời hội thoại và trạng thái gửi khác khung chat web; backend xử lý dữ liệu nghiệp vụ là phần dùng chung.

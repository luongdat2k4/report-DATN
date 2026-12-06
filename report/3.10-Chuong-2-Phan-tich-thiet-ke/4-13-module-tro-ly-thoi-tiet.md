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
2. Giao diện trợ lý thời tiết gọi hàm "`ChatController.sendMessage(...)`" để gửi tin nhắn kèm JWT.
3. Bộ điều khiển gọi hàm "`ChatService.sendMessage(...)`" để xử lý câu hỏi.
4. Dịch vụ xử lý hội thoại gọi hàm "`ChatConversationRepository.findByIdAndUserId(conversationId, userId)`" để đọc hội thoại theo mã và chủ sở hữu.
5. Kho hội thoại trả hội thoại hoặc kết quả không tìm thấy cho ChatService.
6. Nếu hội thoại không được phép truy cập, ChatService thông báo không tìm thấy hội thoại cho ChatController.
7. ChatController trả phản hồi lỗi về khung hội thoại trợ lý thời tiết.
8. Khung hội thoại trợ lý thời tiết yêu cầu người dùng chọn lại hội thoại.
9. Nếu hội thoại hợp lệ, dịch vụ xử lý hội thoại gọi hàm "`ChatMessageRepository.save(userMessage)`" để lưu tin nhắn USER.
10. Dịch vụ xử lý hội thoại thực hiện lời gọi "`ChatServiceImpl.answer(...)`" để điều phối agent, dùng luồng luật khi agent không khả dụng.
11. Khi cần mô hình ngôn ngữ, dịch vụ xử lý hội thoại gọi các hàm "`LlmClient.chat(...)`" hoặc "`LlmClient.complete(...)`" hoặc "`OllamaClient.chatJson(...)`" để yêu cầu hiểu câu hỏi / chọn công cụ / diễn đạt.
12. Dịch vụ mô hình trả kết quả xử lý hoặc trạng thái không khả dụng cho nhóm điều phối.
13. Dịch vụ xử lý hội thoại thực hiện lời gọi "`AgentToolExecutor.execute(...)`" hoặc "`QueryUnderstanding.understand(message, context)`" để đối chiếu địa danh và thông tin cần thiết.
14. Nếu thiếu thông tin hoặc câu hỏi ngoài phạm vi, dịch vụ xử lý hội thoại thực hiện lời gọi "`ChatAgent.finish(...)`" hoặc "`RuleBasedResponder.askPlace(...)`" hoặc "`RuleBasedResponder.reply(...)`" để tạo câu hỏi bổ sung hoặc hướng dẫn.
15. Nếu có thể truy vấn dữ liệu, dịch vụ xử lý hội thoại gọi các hàm "`WeatherPlatformClient.getHourlyForecast(...)`" hoặc "`WeatherPlatformClient.getDailyForecast(...)`" hoặc "`WeatherPlatformClient.getAirQuality(...)`" hoặc "`WeatherPlatformClient.getAdvisories(...)`" để lấy dữ liệu nghiệp vụ bằng token người dùng.
16. Dịch vụ được gọi trả dữ liệu nguồn hoặc trạng thái thiếu dữ liệu cho ChatService.
17. Dịch vụ xử lý hội thoại thực hiện lời gọi "`AnswerWriter.write(...)`" hoặc "`RuleBasedResponder.answer(...)`" để tạo phản hồi từ dữ liệu thực tế.
18. Dịch vụ xử lý hội thoại gọi các hàm "`ChatMessageRepository.save(assistantMessage)`", "`ChatConversationRepository.save(conversation)`" để lưu ASSISTANT và cập nhật ngữ cảnh hội thoại.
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
    UI->>C: ChatController.sendMessage(...)
    C->>S: ChatService.sendMessage(...)
    S->>D: ChatConversationRepository.findByIdAndUserId(conversationId, userId)
    D-->>S: Hội thoại hoặc không tìm thấy
    alt Hội thoại không được phép truy cập
        S-->>C: Không tìm thấy hội thoại
        C-->>UI: Phản hồi lỗi
        UI-->>U: Yêu cầu chọn lại hội thoại
    else Hội thoại hợp lệ
        S->>D: ChatMessageRepository.save(userMessage)
        S->>S: ChatServiceImpl.answer(...)
        opt Cần mô hình hỗ trợ hiểu câu hỏi
            S->>LLM: LlmClient.chat(...) / LlmClient.complete(...) / OllamaClient.chatJson(...)
            LLM-->>S: Kết quả xử lý hoặc không khả dụng
        end
        S->>S: AgentToolExecutor.execute(...) / QueryUnderstanding.understand(message, context)
        alt Thiếu thông tin hoặc ngoài phạm vi
            S->>S: ChatAgent.finish(...) / RuleBasedResponder.askPlace(...) / RuleBasedResponder.reply(...)
        else Có thể truy vấn dữ liệu
            S->>API: WeatherPlatformClient.getHourlyForecast(...) / WeatherPlatformClient.getDailyForecast(...) / WeatherPlatformClient.getAirQuality(...) / WeatherPlatformClient.getAdvisories(...)
            API-->>S: Dữ liệu nguồn hoặc trạng thái thiếu dữ liệu
            S->>S: AnswerWriter.write(...) / RuleBasedResponder.answer(...)
        end
        S->>D: ChatMessageRepository.save(assistantMessage)#59; ChatConversationRepository.save(conversation)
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
UI -> C : ChatController.sendMessage(...)
C -> S : ChatService.sendMessage(...)
S -> D : ChatConversationRepository.findByIdAndUserId(conversationId, userId)
activate D
D --> S : Hội thoại hoặc không tìm thấy
deactivate D
alt Hội thoại không được phép truy cập
    S --> C : Không tìm thấy hội thoại
    C --> UI : Phản hồi lỗi
    UI --> U : Yêu cầu chọn lại hội thoại
else Hội thoại hợp lệ
    S -> D : ChatMessageRepository.save(userMessage)
    activate S
    S -> S : ChatServiceImpl.answer(...)
    deactivate S
    opt Cần mô hình hỗ trợ hiểu câu hỏi
        S -> LLM : LlmClient.chat(...) /\nLlmClient.complete(...) /\nOllamaClient.chatJson(...)
        activate LLM
        LLM --> S : Kết quả xử lý hoặc không khả dụng
        deactivate LLM
    end
    activate S
    S -> S : AgentToolExecutor.execute(...) /\nQueryUnderstanding.understand(message, context)
    deactivate S
    alt Thiếu thông tin hoặc ngoài phạm vi
        activate S
        S -> S : ChatAgent.finish(...) /\nRuleBasedResponder.askPlace(...) /\nRuleBasedResponder.reply(...)
        deactivate S
    else Có thể truy vấn dữ liệu
        S -> API : WeatherPlatformClient.getHourlyForecast(...) /\nWeatherPlatformClient.getDailyForecast(...) /\nWeatherPlatformClient.getAirQuality(...) /\nWeatherPlatformClient.getAdvisories(...)
        activate API
        API --> S : Dữ liệu nguồn hoặc trạng thái thiếu dữ liệu
        deactivate API
        activate S
        S -> S : AnswerWriter.write(...) /\nRuleBasedResponder.answer(...)
        deactivate S
    end
    S -> D : ChatMessageRepository.save(assistantMessage);\nChatConversationRepository.save(conversation)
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
2. Giao diện trợ lý thời tiết gọi hàm "`ChatController.sendMessage(...)`" để gửi tin nhắn kèm JWT.
3. Bộ điều khiển gọi hàm "`ChatService.sendMessage(...)`" để hiểu đề xuất và kiểm tra vai trò.
4. Dịch vụ xử lý hội thoại gọi các hàm "`WeatherPlatformClient.getSimulationParams(bearerToken)`", "`WeatherPlatformClient.getSimulationLimits(bearerToken)`" để lấy tham số và giới hạn bằng token người dùng.
5. simulation-service trả danh mục tham số và giới hạn cho ChatService.
6. Dịch vụ xử lý hội thoại thực hiện lời gọi "`SimulationProposer.propose(...)`" để kiểm tra tỉnh, thời lượng và điều chỉnh.
7. Nếu đề xuất chưa hợp lệ, ChatService trả câu hỏi bổ sung hoặc lý do từ chối cho ChatController.
8. ChatController trả phản hồi cần chỉnh về khung hội thoại trợ lý thời tiết.
9. Khung hội thoại trợ lý thời tiết hiển thị hướng dẫn cho người dùng.
10. Nếu đề xuất hợp lệ, dịch vụ xử lý hội thoại gọi hàm "`ChatMessageRepository.save(assistantMessage)`" để lưu tin nhắn với pendingAction PENDING.
11. ChatService trả thẻ thông số chờ xác nhận cho ChatController.
12. ChatController chuyển thẻ về khung hội thoại trợ lý thời tiết để hiển thị.
13. Khung hội thoại trợ lý thời tiết hiển thị lựa chọn Xác nhận hoặc Hủy cho người dùng.
14. Nếu quyết định hủy, người dùng chọn Hủy trong khung hội thoại trợ lý thời tiết.
15. Giao diện trợ lý thời tiết gọi hàm "`ChatController.cancelAction(...)`" để yêu cầu hủy thẻ.
16. Bộ điều khiển gọi hàm "`ChatService.cancelAction(...)`" để kiểm tra chủ sở hữu và trạng thái PENDING.
17. Dịch vụ xử lý hội thoại gọi các hàm "`ChatMessageRepository.save(message)`", "`ChatConversationRepository.save(conversation)`" để cập nhật CANCELLED nếu hợp lệ.
18. ChatService trả thẻ đã hủy hoặc lỗi trạng thái cho ChatController.
19. ChatController trả thông tin cập nhật thẻ về khung hội thoại trợ lý thời tiết.
20. Nếu quyết định thực thi, người dùng chọn Xác nhận trong khung hội thoại trợ lý thời tiết.
21. Giao diện trợ lý thời tiết gọi hàm "`ChatController.confirmAction(...)`" để yêu cầu xác nhận thẻ.
22. Bộ điều khiển gọi hàm "`ChatService.confirmAction(...)`" để kiểm tra lại chủ sở hữu, PENDING và vai trò.
23. Nếu xác nhận không hợp lệ, ChatService trả lỗi quyền hoặc trạng thái thẻ cho ChatController.
24. ChatController trả phản hồi không thực thi lại đề xuất về khung hội thoại trợ lý thời tiết.
25. Nếu xác nhận hợp lệ, dịch vụ xử lý hội thoại gọi hàm "`WeatherPlatformClient.createScenario(payload, bearerToken)`" để tạo kịch bản bằng token người dùng.
26. simulation-service trả mã kịch bản hoặc lỗi cho ChatService.
27. Nếu tạo kịch bản thành công, dịch vụ xử lý hội thoại gọi hàm "`WeatherPlatformClient.runScenario(scenarioId, note, bearerToken)`" để yêu cầu chạy kịch bản.
28. simulation-service trả mã phiên hoặc lỗi khởi chạy cho ChatService.
29. Nếu đã khởi chạy phiên, dịch vụ xử lý hội thoại gọi hàm "`WeatherPlatformClient.getSession(sessionId, bearerToken)`" để lấy trạng thái phiên.
30. simulation-service trả trạng thái hiện tại cho ChatService ở mỗi lần kiểm tra.
31. Nếu phiên hoàn tất, dịch vụ xử lý hội thoại gọi hàm "`WeatherPlatformClient.getSessionRegionResults(sessionId, regionCode, bearerToken)`" để lấy kết quả theo tỉnh.
32. simulation-service trả đường nền và chuỗi kết quả cho ChatService.
33. Dịch vụ xử lý hội thoại thực hiện các lời gọi "`message.setContent(content)`", "`action.setStatus(status)`" để tạo giải thích, mã phiên đang chạy hoặc lý do lỗi.
34. Dịch vụ xử lý hội thoại gọi các hàm "`ChatMessageRepository.save(message)`", "`ChatConversationRepository.save(conversation)`" để lưu thẻ CONFIRMED hoặc FAILED và mã đã tạo.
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
    UI->>C: ChatController.sendMessage(...)
    C->>S: ChatService.sendMessage(...)
    S->>SIM: WeatherPlatformClient.getSimulationParams(bearerToken)#59; WeatherPlatformClient.getSimulationLimits(bearerToken)
    SIM-->>S: Danh mục và giới hạn
    S->>S: SimulationProposer.propose(...)
    alt Đề xuất chưa hợp lệ
        S-->>C: Hỏi bổ sung hoặc nêu lý do từ chối
        C-->>UI: Phản hồi cần chỉnh
        UI-->>U: Hiển thị hướng dẫn
    else Đề xuất hợp lệ
        S->>D: ChatMessageRepository.save(assistantMessage)
        S-->>C: Thẻ thông số chờ xác nhận
        C-->>UI: Hiển thị thẻ
        UI-->>U: Chọn Xác nhận hoặc Hủy
        alt Người dùng hủy
            U->>UI: Chọn Hủy
            UI->>C: ChatController.cancelAction(...)
            C->>S: ChatService.cancelAction(...)
            S->>D: ChatMessageRepository.save(message)#59; ChatConversationRepository.save(conversation)
            S-->>C: Thẻ đã hủy hoặc lỗi trạng thái
            C-->>UI: Cập nhật thẻ
        else Người dùng xác nhận
            U->>UI: Chọn Xác nhận
            UI->>C: ChatController.confirmAction(...)
            C->>S: ChatService.confirmAction(...)
            alt Xác nhận không hợp lệ
                S-->>C: Lỗi quyền hoặc trạng thái thẻ
                C-->>UI: Không thực thi lại đề xuất
            else Xác nhận hợp lệ
                S->>SIM: WeatherPlatformClient.createScenario(payload, bearerToken)
                SIM-->>S: Mã kịch bản hoặc lỗi
                opt Tạo kịch bản thành công
                    S->>SIM: WeatherPlatformClient.runScenario(scenarioId, note, bearerToken)
                    SIM-->>S: Mã phiên hoặc lỗi khởi chạy
                    opt Đã khởi chạy phiên
                        loop Phiên chưa kết thúc và còn thời gian chờ
                            S->>SIM: WeatherPlatformClient.getSession(sessionId, bearerToken)
                            SIM-->>S: Trạng thái hiện tại
                        end
                        opt Phiên hoàn tất
                            S->>SIM: WeatherPlatformClient.getSessionRegionResults(sessionId, regionCode, bearerToken)
                            SIM-->>S: Đường nền và chuỗi kết quả
                        end
                    end
                end
                S->>S: message.setContent(content)#59; action.setStatus(status)
                S->>D: ChatMessageRepository.save(message)#59; ChatConversationRepository.save(conversation)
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
UI -> C : ChatController.sendMessage(...)
C -> S : ChatService.sendMessage(...)
S -> SIM : WeatherPlatformClient.getSimulationParams(bearerToken);\nWeatherPlatformClient.getSimulationLimits(bearerToken)
activate SIM
SIM --> S : Danh mục và giới hạn
deactivate SIM
activate S
S -> S : SimulationProposer.propose(...)
deactivate S
alt Đề xuất chưa hợp lệ
    S --> C : Hỏi bổ sung hoặc nêu lý do từ chối
    C --> UI : Phản hồi cần chỉnh
    UI --> U : Hiển thị hướng dẫn
else Đề xuất hợp lệ
    S -> D : ChatMessageRepository.save(assistantMessage)
    S --> C : Thẻ thông số chờ xác nhận
    C --> UI : Hiển thị thẻ
    UI --> U : Chọn Xác nhận hoặc Hủy
    alt Người dùng hủy
        U -> UI : Chọn Hủy
        UI -> C : ChatController.cancelAction(...)
        C -> S : ChatService.cancelAction(...)
        S -> D : ChatMessageRepository.save(message);\nChatConversationRepository.save(conversation)
        S --> C : Thẻ đã hủy hoặc lỗi trạng thái
        C --> UI : Cập nhật thẻ
    else Người dùng xác nhận
        U -> UI : Chọn Xác nhận
        UI -> C : ChatController.confirmAction(...)
        C -> S : ChatService.confirmAction(...)
        alt Xác nhận không hợp lệ
            S --> C : Lỗi quyền hoặc trạng thái thẻ
            C --> UI : Không thực thi lại đề xuất
        else Xác nhận hợp lệ
            S -> SIM : WeatherPlatformClient.createScenario(payload, bearerToken)
            activate SIM
            SIM --> S : Mã kịch bản hoặc lỗi
            deactivate SIM
            opt Tạo kịch bản thành công
                S -> SIM : WeatherPlatformClient.runScenario(scenarioId, note, bearerToken)
                activate SIM
                SIM --> S : Mã phiên hoặc lỗi khởi chạy
                deactivate SIM
                opt Đã khởi chạy phiên
                    loop Phiên chưa kết thúc và còn thời gian chờ
                        S -> SIM : WeatherPlatformClient.getSession(sessionId, bearerToken)
                        activate SIM
                        SIM --> S : Trạng thái hiện tại
                        deactivate SIM
                    end
                    opt Phiên hoàn tất
                        S -> SIM : WeatherPlatformClient.getSessionRegionResults(sessionId, regionCode, bearerToken)
                        activate SIM
                        SIM --> S : Đường nền và chuỗi kết quả
                        deactivate SIM
                    end
                end
            end
            activate S
            S -> S : message.setContent(content);\naction.setStatus(status)
            deactivate S
            S -> D : ChatMessageRepository.save(message);\nChatConversationRepository.save(conversation)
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
2. Giao diện trợ lý thời tiết trên app gọi hàm "`ChatRepositories.init()`" để tải hội thoại.
3. Bộ xử lý trợ lý thời tiết trên app gọi hàm "`ChatController.listConversations(authentication)`" để lấy danh sách hội thoại.
4. Bộ điều khiển gọi hàm "`ChatService.listConversations(userId)`" để liệt kê hội thoại của tài khoản.
5. Dịch vụ xử lý hội thoại gọi hàm "`ChatConversationRepository.findByUserIdOrderByUpdatedAtDesc(userId)`" để đọc hội thoại theo người dùng.
6. Dịch vụ xử lý hội thoại trả danh sách cho bộ điều khiển "`ChatController`".
7. Bộ điều khiển "`ChatController`" trả hội thoại hoặc lỗi cho bộ xử lý hội thoại trên app.
8. Nếu có hội thoại và tải danh sách thành công, bộ xử lý trợ lý thời tiết trên app gọi hàm "`ChatController.getMessages(...)`" để lấy tin nhắn hội thoại đầu tiên.
9. Bộ điều khiển "`ChatController`" trả tin nhắn hoặc lỗi cho bộ xử lý hội thoại trên app.
10. Bộ xử lý hội thoại trên app trả tin nhắn, lời chào hoặc lỗi tải cho giao diện trợ lý trên app.
11. Người dùng chọn hội thoại khác hoặc tạo mới trên giao diện trợ lý trên app.
12. Giao diện trợ lý thời tiết trên app gọi các hàm "`ChatRepositories.select(id)`" hoặc "`ChatRepositories.newConversation()`" để chuyển lựa chọn hội thoại.
13. Nếu chọn hội thoại khác đã có, bộ xử lý trợ lý thời tiết trên app gọi hàm "`ChatController.getMessages(...)`" để lấy tin nhắn hội thoại được chọn.
14. Bộ điều khiển "`ChatController`" trả tin nhắn hoặc lỗi cho bộ xử lý hội thoại trên app.
15. Bộ xử lý hội thoại trên app trả tin nhắn hoặc lỗi tải cho giao diện trợ lý trên app.
16. Nếu chọn tạo mới, bộ xử lý trợ lý thời tiết trên app thực hiện phép gán "`activeId = null`", "`messages = []`" để xóa mã hội thoại và tin nhắn cục bộ, chưa tạo bản ghi.
17. Người dùng nhập câu hỏi / chọn gợi ý và gửi trên giao diện trợ lý trên app.
18. Giao diện trợ lý thời tiết trên app gọi hàm "`ChatRepositories.send(text)`" để gửi nội dung không rỗng.
19. Bộ xử lý hội thoại trên app trả tin nhắn tạm và trạng thái đang trả lời cho giao diện trợ lý trên app.
20. Nếu chưa có mã hội thoại, bộ xử lý trợ lý thời tiết trên app gọi hàm "`ChatController.createConversation(...)`" để tạo hội thoại theo tài khoản.
21. Bộ điều khiển gọi hàm "`ChatService.createConversation(userId, request)`" để tạo hội thoại theo tài khoản.
22. Dịch vụ xử lý hội thoại gọi hàm "`ChatConversationRepository.save(conversation)`" để lưu hội thoại mới.
23. Dịch vụ xử lý hội thoại trả hội thoại cho bộ điều khiển "`ChatController`".
24. Bộ điều khiển "`ChatController`" trả mã hội thoại hoặc lỗi cho bộ xử lý hội thoại trên app.
25. Nếu có mã hội thoại để gửi, bộ xử lý trợ lý thời tiết trên app gọi hàm "`ChatController.sendMessage(...)`" để gửi câu hỏi và ngôn ngữ.
26. Bộ điều khiển gọi hàm "`ChatService.sendMessage(...)`" để xử lý tin nhắn.
27. Dịch vụ xử lý hội thoại gọi các hàm "`ChatConversationRepository.findByIdAndUserId(conversationId, userId)`", "`ChatMessageRepository.save(userMessage)`" để kiểm tra quyền sở hữu, lưu câu hỏi nếu hợp lệ.
28. Nếu hội thoại không được phép truy cập, dịch vụ xử lý hội thoại trả lỗi quyền sở hữu hoặc không tìm thấy cho bộ điều khiển "`ChatController`".
29. Bộ điều khiển "`ChatController`" trả kết quả lỗi cho bộ xử lý hội thoại trên app.
30. Nếu hội thoại hợp lệ, dịch vụ xử lý hội thoại thực hiện lời gọi "`ChatServiceImpl.answer(...)`" để điều phối agent, dùng luồng luật khi agent không khả dụng.
31. Nếu câu hỏi cần dữ liệu nghiệp vụ và đủ thông tin, dịch vụ xử lý hội thoại gọi các hàm "`WeatherPlatformClient.getHourlyForecast(...)`" hoặc "`WeatherPlatformClient.getDailyForecast(...)`" hoặc "`WeatherPlatformClient.getAirQuality(...)`" hoặc "`WeatherPlatformClient.getAdvisories(...)`" để lấy số liệu bằng quyền người dùng.
32. Các dịch vụ dữ liệu nghiệp vụ trả dữ liệu hoặc trạng thái thiếu cho dịch vụ xử lý hội thoại.
33. Nếu hội thoại hợp lệ, dịch vụ xử lý hội thoại gọi các hàm "`ChatMessageRepository.save(assistantMessage)`", "`ChatConversationRepository.save(conversation)`" để lưu phản hồi và cập nhật hội thoại nếu xử lý thành công.
34. Dịch vụ xử lý hội thoại trả cặp tin nhắn / hội thoại hoặc lỗi cho bộ điều khiển "`ChatController`".
35. Bộ điều khiển "`ChatController`" trả kết quả gửi cho bộ xử lý hội thoại trên app.
36. Nếu gửi thành công, bộ xử lý hội thoại trên app trả phản hồi để giao diện trợ lý trên app thay tin tạm bằng cặp tin nhắn đã lưu, cập nhật lịch sử.
37. Giao diện trợ lý trên app hiển thị phản hồi hoặc thẻ đề xuất.
38. Nếu tạo hội thoại hoặc gửi thất bại, bộ xử lý hội thoại trên app trả phản hồi để giao diện trợ lý trên app bỏ tin tạm, hiển thị lỗi.
39. Giao diện trợ lý thời tiết trên app thực hiện phép gán "`_controller.text = text`" để phục hồi nội dung khi ô nhập chưa có câu khác.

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
    UI->>M: ChatRepositories.init()
    M->>C: ChatController.listConversations(authentication)
    C->>S: ChatService.listConversations(userId)
    S->>D: ChatConversationRepository.findByUserIdOrderByUpdatedAtDesc(userId)
    S-->>C: Danh sách
    C-->>M: Hội thoại hoặc lỗi
    opt Có hội thoại và tải danh sách thành công
        M->>C: ChatController.getMessages(...)
        C-->>M: Tin nhắn hoặc lỗi
    end
    M-->>UI: Tin nhắn, lời chào hoặc lỗi tải
    U->>UI: Chọn hội thoại khác hoặc tạo mới
    UI->>M: ChatRepositories.select(id) / ChatRepositories.newConversation()
    alt Chọn hội thoại khác đã có
        M->>C: ChatController.getMessages(...)
        C-->>M: Tin nhắn hoặc lỗi
        M-->>UI: Tin nhắn hoặc lỗi tải
    else Chọn tạo mới
        M->>M: activeId = null#59; messages = []
    end
    U->>UI: Nhập câu hỏi / chọn gợi ý và gửi
    UI->>M: ChatRepositories.send(text)
    M-->>UI: Tin nhắn tạm và trạng thái đang trả lời
    opt Chưa có mã hội thoại
        M->>C: ChatController.createConversation(...)
        C->>S: ChatService.createConversation(userId, request)
        S->>D: ChatConversationRepository.save(conversation)
        S-->>C: Hội thoại
        C-->>M: Mã hội thoại hoặc lỗi
    end
    opt Có mã hội thoại để gửi
        M->>C: ChatController.sendMessage(...)
        C->>S: ChatService.sendMessage(...)
        S->>D: ChatConversationRepository.findByIdAndUserId(conversationId, userId)#59; ChatMessageRepository.save(userMessage)
        alt Hội thoại không được phép truy cập
            S-->>C: Lỗi quyền sở hữu hoặc không tìm thấy
            C-->>M: Kết quả lỗi
        else Hội thoại hợp lệ
            S->>S: ChatServiceImpl.answer(...)
            opt Câu hỏi cần dữ liệu nghiệp vụ và đủ thông tin
                S->>API: WeatherPlatformClient.getHourlyForecast(...) / WeatherPlatformClient.getDailyForecast(...) / WeatherPlatformClient.getAirQuality(...) / WeatherPlatformClient.getAdvisories(...)
                API-->>S: Dữ liệu hoặc trạng thái thiếu
            end
            S->>D: ChatMessageRepository.save(assistantMessage)#59; ChatConversationRepository.save(conversation)
            S-->>C: Cặp tin nhắn / hội thoại hoặc lỗi
            C-->>M: Kết quả gửi
        end
    end
    alt Gửi thành công
        M-->>UI: Thay tin tạm bằng cặp tin nhắn đã lưu, cập nhật lịch sử
        UI-->>U: Hiển thị phản hồi hoặc thẻ đề xuất
    else Tạo hội thoại hoặc gửi thất bại
        M-->>UI: Bỏ tin tạm, hiển thị lỗi
        UI->>UI: _controller.text = text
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
UI -> M : ChatRepositories.init()
M -> C : ChatController.listConversations(authentication)
C -> S : ChatService.listConversations(userId)
S -> D : ChatConversationRepository.findByUserIdOrderByUpdatedAtDesc(userId)
S --> C : Danh sách
C --> M : Hội thoại hoặc lỗi
opt Có hội thoại và tải danh sách thành công
    M -> C : ChatController.getMessages(...)
    activate C
    C --> M : Tin nhắn hoặc lỗi
    deactivate C
end
M --> UI : Tin nhắn, lời chào hoặc lỗi tải
U -> UI : Chọn hội thoại khác hoặc tạo mới
UI -> M : ChatRepositories.select(id) /\nChatRepositories.newConversation()
alt Chọn hội thoại khác đã có
    M -> C : ChatController.getMessages(...)
    activate C
    C --> M : Tin nhắn hoặc lỗi
    deactivate C
    M --> UI : Tin nhắn hoặc lỗi tải
else Chọn tạo mới
    activate M
    M -> M : activeId = null;\nmessages = []
    deactivate M
end
U -> UI : Nhập câu hỏi / chọn gợi ý và gửi
UI -> M : ChatRepositories.send(text)
activate M
M --> UI : Tin nhắn tạm và trạng thái đang trả lời
deactivate M
opt Chưa có mã hội thoại
    M -> C : ChatController.createConversation(...)
    C -> S : ChatService.createConversation(userId, request)
    S -> D : ChatConversationRepository.save(conversation)
    S --> C : Hội thoại
    C --> M : Mã hội thoại hoặc lỗi
end
opt Có mã hội thoại để gửi
    M -> C : ChatController.sendMessage(...)
    C -> S : ChatService.sendMessage(...)
    S -> D : ChatConversationRepository.findByIdAndUserId(conversationId, userId);\nChatMessageRepository.save(userMessage)
    alt Hội thoại không được phép truy cập
        S --> C : Lỗi quyền sở hữu hoặc không tìm thấy
        C --> M : Kết quả lỗi
    else Hội thoại hợp lệ
        activate S
        S -> S : ChatServiceImpl.answer(...)
        deactivate S
        opt Câu hỏi cần dữ liệu nghiệp vụ và đủ thông tin
            S -> API : WeatherPlatformClient.getHourlyForecast(...) /\nWeatherPlatformClient.getDailyForecast(...) /\nWeatherPlatformClient.getAirQuality(...) /\nWeatherPlatformClient.getAdvisories(...)
            activate API
            API --> S : Dữ liệu hoặc trạng thái thiếu
            deactivate API
        end
        S -> D : ChatMessageRepository.save(assistantMessage);\nChatConversationRepository.save(conversation)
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
    UI -> UI : _controller.text = text
    deactivate UI
end
@enduml
```

**Kịch bản B trên app — xác nhận hoặc hủy đề xuất mô phỏng**

1. Người dùng chọn Xác nhận hoặc Hủy trên giao diện trợ lý trên app.
2. Giao diện trợ lý thời tiết trên app gọi các hàm "`ChatRepositories.confirm(messageId)`" hoặc "`ChatRepositories.cancel(messageId)`" để gửi thao tác theo hội thoại và mã tin nhắn.
3. Bộ xử lý hội thoại trên app trả khóa thao tác của thẻ khi đang gửi cho giao diện trợ lý trên app.
4. Nếu chọn Hủy, bộ xử lý trợ lý thời tiết trên app gọi hàm "`ChatController.cancelAction(...)`" để yêu cầu hủy đề xuất.
5. Bộ điều khiển gọi hàm "`ChatService.cancelAction(...)`" để kiểm tra chủ sở hữu và trạng thái PENDING.
6. Dịch vụ xử lý hội thoại gọi các hàm "`ChatMessageRepository.save(message)`", "`ChatConversationRepository.save(conversation)`" để cập nhật CANCELLED nếu hợp lệ.
7. Dịch vụ xử lý hội thoại trả tin nhắn đã cập nhật hoặc lỗi cho bộ điều khiển "`ChatController`".
8. Bộ điều khiển "`ChatController`" trả kết quả cho bộ xử lý hội thoại trên app.
9. Nếu chọn Xác nhận, bộ xử lý trợ lý thời tiết trên app gọi hàm "`ChatController.confirmAction(...)`" để yêu cầu xác nhận đề xuất.
10. Bộ điều khiển gọi hàm "`ChatService.confirmAction(...)`" để kiểm tra chủ sở hữu, trạng thái và quyền.
11. Nếu không hợp lệ, dịch vụ xử lý hội thoại trả lỗi quyền / hội thoại / trạng thái cho bộ điều khiển "`ChatController`".
12. Bộ điều khiển "`ChatController`" trả không thực thi đề xuất cho bộ xử lý hội thoại trên app.
13. Nếu hợp lệ, dịch vụ xử lý hội thoại gọi hàm "`WeatherPlatformClient.createScenario(payload, bearerToken)`" để tạo kịch bản bằng token người dùng.
14. Dịch vụ mô phỏng trả mã kịch bản hoặc lỗi cho dịch vụ xử lý hội thoại.
15. Nếu tạo kịch bản thành công, dịch vụ xử lý hội thoại gọi hàm "`WeatherPlatformClient.runScenario(scenarioId, note, bearerToken)`" để yêu cầu chạy.
16. Dịch vụ mô phỏng trả mã phiên hoặc lỗi cho dịch vụ xử lý hội thoại.
17. Khi phiên chưa kết thúc và còn thời gian chờ backend, dịch vụ xử lý hội thoại gọi hàm "`WeatherPlatformClient.getSession(sessionId, bearerToken)`" để lấy trạng thái phiên.
18. Dịch vụ mô phỏng trả trạng thái cho dịch vụ xử lý hội thoại.
19. Nếu phiên hoàn tất, dịch vụ xử lý hội thoại gọi hàm "`WeatherPlatformClient.getSessionRegionResults(sessionId, regionCode, bearerToken)`" để lấy kết quả theo tỉnh.
20. Dịch vụ mô phỏng trả kết quả và dữ liệu nền cho dịch vụ xử lý hội thoại.
21. Nếu hợp lệ, dịch vụ xử lý hội thoại gọi các hàm "`ChatMessageRepository.save(message)`", "`ChatConversationRepository.save(conversation)`" để lưu tin nhắn cập nhật với kết quả / mã phiên / lý do lỗi.
22. Dịch vụ xử lý hội thoại trả tin nhắn chứa thẻ đã cập nhật cho bộ điều khiển "`ChatController`".
23. Bộ điều khiển "`ChatController`" trả kết quả xác nhận cho bộ xử lý hội thoại trên app.
24. Nếu bộ điều khiển trả tin nhắn đã cập nhật, bộ xử lý hội thoại trên app trả phản hồi để giao diện trợ lý trên app thay tin nhắn cũ và mở khóa trạng thái gửi.
25. Giao diện trợ lý trên app hiển thị trạng thái và nội dung, bỏ nút nếu không còn PENDING.
26. Nếu bộ điều khiển lỗi hoặc kết nối thất bại, bộ xử lý hội thoại trên app trả phản hồi để giao diện trợ lý trên app mở khóa và hiển thị lỗi thao tác.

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
    UI->>M: ChatRepositories.confirm(messageId) / ChatRepositories.cancel(messageId)
    M-->>UI: Khóa thao tác của thẻ khi đang gửi
    alt Chọn Hủy
        M->>C: ChatController.cancelAction(...)
        C->>S: ChatService.cancelAction(...)
        S->>D: ChatMessageRepository.save(message)#59; ChatConversationRepository.save(conversation)
        S-->>C: Tin nhắn đã cập nhật hoặc lỗi
        C-->>M: Kết quả
    else Chọn Xác nhận
        M->>C: ChatController.confirmAction(...)
        C->>S: ChatService.confirmAction(...)
        alt Chủ sở hữu, trạng thái PENDING hoặc quyền xác nhận không hợp lệ
            S-->>C: Lỗi quyền / hội thoại / trạng thái
            C-->>M: Không thực thi đề xuất
        else Chủ sở hữu, trạng thái PENDING và quyền xác nhận hợp lệ
            S->>SIM: WeatherPlatformClient.createScenario(payload, bearerToken)
            SIM-->>S: Mã kịch bản hoặc lỗi
            opt Tạo kịch bản thành công
                S->>SIM: WeatherPlatformClient.runScenario(scenarioId, note, bearerToken)
                SIM-->>S: Mã phiên hoặc lỗi
                opt Đã tiếp nhận phiên
                    loop Phiên chưa kết thúc và còn thời gian chờ backend
                        S->>SIM: WeatherPlatformClient.getSession(sessionId, bearerToken)
                        SIM-->>S: Trạng thái
                    end
                    opt Phiên hoàn tất
                        S->>SIM: WeatherPlatformClient.getSessionRegionResults(sessionId, regionCode, bearerToken)
                        SIM-->>S: Kết quả và dữ liệu nền
                    end
                end
            end
            S->>D: ChatMessageRepository.save(message)#59; ChatConversationRepository.save(conversation)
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
U -> UI : Chọn Xác nhận hoặc Hủy
UI -> M : ChatRepositories.confirm(messageId) /\nChatRepositories.cancel(messageId)
activate M
M --> UI : Khóa thao tác của thẻ khi đang gửi
deactivate M
alt Chọn Hủy
    M -> C : ChatController.cancelAction(...)
    C -> S : ChatService.cancelAction(...)
    S -> D : ChatMessageRepository.save(message);\nChatConversationRepository.save(conversation)
    S --> C : Tin nhắn đã cập nhật hoặc lỗi
    C --> M : Kết quả
else Chọn Xác nhận
    M -> C : ChatController.confirmAction(...)
    C -> S : ChatService.confirmAction(...)
    alt Chủ sở hữu, trạng thái PENDING hoặc quyền xác nhận không hợp lệ
        S --> C : Lỗi quyền / hội thoại / trạng thái
        C --> M : Không thực thi đề xuất
    else Chủ sở hữu, trạng thái PENDING và quyền xác nhận hợp lệ
        S -> SIM : WeatherPlatformClient.createScenario(payload, bearerToken)
        activate SIM
        SIM --> S : Mã kịch bản hoặc lỗi
        deactivate SIM
        opt Tạo kịch bản thành công
            S -> SIM : WeatherPlatformClient.runScenario(scenarioId, note, bearerToken)
            activate SIM
            SIM --> S : Mã phiên hoặc lỗi
            deactivate SIM
            opt Đã tiếp nhận phiên
                loop Phiên chưa kết thúc và còn thời gian chờ backend
                    S -> SIM : WeatherPlatformClient.getSession(sessionId, bearerToken)
                    activate SIM
                    SIM --> S : Trạng thái
                    deactivate SIM
                end
                opt Phiên hoàn tất
                    S -> SIM : WeatherPlatformClient.getSessionRegionResults(sessionId, regionCode, bearerToken)
                    activate SIM
                    SIM --> S : Kết quả và dữ liệu nền
                    deactivate SIM
                end
            end
        end
        S -> D : ChatMessageRepository.save(message);\nChatConversationRepository.save(conversation)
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

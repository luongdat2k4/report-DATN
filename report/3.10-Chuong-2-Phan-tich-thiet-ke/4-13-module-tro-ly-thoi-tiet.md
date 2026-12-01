### 4.13. Module trao đổi với trợ lý thời tiết

Chức năng tại mục 2.13 được trình bày bằng hai kịch bản: hỏi đáp dữ liệu thời tiết và đề xuất, xác nhận mô phỏng. Hai kịch bản dùng chung hội thoại của tài khoản nhưng có điều kiện phân quyền và tác động dữ liệu khác nhau.

**Phạm vi đối chiếu với use case:** Hai hình chi tiết hóa luồng hỏi đáp chính và luồng thay thế đề xuất/chạy mô phỏng của mục 2.13. Chuỗi hỏi đáp bắt đầu sau khi đã chọn hoặc tạo hội thoại; tạo, liệt kê và xóa hội thoại không được vẽ riêng. Hình xác nhận mô phỏng xét người dùng đã có quyền nghiên cứu hoặc quản trị, sau đó kiểm tra lại quyền ở bước xác nhận. Đề xuất mới chưa tạo kịch bản; chỉ xác nhận hợp lệ mới được thực thi.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Khung hội thoại trợ lý thời tiết: phần chọn hội thoại, nhập câu hỏi, hiển thị phản hồi và thẻ đề xuất mô phỏng với nút Xác nhận hoặc Hủy; hiển thị kết quả hoặc hướng dẫn theo dõi phiên. |
| C | **Control** | Tầng API của `chatbot-service` | `ChatController`: hội thoại, tin nhắn và xác nhận/hủy đề xuất. |
| S | **Control** | Tầng nghiệp vụ và thành phần hỗ trợ của `chatbot-service` | `ChatService` (thực thi `ChatServiceImpl`), phối hợp `QueryUnderstanding`, `IntentFallbackParser`, `ProvinceGazetteer`, `ReplyComposer`, `WeatherReplyBuilder`. Đây là nhóm xử lý được gộp thành một đường sống. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `chatbot-service` và MongoDB `weather_db` | `ChatConversationRepository` → `chat_conversations`; `ChatMessageRepository` → `chat_messages`. `pendingAction` chứa `PendingSimulationAction` là đối tượng nhúng trong tin nhắn, không phải collection riêng. Việc đối chiếu địa danh còn dùng `AdministrativeProvinceRepository` trên `administrative_boundaries`, được lược giản ở đường sống nhận diện. |
| LLM | **Lifeline thường**, ghi `«service»` | Tiến trình Ollama, được gọi qua `OllamaClient` | Phục vụ mô hình `qwen2.5:3b` để hỗ trợ hiểu câu hỏi; không chứa lịch sử MongoDB và không cung cấp số liệu thời tiết thay cho các API nghiệp vụ. |
| API | **Lifeline thường**, ghi `«service»` | Các dịch vụ `service1` và `service2` của hệ thống | `WeatherPlatformClient` gọi API thời tiết, AQI và cảnh báo; mỗi dịch vụ có các tầng xử lý và repository riêng. Tên API ở đây là dịch vụ phối hợp, khác với C là ChatController. |
| SIM | **Lifeline thường**, ghi `«service»` | Dịch vụ `simulation-service` của hệ thống | `WeatherPlatformClient` gọi danh mục tham số/giới hạn, tạo kịch bản, chạy, lấy trạng thái và kết quả bằng token người dùng. Việc suy luận trong ai-engine nằm sau dịch vụ này, không do chatbot truy cập repository mô phỏng trực tiếp. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Kịch bản A — hỏi đáp theo ngữ cảnh**

**Mục tiêu và điều kiện:** Người dùng đã đăng nhập hỏi về thời tiết, chất lượng không khí hoặc hiện tượng nguy hiểm trong hội thoại thuộc tài khoản của mình. Backend cần truy cập được dịch vụ dữ liệu tương ứng; Ollama hỗ trợ hiểu câu hỏi khi cần, không đóng vai trò nguồn số liệu thời tiết.

**Kịch bản:**

1. Người dùng chọn hội thoại và nhập câu hỏi trong khung hội thoại trợ lý thời tiết.
2. Khung hội thoại trợ lý thời tiết gửi tin nhắn kèm JWT đến ChatController.
3. ChatController yêu cầu ChatService xử lý câu hỏi.
4. ChatService yêu cầu kho hội thoại đọc hội thoại theo mã và chủ sở hữu.
5. Kho hội thoại trả hội thoại hoặc kết quả không tìm thấy cho ChatService.
6. Nếu hội thoại không được phép truy cập, ChatService thông báo không tìm thấy hội thoại cho ChatController.
7. ChatController trả phản hồi lỗi về khung hội thoại trợ lý thời tiết.
8. Khung hội thoại trợ lý thời tiết yêu cầu người dùng chọn lại hội thoại.
9. Nếu hội thoại hợp lệ, ChatService yêu cầu kho hội thoại lưu tin nhắn USER.
10. ChatService nhận diện câu hỏi bằng luật và ngữ cảnh.
11. Nếu cần mô hình hỗ trợ hiểu câu hỏi, ChatService gửi yêu cầu nhận diện theo khuôn JSON đến Ollama.
12. Ollama trả ý định, địa danh hoặc phản hồi không có kết quả cho ChatService.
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
    participant UI as «boundary» Khung hội thoại trợ lý thời tiết
    participant C as «control» ChatController
    participant S as «control» ChatService / bộ phận hiểu câu hỏi
    participant D as Repository hội thoại / weather_db (Lifeline gộp)
    participant LLM as «service» Ollama / Qwen2.5-3B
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
        S->>S: Nhận diện bằng luật và ngữ cảnh
        opt Cần mô hình hỗ trợ hiểu câu hỏi
            S->>LLM: Yêu cầu nhận diện theo khuôn JSON
            LLM-->>S: Ý định, địa danh hoặc không có kết quả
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

**Hình 32: Biểu đồ tuần tự module trao đổi với trợ lý thời tiết — kịch bản hỏi đáp**

**Kịch bản B — đề xuất và xác nhận mô phỏng**

**Mục tiêu và điều kiện:** Tài khoản RESEARCHER hoặc ADMIN mô tả một mô phỏng theo tỉnh và quyết định thực thi sau khi xem thông số. Hội thoại và tin nhắn đề xuất phải thuộc tài khoản; thao tác xác nhận hoặc hủy chỉ chấp nhận thẻ đang PENDING. Khi thực thi, simulation-service tiếp tục kiểm tra mô hình và quyền của người dùng.

**Kịch bản:**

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
    participant UI as «boundary» Khung hội thoại trợ lý thời tiết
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

**Hình 33: Biểu đồ tuần tự module trao đổi với trợ lý thời tiết — kịch bản đề xuất và xác nhận mô phỏng**

**Kết quả:** Hỏi đáp sử dụng dữ liệu nghiệp vụ; thực thi mô phỏng chỉ diễn ra sau xác nhận hợp lệ và vẫn tuân theo phân quyền của simulation-service. Hai luồng cùng lưu dấu vết trong hội thoại của người dùng.

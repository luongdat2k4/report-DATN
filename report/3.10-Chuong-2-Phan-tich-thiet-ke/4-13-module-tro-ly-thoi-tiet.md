### 4.13. Module trợ lý thời tiết

Chức năng tại mục 2.13 được trình bày bằng hai kịch bản: hỏi đáp dữ liệu thời tiết và đề xuất, xác nhận mô phỏng. Hai kịch bản dùng chung hội thoại của tài khoản nhưng có điều kiện phân quyền và tác động dữ liệu khác nhau.

**Phạm vi đối chiếu với use case:** Hai hình chi tiết hóa luồng hỏi đáp chính và luồng thay thế đề xuất/chạy mô phỏng của mục 2.13. Chuỗi hỏi đáp bắt đầu sau khi đã chọn hoặc tạo hội thoại; tạo, liệt kê và xóa hội thoại không được vẽ riêng. Hình xác nhận mô phỏng xét người dùng đã có quyền nghiên cứu hoặc quản trị, sau đó kiểm tra lại quyền ở bước xác nhận. Đề xuất mới chưa tạo kịch bản; chỉ xác nhận hợp lệ mới được thực thi.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. |
| C | **Control** | Tầng API của `chatbot-service` | `ChatController`: hội thoại, tin nhắn và xác nhận/hủy đề xuất. |
| S | **Control** | Tầng nghiệp vụ và thành phần hỗ trợ của `chatbot-service` | `ChatService` (thực thi `ChatServiceImpl`), phối hợp `QueryUnderstanding`, `IntentFallbackParser`, `ProvinceGazetteer`, `ReplyComposer`, `WeatherReplyBuilder`. Đây là nhóm xử lý được gộp thành một đường sống. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `chatbot-service` và MongoDB `weather_db` | `ChatConversationRepository` → `chat_conversations`; `ChatMessageRepository` → `chat_messages`. `pendingAction` chứa `PendingSimulationAction` là đối tượng nhúng trong tin nhắn, không phải collection riêng. Việc đối chiếu địa danh còn dùng `AdministrativeProvinceRepository` trên `administrative_boundaries`, được lược giản ở đường sống nhận diện. |
| LLM | **Lifeline thường**, ghi `«service»` | Tiến trình Ollama, được gọi qua `OllamaClient` | Phục vụ mô hình `qwen2.5:3b` để hỗ trợ hiểu câu hỏi; không chứa lịch sử MongoDB và không cung cấp số liệu thời tiết thay cho các API nghiệp vụ. |
| API | **Lifeline thường**, ghi `«service»` | Các dịch vụ `service1` và `service2` của hệ thống | `WeatherPlatformClient` gọi API thời tiết, AQI và cảnh báo; mỗi dịch vụ có các tầng xử lý và repository riêng. Tên API ở đây là dịch vụ phối hợp, khác với C là ChatController. |
| SIM | **Lifeline thường**, ghi `«service»` | Dịch vụ `simulation-service` của hệ thống | `WeatherPlatformClient` gọi danh mục tham số/giới hạn, tạo kịch bản, chạy, lấy trạng thái và kết quả bằng token người dùng. Việc suy luận trong ai-engine nằm sau dịch vụ này, không do chatbot truy cập repository mô phỏng trực tiếp. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Kịch bản A — hỏi đáp theo ngữ cảnh**

**Mục tiêu và điều kiện:** Người dùng đã đăng nhập hỏi về thời tiết, chất lượng không khí hoặc hiện tượng nguy hiểm trong hội thoại thuộc tài khoản của mình. Backend cần truy cập được dịch vụ dữ liệu tương ứng; Ollama hỗ trợ hiểu câu hỏi khi cần, không đóng vai trò nguồn số liệu thời tiết.

**Kịch bản tương tác chính:**

1. Người dùng đã đăng nhập mở trợ lý thời tiết.
2. Hệ thống hiển thị danh sách hội thoại còn trong thời hạn lưu và lựa chọn tạo hội thoại mới.
3. Người dùng tạo hội thoại mới hoặc mở một hội thoại của mình, sau đó nhập câu hỏi và chọn **Gửi**.
4. Hệ thống kiểm tra nội dung và quyền truy cập hội thoại, lưu câu hỏi rồi xác định chủ đề, địa điểm và thời gian cần tra cứu.
5. Hệ thống sử dụng ngữ cảnh trước đó khi phù hợp và lấy thông tin từ các chức năng thời tiết liên quan.
6. Hệ thống xây dựng câu trả lời từ dữ liệu thực tế, lưu nội dung trả lời và cập nhật ngữ cảnh hội thoại.
7. Hệ thống hiển thị câu trả lời cho người dùng trong khung chat.
8. Người dùng đặt câu hỏi tiếp nối, chẳng hạn “còn ngày mai?”.
9. Hệ thống kết hợp câu hỏi mới với ngữ cảnh đã nhớ và trả về thông tin tương ứng.

**Luồng thay thế và ngoại lệ:**

1. Người dùng gửi câu hỏi rỗng hoặc quá dài. Hệ thống thông báo giới hạn và yêu cầu sửa nội dung trước khi xử lý.
2. Người dùng hỏi nhưng chưa nêu đủ địa điểm, thời gian hoặc thông tin cần thiết. Hệ thống hỏi lại để người dùng bổ sung.
3. Người dùng đặt câu hỏi ngoài phạm vi hỗ trợ hoặc hệ thống chưa hiểu được. Hệ thống hiển thị hướng dẫn thay vì tự đưa ra số liệu.
4. Hệ thống không có dữ liệu nguồn phù hợp. Hệ thống thông báo chưa thể trả lời bằng số liệu và không tự tạo thông tin thời tiết.
5. Người dùng chọn hội thoại không tồn tại hoặc không thuộc tài khoản. Hệ thống thông báo không tìm thấy và yêu cầu chọn lại.
6. Người dùng yêu cầu giải thích một phiên mô phỏng. Hệ thống kiểm tra quyền truy cập phiên, lấy kết quả đã có và trả phần giải thích; không tạo phiên mới.
7. Người dùng yêu cầu xem lại hoặc xóa hội thoại của mình. Hệ thống trả lịch sử còn hiệu lực hoặc xóa hội thoại cùng tin nhắn theo yêu cầu.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Khung hội thoại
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

**Hình 32: Biểu đồ tuần tự hỏi đáp với trợ lý thời tiết**

**Kịch bản B — đề xuất và xác nhận mô phỏng**

**Mục tiêu và điều kiện:** Tài khoản RESEARCHER hoặc ADMIN mô tả một mô phỏng theo tỉnh và quyết định thực thi sau khi xem thông số. Hội thoại và tin nhắn đề xuất phải thuộc tài khoản; thao tác xác nhận hoặc hủy chỉ chấp nhận thẻ đang PENDING. Khi thực thi, simulation-service tiếp tục kiểm tra mô hình và quyền của người dùng.

**Kịch bản tương tác chính:**

1. Người dùng có quyền nghiên cứu hoặc quản trị nhập yêu cầu mô phỏng, nêu tỉnh, thời lượng và các thông số muốn điều chỉnh.
2. Hệ thống kiểm tra quyền của người dùng, xác định nội dung yêu cầu và đối chiếu giới hạn cho phép.
3. Hệ thống hiển thị thẻ đề xuất gồm tên kịch bản, khu vực, thời lượng và các thông số điều chỉnh, kèm nút **Xác nhận** và **Hủy**.
4. Người dùng đọc lại đề xuất và chọn **Xác nhận**.
5. Hệ thống kiểm tra lại quyền truy cập và trạng thái chờ xác nhận của thẻ, sau đó tạo kịch bản và yêu cầu chạy mô phỏng bằng quyền của người dùng.
6. Hệ thống nhận mã phiên, lưu thông tin vào hội thoại và theo dõi trạng thái trong thời gian chờ cho phép.
7. Hệ thống trả kết quả cùng phần giải thích nếu phiên đã hoàn tất; nếu phiên còn chạy, hệ thống trả mã phiên và hướng dẫn tiếp tục theo dõi.
8. Người dùng xem kết quả trong hội thoại hoặc mở chức năng **Mô phỏng** để theo dõi phiên được cung cấp.

**Luồng thay thế và ngoại lệ:**

1. Người dùng chưa có quyền chạy mô phỏng yêu cầu tạo đề xuất. Hệ thống thông báo không đủ quyền và không thực hiện mô phỏng.
2. Người dùng chưa nêu tỉnh, thời lượng cần thiết hoặc nhập thông số vượt giới hạn. Hệ thống yêu cầu bổ sung hoặc sửa nội dung trước khi đưa ra đề xuất hợp lệ.
3. Người dùng chọn **Hủy** trên thẻ đang chờ. Hệ thống kiểm tra thẻ, cập nhật trạng thái đã hủy và không tạo kịch bản hay phiên chạy từ đề xuất đó.
4. Người dùng xác nhận hoặc hủy một thẻ đã được xử lý. Hệ thống từ chối thực hiện lại và thông báo trạng thái hiện tại.
5. Hệ thống không thể khởi chạy do mô hình chưa sẵn sàng hoặc gặp lỗi xử lý. Hệ thống cập nhật thẻ thất bại và hiển thị lý do; nếu kịch bản đã tạo trước lỗi khởi chạy, hệ thống không mặc nhiên xóa kịch bản đó.
6. Hệ thống đã tiếp nhận phiên nhưng chưa chạy xong trong thời gian chờ. Hệ thống thông báo phiên còn xử lý và cung cấp mã phiên; việc đã xác nhận không được hiển thị như đã hoàn tất mô phỏng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng có quyền mô phỏng
    participant UI as «boundary» Khung hội thoại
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

**Hình 33: Biểu đồ tuần tự đề xuất và xác nhận mô phỏng qua trợ lý**

**Kết quả:** Hỏi đáp sử dụng dữ liệu nghiệp vụ; thực thi mô phỏng chỉ diễn ra sau xác nhận hợp lệ và vẫn tuân theo phân quyền của simulation-service. Hai luồng cùng lưu dấu vết trong hội thoại của người dùng.

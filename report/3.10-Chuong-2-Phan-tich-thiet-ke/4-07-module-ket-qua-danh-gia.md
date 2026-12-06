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

**Mục tiêu và điều kiện:** Xem chuỗi kết quả theo tỉnh/giờ và tính đánh giá với quan trắc khi đã đủ dữ liệu. Có vai trò nghiên cứu hoặc quản trị; phiên thuộc người dùng hoặc được ADMIN truy cập. Xem kết quả cần phiên hoàn tất; đánh giá cần quan trắc phù hợp.

**Kịch bản trên web:**

1. Người dùng chọn phiên và tỉnh cần xem trên giao diện kết quả và đánh giá mô phỏng.
2. Giao diện kết quả và đánh giá mô phỏng gửi yêu cầu lấy phiên và kết quả kèm JWT đến API kết quả và đánh giá.
3. API yêu cầu dịch vụ xử lý kiểm tra quyền và trạng thái phiên.
4. Dịch vụ xử lý yêu cầu kho dữ liệu đọc phiên và kết quả theo tỉnh, giờ.
5. Kho dữ liệu trả phiên, đường nền và giá trị mô phỏng cho dịch vụ xử lý.
6. Nếu người dùng không được truy cập hoặc phiên chưa hoàn tất, dịch vụ xử lý trả lỗi quyền hoặc trạng thái phiên cho API.
7. API chuyển thông tin phản hồi về giao diện kết quả và đánh giá mô phỏng.
8. Giao diện kết quả và đánh giá mô phỏng hiển thị trạng thái hoặc lý do cho người dùng.
9. Nếu phiên được phép xem, dịch vụ xử lý trả kết quả và đường nền cho API.
10. API trả dữ liệu hiển thị về giao diện kết quả và đánh giá mô phỏng.
11. Giao diện kết quả và đánh giá mô phỏng hiển thị bản đồ, bảng và biểu đồ cho người dùng.
12. Khi muốn tính đánh giá, người dùng chọn Đánh giá trên giao diện kết quả và đánh giá mô phỏng.
13. Giao diện kết quả và đánh giá mô phỏng gửi yêu cầu đánh giá phiên đến API.
14. API yêu cầu dịch vụ xử lý đối chiếu kết quả với quan trắc.
15. Dịch vụ xử lý yêu cầu kho dữ liệu đọc kết quả và quan trắc cho các giờ đã qua.
16. Kho dữ liệu trả các chuỗi dữ liệu liên quan cho dịch vụ xử lý.
17. Nếu không đủ quan trắc phù hợp, dịch vụ xử lý thông báo chưa thể đánh giá cho API.
18. API trả trạng thái thiếu dữ liệu về giao diện kết quả và đánh giá mô phỏng.
19. Giao diện kết quả và đánh giá mô phỏng giữ kết quả mô phỏng mà người dùng đang xem.
20. Nếu có các cặp dữ liệu hợp lệ, dịch vụ xử lý ghép cặp, tính sai số và mức độ phủ.
21. Dịch vụ xử lý yêu cầu kho dữ liệu lưu đánh giá và thông tin tổng hợp.
22. Dịch vụ xử lý trả kết quả đánh giá cho API.
23. API trả các chỉ số và mức độ phủ về giao diện kết quả và đánh giá mô phỏng.
24. Giao diện kết quả và đánh giá mô phỏng hiển thị đánh giá cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện kết quả và đánh giá mô phỏng trên web
    participant C as «control» API kết quả và đánh giá
    participant S as «control» SessionService / EvaluationService
    participant D as Repository / weather_db (Lifeline gộp)
    U->>UI: Chọn phiên và tỉnh cần xem
    UI->>C: Lấy phiên và kết quả kèm JWT
    C->>S: Kiểm tra quyền và trạng thái
    S->>D: Đọc phiên và kết quả theo tỉnh, giờ
    D-->>S: Phiên, đường nền và giá trị mô phỏng
    alt Không được truy cập hoặc phiên chưa hoàn tất
        S-->>C: Lỗi quyền hoặc trạng thái phiên
        C-->>UI: Thông tin phản hồi
        UI-->>U: Hiển thị trạng thái hoặc lý do
    else Phiên được phép xem
        S-->>C: Kết quả và đường nền
        C-->>UI: Dữ liệu hiển thị
        UI-->>U: Bản đồ, bảng và biểu đồ
        opt Người dùng yêu cầu tính đánh giá
            U->>UI: Chọn Đánh giá
            UI->>C: Yêu cầu đánh giá phiên
            C->>S: Đối chiếu kết quả với quan trắc
            S->>D: Đọc kết quả và quan trắc cho giờ đã qua
            D-->>S: Các chuỗi dữ liệu liên quan
            alt Không đủ quan trắc phù hợp
                S-->>C: Thông báo chưa thể đánh giá
                C-->>UI: Trạng thái thiếu dữ liệu
                UI-->>U: Giữ kết quả mô phỏng đang xem
            else Có các cặp dữ liệu hợp lệ
                S->>S: Ghép cặp, tính sai số và mức độ phủ
                S->>D: Lưu đánh giá và thông tin tổng hợp
                S-->>C: Kết quả đánh giá
                C-->>UI: Các chỉ số và mức độ phủ
                UI-->>U: Hiển thị đánh giá
            end
        end
    end
```

**Hình 26a: Biểu đồ tuần tự module xem kết quả và đánh giá sai số của mô phỏng trên web**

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

1. Bộ xử lý kết quả trên app nhận phiên COMPLETED đang theo dõi.
2. Bộ xử lý kết quả trên app yêu cầu bộ điều khiển `SessionController` lấy chuỗi kết quả của phiên và tỉnh.
3. Bộ điều khiển `SessionController` yêu cầu dịch vụ `SessionService` kiểm tra truy cập và lấy chuỗi.
4. Dịch vụ `SessionService` yêu cầu kho dữ liệu đọc phiên và kết quả theo tỉnh.
5. Kho dữ liệu trả phiên, kết quả và dữ liệu nền cho dịch vụ `SessionService`.
6. Dịch vụ `SessionService` trả chuỗi hoặc lỗi cho bộ điều khiển `SessionController`.
7. Bộ điều khiển `SessionController` trả kết quả cho bộ xử lý kết quả trên app.
8. Nếu tải lỗi hoặc chuỗi rỗng, bộ xử lý kết quả trên app trả phản hồi để giao diện kết quả mô phỏng trên app thông báo chưa lấy được kết quả.
9. Nếu có chuỗi, bộ xử lý kết quả trên app lưu chuỗi, chọn giờ đầu, dừng tự phát.
10. Bộ xử lý kết quả trên app trả chỉ số, chênh lệch với nền và màu tỉnh cho giao diện kết quả mô phỏng trên app.
11. Khi khi người dùng còn xem kết quả, người dùng đổi giờ / lớp hoặc phát / dừng trên giao diện kết quả mô phỏng trên app.
12. Giao diện kết quả mô phỏng trên app yêu cầu bộ xử lý kết quả trên app thay lựa chọn hiển thị.
13. Bộ xử lý kết quả trên app lấy giờ và chỉ số trong chuỗi đã tải.
14. Nếu chỉ số có trong kết quả, bộ xử lý kết quả trên app trả phản hồi để giao diện kết quả mô phỏng trên app cập nhật bảng và màu tỉnh.
15. Nếu chỉ số không có, bộ xử lý kết quả trên app trả ghi chú chưa có số liệu mô phỏng cho lớp này cho giao diện kết quả mô phỏng trên app.
16. Nếu có chuỗi, người dùng chọn Dừng mô phỏng trên giao diện kết quả mô phỏng trên app.
17. Giao diện kết quả mô phỏng trên app yêu cầu bộ xử lý kết quả trên app bỏ trạng thái xem kết quả và dừng phát.
18. Bộ xử lý kết quả trên app trả phản hồi để giao diện kết quả mô phỏng trên app khôi phục bản đồ thời tiết.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Kết quả trên Bản đồ
    participant M as «control» MapSimulationMixin / WeatherMapService
    participant C as «control» SessionController
    participant S as «control» SessionService
    participant D as Repository phiên / kết quả weather_db
    M->>M: Nhận phiên COMPLETED đang theo dõi
    M->>C: Lấy chuỗi kết quả của phiên và tỉnh
    C->>S: Kiểm tra truy cập và lấy chuỗi
    S->>D: Đọc phiên và kết quả theo tỉnh
    D-->>S: Phiên, kết quả và dữ liệu nền
    S-->>C: Chuỗi hoặc lỗi
    C-->>M: Kết quả
    alt Tải lỗi hoặc chuỗi rỗng
        M-->>UI: Thông báo chưa lấy được kết quả
    else Có chuỗi
        M->>M: Lưu chuỗi, chọn giờ đầu, dừng tự phát
        M-->>UI: Chỉ số, chênh lệch với nền và màu tỉnh
        loop Khi người dùng còn xem kết quả
            U->>UI: Đổi giờ / lớp hoặc phát / dừng
            UI->>M: Thay lựa chọn hiển thị
            M->>M: Lấy giờ và chỉ số trong chuỗi đã tải
            alt Chỉ số có trong kết quả
                M-->>UI: Cập nhật bảng và màu tỉnh
            else Chỉ số không có
                M-->>UI: Ghi chú chưa có số liệu mô phỏng cho lớp này
            end
        end
        U->>UI: Chọn Dừng mô phỏng
        UI->>M: Bỏ trạng thái xem kết quả và dừng phát
        M-->>UI: Khôi phục bản đồ thời tiết
    end
```

**Hình 26b: Biểu đồ tuần tự xem kết quả và đánh giá sai số của mô phỏng trên ứng dụng di động**

**Kết quả trên app:** Thao tác đổi giờ/lớp dùng chuỗi kết quả đã tải. App chưa gọi nghiệp vụ đánh giá sai số với quan trắc trong luồng này; không nhầm so với nền thành đánh giá thực đo.

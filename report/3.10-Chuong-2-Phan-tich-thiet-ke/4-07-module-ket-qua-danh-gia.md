### 4.7. Module xem kết quả và đánh giá sai số

Kịch bản này làm rõ tương tác của chức năng tại mục 2.7.

**Phạm vi đối chiếu với use case:** Hình mô tả xem kết quả phiên và yêu cầu tính đánh giá tại mục 2.7. Quan trắc là điều kiện để tính đánh giá, không phải điều kiện để xem kết quả mô phỏng đã hoàn tất. Lưu ghi chú và đọc lại đánh giá có sẵn là các tương tác khác của cùng use case; giải thích qua trợ lý được liên hệ với mục 4.13.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. |
| C | **Control** | Tầng API của `simulation-service` | `SessionController`: cung cấp thông tin phiên, kết quả và đánh giá. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `SessionService` và `EvaluationService`: kiểm tra truy cập, đọc kết quả, ghép quan trắc và tính đánh giá. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `SimulationSessionRepository` → `simulation_sessions`; `SimulationResultRepository` → `simulation_results`; `SimulationEvaluationRepository` → `simulation_evaluations`; `ObservedWeatherHistoryRepository` → `observed_weather_history`; `AdministrativeBoundaryRepository` → `administrative_boundaries`. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Xem chuỗi kết quả theo tỉnh/giờ và tính đánh giá với quan trắc khi đã đủ dữ liệu. Có vai trò nghiên cứu hoặc quản trị; phiên thuộc người dùng hoặc được ADMIN truy cập. Xem kết quả cần phiên hoàn tất; đánh giá cần quan trắc phù hợp.

**Kịch bản tương tác chính:**

1. Nhà nghiên cứu hoặc quản trị viên mở danh sách phiên mô phỏng và chọn một phiên đã hoàn tất.
2. Hệ thống kiểm tra quyền truy cập, sau đó hiển thị thông tin phiên và kết quả mô phỏng.
3. Người dùng chọn tỉnh và mốc thời gian cần xem.
4. Hệ thống hiển thị bản đồ, bảng giá trị hoặc biểu đồ của lựa chọn, kèm dữ liệu nền để đối chiếu.
5. Người dùng chọn **Đánh giá** để so sánh kết quả mô phỏng với quan trắc thực tế.
6. Hệ thống kiểm tra các thời điểm đã qua và tìm các cặp dữ liệu mô phỏng, quan trắc tương ứng.
7. Hệ thống tính sai số, tổng hợp mức độ phủ dữ liệu và lưu kết quả đánh giá nếu có các cặp dữ liệu hợp lệ.
8. Hệ thống trả về các chỉ số đánh giá để người dùng xem và nhận xét kết quả mô phỏng.

**Luồng thay thế và ngoại lệ:**

1. Người dùng chọn phiên không được phép truy cập. Hệ thống từ chối và thông báo không đủ quyền.
2. Người dùng chọn phiên chưa hoàn tất hoặc đã thất bại. Hệ thống hiển thị trạng thái và lý do nếu có, chưa cho xem như một kết quả hoàn chỉnh.
3. Người dùng yêu cầu đánh giá khi chưa có quan trắc phù hợp. Hệ thống thông báo chưa thể đánh giá và giữ nguyên kết quả mô phỏng đang xem.
4. Người dùng mở lại một đánh giá đã lưu hoặc nhập ghi chú cho phiên. Hệ thống hiển thị đánh giá có sẵn hoặc lưu ghi chú hợp lệ theo yêu cầu.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện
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

**Hình 26: Biểu đồ tuần tự module xem kết quả và đánh giá sai số**

**Kết quả:** Dữ liệu mô phỏng, đường nền và đánh giá quan trắc được phân biệt; chỉ dữ liệu ghép cặp hợp lệ tham gia đánh giá.

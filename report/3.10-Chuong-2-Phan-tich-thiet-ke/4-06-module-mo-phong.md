### 4.6. Module tạo và chạy kịch bản mô phỏng thời tiết

Kịch bản này làm rõ tương tác của chức năng tại mục 2.6.

**Phạm vi đối chiếu với use case:** Hình mô tả luồng lưu kịch bản rồi yêu cầu chạy tại mục 2.6, gồm kiểm tra quyền, mô hình, hàng đợi và thực thi nền. Mô hình sẵn sàng là điều kiện của bước chạy, không phải điều kiện để lưu kịch bản. Nhánh đề xuất qua trợ lý của mục 2.6 được chi tiết hóa ở mục 4.13.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Giao diện mô phỏng: biểu mẫu chọn vùng, thời gian và điều chỉnh tham số; thao tác lưu, chạy kịch bản và phần theo dõi trạng thái phiên trước khi mở kết quả. |
| C | **Control** | Tầng API của `simulation-service` | `ScenarioController`, `SessionController`, `SimulationController`: nhận yêu cầu lưu kịch bản, chạy, theo dõi phiên và lấy danh mục. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ScenarioService`, `SimulationRunService`; phối hợp `SessionService`, `SimulationCatalogService`, `BaselineService`, `EngineStatusService` tùy thao tác. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `SimulationScenarioRepository` → `simulation_scenarios`; `SimulationSessionRepository` → `simulation_sessions`; `SimulationResultRepository` → `simulation_results`; `AiModelVersionRepository` → `ai_model_versions`. Dữ liệu tham chiếu/đường nền được đọc từ `administrative_boundaries`, `meteorological_zones`, `hourly_forecasts` qua repository tương ứng. |
| W | **Control** | Tác vụ nghiệp vụ bất đồng bộ trong `simulation-service` | `SimulationExecutionServiceImpl`, thực thi qua executor mô phỏng; cập nhật phiên và lưu kết quả. Đây là tác vụ bên trong dịch vụ Java, không phải một máy chủ độc lập. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` trong kiến trúc hệ thống | Máy chủ Python FastAPI thực hiện suy luận mô phỏng, được gọi qua client HTTP của `simulation-service`; không phải repository hay cơ sở dữ liệu. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Lưu kịch bản và khởi chạy phiên mô phỏng bằng mô hình SIMULATION đã sẵn sàng. Người dùng có quyền RESEARCHER hoặc ADMIN; thao tác chạy cần quyền truy cập kịch bản, phiên bản mô hình phù hợp và ai-engine đã nạp mô hình.

**Kịch bản:**

1. Người dùng chọn vùng, thời gian và điều chỉnh tham số trên giao diện mô phỏng.
2. Giao diện mô phỏng gửi yêu cầu lưu kịch bản kèm JWT đến API kịch bản và phiên mô phỏng.
3. API yêu cầu dịch vụ xử lý kiểm tra quyền và nội dung kịch bản.
4. Dịch vụ xử lý yêu cầu kho dữ liệu xác định vùng ảnh hưởng và lưu kịch bản hợp lệ.
5. Kho dữ liệu trả kịch bản đã lưu cho dịch vụ xử lý.
6. Dịch vụ xử lý trả thông tin kịch bản cho API.
7. API trả mã kịch bản về giao diện mô phỏng.
8. Người dùng chọn Chạy mô phỏng trên giao diện mô phỏng.
9. Giao diện mô phỏng gửi yêu cầu chạy kịch bản đến API.
10. API yêu cầu dịch vụ xử lý kiểm tra chủ sở hữu và mức độ sẵn sàng của mô hình.
11. Dịch vụ xử lý yêu cầu kho dữ liệu đọc kịch bản và phiên bản mô hình.
12. Kho dữ liệu trả dữ liệu kiểm tra cho dịch vụ xử lý.
13. Nếu không đủ quyền hoặc mô hình chưa sẵn sàng, dịch vụ xử lý thông báo từ chối khởi chạy cho API.
14. API trả lý do không thể chạy về giao diện mô phỏng.
15. Giao diện mô phỏng giữ kịch bản để người dùng xử lý sau.
16. Nếu đủ điều kiện, dịch vụ xử lý yêu cầu kho dữ liệu tạo phiên ở trạng thái QUEUED.
17. Kho dữ liệu trả mã phiên cho dịch vụ xử lý.
18. Dịch vụ xử lý giao việc thực thi phiên cho tác vụ SimulationExecutionService chạy trong nền.
19. Nếu hàng đợi từ chối tác vụ, dịch vụ xử lý yêu cầu kho dữ liệu xóa phiên vừa tạo.
20. Dịch vụ xử lý trả lỗi hàng đợi đầy cho API.
21. API thông báo không tiếp nhận phiên về giao diện mô phỏng.
22. Nếu tác vụ được tiếp nhận, dịch vụ xử lý trả mã phiên và trạng thái ban đầu cho API.
23. API trả kết quả khởi chạy về giao diện mô phỏng.
24. Trong quá trình thực thi nền, tác vụ SimulationExecutionService yêu cầu kho dữ liệu đọc phiên, dựng đầu vào và cập nhật trạng thái RUNNING.
25. Tác vụ SimulationExecutionService gửi yêu cầu mô phỏng đến ai-engine.
26. Nếu suy luận thành công, ai-engine trả chuỗi kết quả cho tác vụ SimulationExecutionService.
27. Tác vụ SimulationExecutionService yêu cầu kho dữ liệu lưu kết quả và cập nhật trạng thái COMPLETED.
28. Nếu suy luận thất bại, ai-engine trả lỗi hoặc phản hồi không hợp lệ cho tác vụ SimulationExecutionService.
29. Tác vụ SimulationExecutionService yêu cầu kho dữ liệu cập nhật trạng thái FAILED và lý do.
30. Song song với việc thực thi nền, giao diện mô phỏng lặp lại yêu cầu lấy trạng thái phiên gửi đến API khi còn theo dõi phiên.
31. API yêu cầu dịch vụ xử lý lấy phiên mà người dùng được phép truy cập.
32. Dịch vụ xử lý yêu cầu kho dữ liệu đọc trạng thái phiên.
33. Kho dữ liệu trả trạng thái và tiến độ cho dịch vụ xử lý.
34. Dịch vụ xử lý trả thông tin phiên cho API.
35. API trả thông tin cập nhật phiên về giao diện mô phỏng.
36. Giao diện mô phỏng mở kết quả hoặc thông báo lỗi cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện mô phỏng
    participant C as «control» API kịch bản và phiên mô phỏng
    participant S as «control» ScenarioService / SimulationRunService
    participant D as Repository / weather_db (Lifeline gộp)
    participant W as «control» Tác vụ SimulationExecutionService
    participant AI as «service» ai-engine
    U->>UI: Chọn vùng, thời gian và điều chỉnh tham số
    UI->>C: Lưu kịch bản kèm JWT
    C->>S: Kiểm tra quyền và nội dung kịch bản
    S->>D: Xác định vùng ảnh hưởng và lưu kịch bản hợp lệ
    D-->>S: Kịch bản đã lưu
    S-->>C: Thông tin kịch bản
    C-->>UI: Mã kịch bản
    U->>UI: Chọn Chạy mô phỏng
    UI->>C: Yêu cầu chạy kịch bản
    C->>S: Kiểm tra chủ sở hữu và mô hình sẵn sàng
    S->>D: Đọc kịch bản và phiên bản mô hình
    D-->>S: Dữ liệu kiểm tra
    alt Không đủ quyền hoặc mô hình chưa sẵn sàng
        S-->>C: Từ chối khởi chạy
        C-->>UI: Lý do không thể chạy
        UI-->>U: Giữ kịch bản để xử lý sau
    else Đủ điều kiện
        S->>D: Tạo phiên QUEUED
        D-->>S: Mã phiên
        S-)W: Giao thực thi phiên trong nền
        alt Hàng đợi từ chối tác vụ
            S->>D: Xóa phiên vừa tạo
            S-->>C: Lỗi hàng đợi đầy
            C-->>UI: Không tiếp nhận phiên
        else Tác vụ được tiếp nhận
            S-->>C: Mã phiên và trạng thái ban đầu
            C-->>UI: Kết quả khởi chạy
            par Thực thi nền
            W->>D: Đọc phiên, dựng đầu vào và cập nhật RUNNING
            W->>AI: Yêu cầu mô phỏng
            alt Suy luận thành công
                AI-->>W: Chuỗi kết quả
                W->>D: Lưu kết quả, cập nhật COMPLETED
            else Suy luận thất bại
                AI-->>W: Lỗi hoặc không có phản hồi hợp lệ
                W->>D: Cập nhật FAILED và lý do
            end
            and Giao diện theo dõi trạng thái
            loop Khi giao diện còn theo dõi phiên
                UI->>C: Lấy trạng thái phiên
                C->>S: Lấy phiên được phép truy cập
                S->>D: Đọc trạng thái phiên
                D-->>S: Trạng thái và tiến độ
                S-->>C: Thông tin phiên
                C-->>UI: Cập nhật phiên
            end
            end
            UI-->>U: Mở kết quả hoặc thông báo lỗi
        end
    end
```

**Hình 25: Biểu đồ tuần tự module tạo và chạy kịch bản mô phỏng thời tiết**

**Kết quả:** Tách biệt rõ kịch bản đã lưu, yêu cầu được tiếp nhận và phiên hoàn tất; không coi phản hồi khởi chạy là kết quả mô phỏng.

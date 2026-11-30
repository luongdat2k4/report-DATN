### 4.6. Module tạo và chạy kịch bản mô phỏng

Kịch bản này làm rõ tương tác của chức năng tại mục 2.6.

**Phạm vi đối chiếu với use case:** Hình mô tả luồng lưu kịch bản rồi yêu cầu chạy tại mục 2.6, gồm kiểm tra quyền, mô hình, hàng đợi và thực thi nền. Mô hình sẵn sàng là điều kiện của bước chạy, không phải điều kiện để lưu kịch bản. Nhánh đề xuất qua trợ lý của mục 2.6 được chi tiết hóa ở mục 4.13.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. |
| C | **Control** | Tầng API của `simulation-service` | `ScenarioController`, `SessionController`, `SimulationController`: nhận yêu cầu lưu kịch bản, chạy, theo dõi phiên và lấy danh mục. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ScenarioService`, `SimulationRunService`; phối hợp `SessionService`, `SimulationCatalogService`, `BaselineService`, `EngineStatusService` tùy thao tác. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `SimulationScenarioRepository` → `simulation_scenarios`; `SimulationSessionRepository` → `simulation_sessions`; `SimulationResultRepository` → `simulation_results`; `AiModelVersionRepository` → `ai_model_versions`. Dữ liệu tham chiếu/đường nền được đọc từ `administrative_boundaries`, `meteorological_zones`, `hourly_forecasts` qua repository tương ứng. |
| W | **Control** | Tác vụ nghiệp vụ bất đồng bộ trong `simulation-service` | `SimulationExecutionServiceImpl`, thực thi qua executor mô phỏng; cập nhật phiên và lưu kết quả. Đây là tác vụ bên trong dịch vụ Java, không phải một máy chủ độc lập. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` trong kiến trúc hệ thống | Máy chủ Python FastAPI thực hiện suy luận mô phỏng, được gọi qua client HTTP của `simulation-service`; không phải repository hay cơ sở dữ liệu. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Lưu kịch bản và khởi chạy phiên mô phỏng bằng mô hình SIMULATION đã sẵn sàng. Người dùng có quyền RESEARCHER hoặc ADMIN; thao tác chạy cần quyền truy cập kịch bản, phiên bản mô hình phù hợp và ai-engine đã nạp mô hình.

**Kịch bản tương tác chính:**

1. Nhà nghiên cứu hoặc quản trị viên mở chức năng **Mô phỏng** và chọn tạo kịch bản mới.
2. Hệ thống hiển thị biểu mẫu chọn vùng, thời gian, các tham số điều chỉnh và giới hạn cho phép.
3. Người dùng chọn một tỉnh, một vùng khí hậu hoặc vẽ vùng tác động, sau đó nhập thời điểm bắt đầu, thời lượng và thông số muốn thay đổi.
4. Hệ thống hiển thị dữ liệu nền để người dùng đối chiếu trước khi lưu.
5. Người dùng kiểm tra thông tin và chọn **Lưu kịch bản**.
6. Hệ thống kiểm tra tính hợp lệ, lưu kịch bản và trả về thông tin kịch bản đã tạo.
7. Người dùng chọn **Chạy mô phỏng** trên kịch bản đã lưu.
8. Hệ thống kiểm tra quyền truy cập, phiên bản mô hình và khả năng thực thi. Khi đủ điều kiện, hệ thống tiếp nhận phiên chạy và hiển thị trạng thái chờ xử lý.
9. Hệ thống thực hiện mô phỏng trong nền, cập nhật tiến độ và lưu kết quả khi xử lý hoàn tất.
10. Người dùng theo dõi tiến độ của phiên trên giao diện.
11. Hệ thống trả về trạng thái hoàn tất và cho phép người dùng mở kết quả mô phỏng.

**Luồng thay thế và ngoại lệ:**

1. Người dùng nhập vùng, thời lượng hoặc thông số không hợp lệ. Hệ thống chỉ rõ phần cần sửa và không lưu kịch bản bị từ chối.
2. Người dùng chỉ muốn chuẩn bị kịch bản. Hệ thống lưu kịch bản hợp lệ để người dùng chạy vào lần sau.
3. Người dùng yêu cầu chạy khi mô hình chưa sẵn sàng hoặc không có quyền truy cập. Hệ thống thông báo lý do và giữ kịch bản đã lưu.
4. Hệ thống không tiếp nhận được tác vụ do hàng đợi đầy. Hệ thống thông báo chưa thể khởi chạy và không giữ phiên vừa tạo ở trạng thái chờ.
5. Hệ thống gặp lỗi trong lúc mô phỏng. Hệ thống cập nhật trạng thái thất bại, hiển thị lý do và cho người dùng thực hiện lại khi điều kiện được khắc phục.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện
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

**Hình 25: Biểu đồ tuần tự module tạo và chạy kịch bản mô phỏng**

**Kết quả:** Tách biệt rõ kịch bản đã lưu, yêu cầu được tiếp nhận và phiên hoàn tất; không coi phản hồi khởi chạy là kết quả mô phỏng.

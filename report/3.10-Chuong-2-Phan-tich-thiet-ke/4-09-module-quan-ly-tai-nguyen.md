### 4.9. Module quản lý nguồn dữ liệu và phiên bản mô hình AI

Kịch bản này làm rõ tương tác của chức năng tại mục 2.9.

**Phạm vi đối chiếu với use case:** Hình chọn các tương tác cập nhật nguồn và chuyển trạng thái mô hình trong mục 2.9 để thể hiện thứ tự xử lý. Thêm phiên bản, đồng bộ ngay và xóa nguồn thuộc các luồng của mục 2.9, không được vẽ thành lời gọi riêng. Trạng thái quản lý đã lưu và khả năng suy luận thực tế được kiểm tra riêng.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Giao diện quản lý nguồn dữ liệu và mô hình AI dành cho quản trị viên: danh sách nguồn, danh sách phiên bản mô hình, biểu mẫu chỉnh sửa, thao tác chuyển trạng thái và phần đối chiếu trạng thái engine thực tế. |
| C | **Control** | Tầng API của `simulation-service` | `DataSourceController`, `ModelVersionController`: quản lý nguồn và phiên bản mô hình. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `DataSourceService`, `ModelVersionService`, phối hợp `EngineStatusService`: kiểm tra, cập nhật danh mục và đối chiếu trạng thái engine. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `WeatherDataSourceRepository` → `weather_data_sources`; `AiModelVersionRepository` → `ai_model_versions`; `RawWeatherIngestionRepository` → `raw_weather_ingestions` và `SimulationSessionRepository` → `simulation_sessions` phục vụ kiểm tra các ràng buộc liên quan. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` của hệ thống | Nhận yêu cầu nạp lại mô hình và cung cấp trạng thái suy luận qua HTTP. Nhãn trạng thái trong MongoDB và mô hình đang nạp ở tiến trình này là hai thông tin cần đối chiếu. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Cập nhật nguồn dữ liệu hoặc chuyển trạng thái phiên bản mô hình và kiểm tra mô hình thực tế đã nạp. Tài khoản ADMIN hợp lệ. Thông tin nguồn và mô hình đáp ứng quy tắc kiểm tra; triển khai cần đường dẫn artifact.

**Kịch bản:**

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
    participant UI as «boundary» Giao diện quản lý nguồn dữ liệu và mô hình AI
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

**Hình 28: Biểu đồ tuần tự module quản lý nguồn dữ liệu và phiên bản mô hình AI**

**Kết quả:** Lưu cấu hình và trạng thái quản lý; tính sẵn sàng suy luận được xác minh riêng, không suy ra chỉ từ nhãn DEPLOYED.

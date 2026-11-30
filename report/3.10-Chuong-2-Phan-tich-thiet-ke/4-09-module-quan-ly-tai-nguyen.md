### 4.9. Module quản lý nguồn dữ liệu và mô hình AI

Kịch bản này làm rõ tương tác của chức năng tại mục 2.9.

**Phạm vi đối chiếu với use case:** Hình chọn các tương tác cập nhật nguồn và chuyển trạng thái mô hình trong mục 2.9 để thể hiện thứ tự xử lý. Thêm phiên bản, đồng bộ ngay và xóa nguồn thuộc các luồng của mục 2.9, không được vẽ thành lời gọi riêng. Trạng thái quản lý đã lưu và khả năng suy luận thực tế được kiểm tra riêng.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. |
| C | **Control** | Tầng API của `simulation-service` | `DataSourceController`, `ModelVersionController`: quản lý nguồn và phiên bản mô hình. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `DataSourceService`, `ModelVersionService`, phối hợp `EngineStatusService`: kiểm tra, cập nhật danh mục và đối chiếu trạng thái engine. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `WeatherDataSourceRepository` → `weather_data_sources`; `AiModelVersionRepository` → `ai_model_versions`; `RawWeatherIngestionRepository` → `raw_weather_ingestions` và `SimulationSessionRepository` → `simulation_sessions` phục vụ kiểm tra các ràng buộc liên quan. |
| AI | **Lifeline thường**, ghi `«service»` | Dịch vụ `ai-engine` của hệ thống | Nhận yêu cầu nạp lại mô hình và cung cấp trạng thái suy luận qua HTTP. Nhãn trạng thái trong MongoDB và mô hình đang nạp ở tiến trình này là hai thông tin cần đối chiếu. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Cập nhật nguồn dữ liệu hoặc chuyển trạng thái phiên bản mô hình và kiểm tra mô hình thực tế đã nạp. Tài khoản ADMIN hợp lệ. Thông tin nguồn và mô hình đáp ứng quy tắc kiểm tra; triển khai cần đường dẫn artifact.

**Kịch bản tương tác chính:**

1. Quản trị viên mở chức năng **Dữ liệu** và chọn **Nguồn dữ liệu**.
2. Hệ thống hiển thị danh sách nguồn cùng thông tin và trạng thái hiện tại.
3. Quản trị viên chọn thêm, sửa hoặc đổi trạng thái một nguồn, nhập thông tin cần thiết và xác nhận.
4. Hệ thống kiểm tra dữ liệu, lưu thay đổi hợp lệ và trả về danh sách nguồn đã cập nhật.
5. Quản trị viên chuyển sang phần **Mô hình AI** và chọn một phiên bản cần quản lý.
6. Hệ thống hiển thị thông tin phiên bản, gói mô hình và trạng thái quản lý.
7. Quản trị viên yêu cầu chuyển trạng thái phiên bản, chẳng hạn chuyển sang triển khai.
8. Hệ thống kiểm tra điều kiện, lưu trạng thái mới và yêu cầu máy chủ suy luận nạp lại mô hình. Khi triển khai bản mới, hệ thống chuyển các bản đang triển khai cùng mục đích sang ngừng sử dụng.
9. Quản trị viên kiểm tra trạng thái mô hình thực tế đã được nạp.
10. Hệ thống trả về tình trạng máy chủ suy luận và mô hình đang nạp để quản trị viên đối chiếu với trạng thái quản lý.

**Luồng thay thế và ngoại lệ:**

1. Quản trị viên nhập mã nguồn hoặc tên, số phiên bản mô hình bị trùng hay thiếu thông tin bắt buộc. Hệ thống thông báo nội dung cần sửa và không lưu thay đổi bị từ chối.
2. Quản trị viên chọn đồng bộ ngay một nguồn được hỗ trợ. Hệ thống gửi yêu cầu đồng bộ và trả trạng thái tiếp nhận hoặc lý do chưa thể thực hiện.
3. Quản trị viên yêu cầu xóa nguồn đang có ràng buộc dữ liệu hoặc tác vụ. Hệ thống từ chối và cho phép cân nhắc tạm ngừng nguồn.
4. Hệ thống đã lưu trạng thái triển khai nhưng chưa yêu cầu được máy chủ suy luận nạp mô hình. Hệ thống trả thông tin quản lý đã lưu; khi kiểm tra trạng thái thực tế, hệ thống thể hiện mô hình chưa sẵn sàng để quản trị viên xử lý.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện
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

**Hình 28: Biểu đồ tuần tự module quản lý nguồn dữ liệu và mô hình AI**

**Kết quả:** Lưu cấu hình và trạng thái quản lý; tính sẵn sàng suy luận được xác minh riêng, không suy ra chỉ từ nhãn DEPLOYED.

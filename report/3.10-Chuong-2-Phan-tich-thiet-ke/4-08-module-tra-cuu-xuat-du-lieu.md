### 4.8. Module tra cứu và xuất dữ liệu

Kịch bản này làm rõ tương tác của chức năng tại mục 2.8.

**Phạm vi đối chiếu với use case:** Hình mô tả tra cứu dữ liệu, tạo yêu cầu xuất Excel, theo dõi xử lý nền và tải tệp của mục 2.8. Bộ lọc lượt thu thập và xuất kết quả mô phỏng là các lựa chọn khác theo use case; xuất kết quả mô phỏng còn kiểm tra quyền và trạng thái phiên. Không đồng nhất nhánh tra cứu này với lịch sử công khai ở mục 2.4.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. |
| C | **Control** | Tầng API của `simulation-service` | `ObservationController`, `IngestionController`, `ExportController`: tiếp nhận tra cứu, tạo yêu cầu xuất, kiểm tra trạng thái và tải tệp. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ObservationService`, `IngestionService`, `ExportService`: kiểm tra bộ lọc, quyền và thông tin công việc. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `ExportJobRepository` → `export_jobs`; `ObservedWeatherHistoryRepository` → `observed_weather_history`; `RawWeatherIngestionRepository` → `raw_weather_ingestions`; `SimulationSessionRepository` → `simulation_sessions`; `SimulationResultRepository` → `simulation_results`; `WeatherDataSourceRepository` → `weather_data_sources`. |
| W | **Control** | Tác vụ nghiệp vụ bất đồng bộ trong `simulation-service` | `ExportGenerationServiceImpl`: đọc dữ liệu, dùng bộ ghi Excel để sinh tệp và cập nhật ExportJob qua repository. |
| F | **Lifeline thường** — kho tệp | Hệ thống tệp của môi trường chạy `simulation-service` | Thư mục cấu hình bởi `app.exports.dir` lưu tệp `.xlsx`; `export_jobs` trong MongoDB chỉ lưu metadata như đường dẫn, số dòng, trạng thái và thời hạn. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Tra cứu dữ liệu nghiệp vụ rồi tạo, theo dõi và tải tệp Excel theo bộ lọc. Có quyền nghiên cứu hoặc quản trị; bộ lọc trong giới hạn. Tệp tải xuống thuộc người yêu cầu hoặc ADMIN, đã hoàn tất và còn hiệu lực.

**Kịch bản tương tác chính:**

1. Người dùng có quyền nghiên cứu hoặc quản trị mở chức năng **Dữ liệu** và chọn phần tra cứu.
2. Hệ thống hiển thị bộ lọc tỉnh, khoảng thời gian, loại dữ liệu và độ chi tiết phù hợp.
3. Người dùng thiết lập bộ lọc và chọn **Áp dụng**.
4. Hệ thống kiểm tra bộ lọc và trả về bảng số liệu, tổng số bản ghi cùng các trang kết quả.
5. Người dùng chọn **Xuất Excel** để xuất dữ liệu theo bộ lọc đang xem.
6. Hệ thống kiểm tra điều kiện xuất, tiếp nhận yêu cầu và hiển thị mã yêu cầu cùng trạng thái chờ xử lý.
7. Hệ thống tạo tệp trong nền và cập nhật trạng thái trong danh sách yêu cầu xuất.
8. Người dùng theo dõi trạng thái và chọn **Tải xuống** khi tệp đã hoàn tất.
9. Hệ thống kiểm tra quyền tải, thời hạn và sự tồn tại của tệp, sau đó trả về tệp Excel.
10. Người dùng lưu tệp về thiết bị để phân tích hoặc sử dụng ngoài hệ thống.

**Luồng thay thế và ngoại lệ:**

1. Người dùng chọn bộ lọc sai hoặc khoảng thời gian vượt giới hạn. Hệ thống thông báo và yêu cầu thu hẹp hoặc sửa bộ lọc.
2. Hệ thống không tìm thấy dữ liệu phù hợp. Hệ thống hiển thị bảng rỗng kèm trạng thái không có dữ liệu và giữ bộ lọc để chỉnh sửa.
3. Hệ thống không tiếp nhận được yêu cầu xuất hoặc tạo tệp thất bại. Hệ thống trả lý do và cho người dùng thử lại.
4. Người dùng yêu cầu tải tệp chưa hoàn tất, đã hết hạn hoặc không được phép truy cập. Hệ thống từ chối tải và hiển thị trạng thái tương ứng.
5. Hệ thống phải giới hạn số dòng xuất. Hệ thống ghi rõ tệp bị cắt bớt để người dùng thu hẹp bộ lọc nếu cần xuất đầy đủ.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện
    participant C as «control» API dữ liệu và xuất tệp
    participant S as «control» Dịch vụ tra cứu / ExportService
    participant D as Repository / weather_db (Lifeline gộp)
    participant W as «control» ExportGenerationService
    participant F as Kho tệp Excel (Lifeline kho tệp)
    U->>UI: Chọn bộ lọc và Áp dụng
    UI->>C: Tra cứu dữ liệu kèm JWT
    C->>S: Kiểm tra quyền và bộ lọc
    S->>D: Truy vấn dữ liệu có phân trang
    D-->>S: Các bản ghi và tổng số
    S-->>C: Kết quả tra cứu
    C-->>UI: Bảng dữ liệu
    UI-->>U: Hiển thị kết quả
    U->>UI: Chọn Xuất Excel
    UI->>C: Gửi yêu cầu xuất theo bộ lọc
    C->>S: Kiểm tra và tạo yêu cầu xuất
    S->>D: Lưu ExportJob PENDING
    D-->>S: Mã công việc
    S-)W: Giao tạo tệp trong nền
    alt Hàng đợi đầy
        S->>D: Xóa yêu cầu vừa tạo
        S-->>C: Lỗi không tiếp nhận công việc
        C-->>UI: Thông báo thử lại
    else Tiếp nhận công việc
        S-->>C: Mã công việc và trạng thái ban đầu
        C-->>UI: Theo dõi yêu cầu xuất
        par Sinh tệp trong nền
        W->>D: Cập nhật RUNNING và đọc dữ liệu
        D-->>W: Dữ liệu xuất
        W->>F: Tạo tệp Excel
        alt Tạo tệp thành công
            F-->>W: Đường dẫn và thông tin tệp
            W->>D: Cập nhật COMPLETED, số dòng và thời hạn
        else Tạo tệp thất bại
            W->>D: Cập nhật FAILED và lý do
        end
        and Theo dõi trạng thái công việc
        loop Trong khi chờ công việc kết thúc
            UI->>C: Lấy trạng thái yêu cầu xuất
            C->>S: Đọc công việc được phép truy cập
            S->>D: Đọc ExportJob
            D-->>S: Thông tin công việc
            S-->>C: Trạng thái hiện tại
            C-->>UI: Tiến độ hoặc kết quả
        end
        end
        opt Tệp hoàn tất và người dùng chọn Tải xuống
            U->>UI: Tải tệp
            UI->>C: Yêu cầu tải theo mã công việc
            C->>S: Kiểm tra quyền, trạng thái và thời hạn
            S->>F: Đọc tệp nếu còn hiệu lực
            F-->>S: Nội dung Excel hoặc lỗi tệp
            S-->>C: Tệp tải xuống hoặc lý do từ chối
            C-->>UI: Kết quả tải tệp
            UI-->>U: Lưu Excel hoặc hiển thị lỗi
        end
    end
```

**Hình 27: Biểu đồ tuần tự module tra cứu và xuất dữ liệu**

**Kết quả:** Xuất tệp chạy trong nền; MongoDB lưu thông tin công việc, còn nội dung Excel được lưu ở kho tệp cấu hình.

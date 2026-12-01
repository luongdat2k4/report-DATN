### 4.8. Module tra cứu và xuất dữ liệu khí tượng

Kịch bản này làm rõ tương tác của chức năng tại mục 2.8.

**Phạm vi đối chiếu với use case:** Hình mô tả tra cứu dữ liệu, tạo yêu cầu xuất Excel, theo dõi xử lý nền và tải tệp của mục 2.8. Bộ lọc lượt thu thập và xuất kết quả mô phỏng là các lựa chọn khác theo use case; xuất kết quả mô phỏng còn kiểm tra quyền và trạng thái phiên. Không đồng nhất nhánh tra cứu này với lịch sử công khai ở mục 2.4.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Giao diện tra cứu và xuất dữ liệu: bộ lọc, bảng kết quả phân trang, nút Xuất Excel, phần theo dõi công việc xuất và thao tác tải tệp. |
| C | **Control** | Tầng API của `simulation-service` | `ObservationController`, `IngestionController`, `ExportController`: tiếp nhận tra cứu, tạo yêu cầu xuất, kiểm tra trạng thái và tải tệp. |
| S | **Control** | Tầng nghiệp vụ của `simulation-service` | `ObservationService`, `IngestionService`, `ExportService`: kiểm tra bộ lọc, quyền và thông tin công việc. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `simulation-service` và MongoDB `weather_db` | `ExportJobRepository` → `export_jobs`; `ObservedWeatherHistoryRepository` → `observed_weather_history`; `RawWeatherIngestionRepository` → `raw_weather_ingestions`; `SimulationSessionRepository` → `simulation_sessions`; `SimulationResultRepository` → `simulation_results`; `WeatherDataSourceRepository` → `weather_data_sources`. |
| W | **Control** | Tác vụ nghiệp vụ bất đồng bộ trong `simulation-service` | `ExportGenerationServiceImpl`: đọc dữ liệu, dùng bộ ghi Excel để sinh tệp và cập nhật ExportJob qua repository. |
| F | **Lifeline thường** — kho tệp | Hệ thống tệp của môi trường chạy `simulation-service` | Thư mục cấu hình bởi `app.exports.dir` lưu tệp `.xlsx`; `export_jobs` trong MongoDB chỉ lưu metadata như đường dẫn, số dòng, trạng thái và thời hạn. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Tra cứu dữ liệu nghiệp vụ rồi tạo, theo dõi và tải tệp Excel theo bộ lọc. Có quyền nghiên cứu hoặc quản trị; bộ lọc trong giới hạn. Tệp tải xuống thuộc người yêu cầu hoặc ADMIN, đã hoàn tất và còn hiệu lực.

**Kịch bản:**

1. Người dùng chọn bộ lọc và chọn Áp dụng trên giao diện tra cứu và xuất dữ liệu.
2. Giao diện tra cứu và xuất dữ liệu gửi yêu cầu tra cứu dữ liệu kèm JWT đến API dữ liệu và xuất tệp.
3. API yêu cầu dịch vụ xử lý kiểm tra quyền và bộ lọc.
4. Dịch vụ xử lý yêu cầu kho dữ liệu truy vấn dữ liệu có phân trang.
5. Kho dữ liệu trả các bản ghi và tổng số cho dịch vụ xử lý.
6. Dịch vụ xử lý trả kết quả tra cứu cho API.
7. API trả bảng dữ liệu về giao diện tra cứu và xuất dữ liệu.
8. Giao diện tra cứu và xuất dữ liệu hiển thị kết quả cho người dùng.
9. Người dùng chọn Xuất Excel trên giao diện tra cứu và xuất dữ liệu.
10. Giao diện tra cứu và xuất dữ liệu gửi yêu cầu xuất theo bộ lọc đến API.
11. API yêu cầu dịch vụ xử lý kiểm tra và tạo yêu cầu xuất.
12. Dịch vụ xử lý yêu cầu kho dữ liệu lưu ExportJob ở trạng thái PENDING.
13. Kho dữ liệu trả mã công việc cho dịch vụ xử lý.
14. Dịch vụ xử lý giao việc tạo tệp cho tác vụ ExportGenerationService chạy trong nền.
15. Nếu hàng đợi đầy, dịch vụ xử lý yêu cầu kho dữ liệu xóa yêu cầu vừa tạo.
16. Dịch vụ xử lý trả lỗi không tiếp nhận công việc cho API.
17. API trả thông báo thử lại về giao diện tra cứu và xuất dữ liệu.
18. Nếu công việc được tiếp nhận, dịch vụ xử lý trả mã công việc và trạng thái ban đầu cho API.
19. API trả thông tin theo dõi yêu cầu xuất về giao diện tra cứu và xuất dữ liệu.
20. Trong quá trình sinh tệp nền, tác vụ ExportGenerationService yêu cầu kho dữ liệu cập nhật trạng thái RUNNING và đọc dữ liệu.
21. Kho dữ liệu trả dữ liệu xuất cho tác vụ ExportGenerationService.
22. Tác vụ ExportGenerationService yêu cầu kho tệp tạo tệp Excel.
23. Nếu tạo tệp thành công, kho tệp trả đường dẫn và thông tin tệp cho tác vụ ExportGenerationService.
24. Tác vụ ExportGenerationService yêu cầu kho dữ liệu cập nhật trạng thái COMPLETED, số dòng và thời hạn.
25. Nếu tạo tệp thất bại, tác vụ ExportGenerationService yêu cầu kho dữ liệu cập nhật trạng thái FAILED và lý do.
26. Song song với việc sinh tệp, giao diện tra cứu và xuất dữ liệu lặp lại yêu cầu lấy trạng thái xuất gửi đến API trong khi chờ công việc kết thúc.
27. API yêu cầu dịch vụ xử lý đọc công việc mà người dùng được phép truy cập.
28. Dịch vụ xử lý yêu cầu kho dữ liệu đọc ExportJob.
29. Kho dữ liệu trả thông tin công việc cho dịch vụ xử lý.
30. Dịch vụ xử lý trả trạng thái hiện tại cho API.
31. API trả tiến độ hoặc kết quả về giao diện tra cứu và xuất dữ liệu.
32. Khi tệp đã hoàn tất và muốn tải xuống, người dùng chọn tải tệp trên giao diện tra cứu và xuất dữ liệu.
33. Giao diện tra cứu và xuất dữ liệu gửi yêu cầu tải theo mã công việc đến API.
34. API yêu cầu dịch vụ xử lý kiểm tra quyền, trạng thái và thời hạn.
35. Dịch vụ xử lý yêu cầu kho tệp đọc tệp nếu còn hiệu lực.
36. Kho tệp trả nội dung Excel hoặc lỗi tệp cho dịch vụ xử lý.
37. Dịch vụ xử lý trả tệp tải xuống hoặc lý do từ chối cho API.
38. API trả kết quả tải tệp về giao diện tra cứu và xuất dữ liệu.
39. Giao diện tra cứu và xuất dữ liệu cho người dùng lưu tệp Excel hoặc hiển thị lỗi.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện tra cứu và xuất dữ liệu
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

**Hình 27: Biểu đồ tuần tự module tra cứu và xuất dữ liệu khí tượng**

**Kết quả:** Xuất tệp chạy trong nền; MongoDB lưu thông tin công việc, còn nội dung Excel được lưu ở kho tệp cấu hình.

### 4.4. Module dự báo và tra cứu thời tiết lịch sử

Kịch bản này làm rõ tương tác của chức năng tại mục 2.4.

**Phạm vi đối chiếu với use case:** Hình chi tiết hóa luồng dự báo theo giờ/ngày và hai lựa chọn thay thế tại mục 2.4: xem thời tiết đã qua, đối chiếu hôm qua. Tra cứu lịch sử là chức năng công khai; quyền nghiên cứu của mục 2.8 không áp dụng cho nhánh này. Chọn địa điểm yêu thích và xem chất lượng không khí được mô tả trong use case, không vẽ riêng ở hình này.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Giao diện dự báo và tra cứu thời tiết: bộ chọn vị trí, chế độ dự báo theo giờ/ngày, lịch sử hoặc đối chiếu hôm qua; hiển thị bảng, biểu đồ và thông tin dữ liệu còn thiếu. |
| C | **Control** | Tầng API của `service2` | `ForecastController`: tiếp nhận yêu cầu dự báo, lịch sử và đối chiếu. |
| S | **Control** | Tầng nghiệp vụ của `service2` | Nhóm `HourlyForecastService`, `DailyForecastService`, `WeatherHistoryService`, `CompareYesterdayService`; phối hợp `ForecastSnapshotService` để đọc dự báo đã lưu. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `service2` và MongoDB `weather_db` | `AdministrativeBoundaryRepository` → `administrative_boundaries`; `HourlyForecastRepository` → `hourly_forecasts`; `DailyForecastRepository` → `daily_forecasts`; `ObservedWeatherHistoryRepository` → `observed_weather_history`. Cache và cơ chế làm mới dự báo được lược giản ở mức kịch bản. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Tra cứu dự báo theo giờ/ngày hoặc dữ liệu thời tiết đã qua của một vị trí. Chức năng công khai; vị trí tồn tại. Tra cứu lịch sử cần khoảng ngày hợp lệ và có dữ liệu quan trắc tương ứng.

**Kịch bản:**

1. Người dùng chọn vị trí và chế độ xem trên giao diện dự báo và tra cứu thời tiết.
2. Giao diện dự báo và tra cứu thời tiết gửi vị trí, chế độ và tham số thời gian đến ForecastController.
3. ForecastController yêu cầu dịch vụ xử lý tra cứu thông tin thời tiết.
4. Dịch vụ xử lý yêu cầu kho dữ liệu đọc thông tin vị trí.
5. Kho dữ liệu trả vị trí phù hợp cho dịch vụ xử lý.
6. Nếu vị trí hoặc khoảng thời gian không hợp lệ, dịch vụ xử lý trả lỗi kiểm tra đầu vào cho ForecastController.
7. ForecastController trả thông báo cần sửa về giao diện dự báo và tra cứu thời tiết.
8. Giao diện dự báo và tra cứu thời tiết cho phép người dùng chọn lại vị trí hoặc thời gian.
9. Nếu yêu cầu hợp lệ và người dùng xem dự báo theo giờ hoặc ngày, dịch vụ xử lý yêu cầu kho dữ liệu đọc dự báo theo vị trí và thời gian.
10. Nếu người dùng xem thời tiết đã qua, dịch vụ xử lý yêu cầu kho dữ liệu đọc quan trắc lịch sử theo khoảng ngày.
11. Nếu người dùng đối chiếu hôm qua, dịch vụ xử lý yêu cầu kho dữ liệu đọc dự báo lưu trữ và quan trắc tương ứng.
12. Kho dữ liệu trả các bản ghi phù hợp với chế độ đã chọn cho dịch vụ xử lý.
13. Dịch vụ xử lý tổng hợp và ánh xạ dữ liệu phản hồi.
14. Dịch vụ xử lý trả chuỗi chỉ số và thông tin thời gian cho ForecastController.
15. ForecastController trả kết quả tra cứu về giao diện dự báo và tra cứu thời tiết.
16. Giao diện dự báo và tra cứu thời tiết hiển thị biểu đồ, bảng và ghi chú phần dữ liệu còn thiếu cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện dự báo và tra cứu thời tiết
    participant C as «control» ForecastController (service2)
    participant S as «control» Dịch vụ dự báo / lịch sử / đối chiếu
    participant D as Repository / weather_db (Lifeline gộp)
    U->>UI: Chọn vị trí và chế độ xem
    UI->>C: Gửi vị trí, chế độ và tham số thời gian
    C->>S: Tra cứu thông tin thời tiết
    S->>D: Đọc thông tin vị trí
    D-->>S: Vị trí phù hợp
    alt Vị trí hoặc khoảng thời gian không hợp lệ
        S-->>C: Lỗi kiểm tra đầu vào
        C-->>UI: Thông báo cần sửa
        UI-->>U: Cho chọn lại vị trí hoặc thời gian
    else Yêu cầu hợp lệ
        alt Xem dự báo theo giờ hoặc theo ngày
            S->>D: Đọc dự báo theo vị trí và thời gian
        else Xem thời tiết đã qua
            S->>D: Đọc quan trắc lịch sử theo khoảng ngày
        else Đối chiếu hôm qua
            S->>D: Đọc dự báo lưu trữ và quan trắc tương ứng
        end
        D-->>S: Các bản ghi phù hợp
        S->>S: Tổng hợp và ánh xạ dữ liệu phản hồi
        S-->>C: Chuỗi chỉ số và thông tin thời gian
        C-->>UI: Kết quả tra cứu
        UI-->>U: Biểu đồ, bảng và ghi chú phần thiếu
    end
```

**Hình 23: Biểu đồ tuần tự module dự báo và tra cứu thời tiết lịch sử**

**Kết quả:** Trả đúng loại dữ liệu và thời gian; dự báo thông thường dùng dữ liệu Open-Meteo, không gọi mô hình mô phỏng AI.

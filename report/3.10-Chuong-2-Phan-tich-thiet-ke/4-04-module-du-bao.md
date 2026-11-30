### 4.4. Module dự báo và tra cứu thời tiết lịch sử

Kịch bản này làm rõ tương tác của chức năng tại mục 2.4.

**Phạm vi đối chiếu với use case:** Hình chi tiết hóa luồng dự báo theo giờ/ngày và hai lựa chọn thay thế tại mục 2.4: xem thời tiết đã qua, đối chiếu hôm qua. Tra cứu lịch sử là chức năng công khai; quyền nghiên cứu của mục 2.8 không áp dụng cho nhánh này. Chọn địa điểm yêu thích và xem chất lượng không khí được mô tả trong use case, không vẽ riêng ở hình này.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. |
| C | **Control** | Tầng API của `service2` | `ForecastController`: tiếp nhận yêu cầu dự báo, lịch sử và đối chiếu. |
| S | **Control** | Tầng nghiệp vụ của `service2` | Nhóm `HourlyForecastService`, `DailyForecastService`, `WeatherHistoryService`, `CompareYesterdayService`; phối hợp `ForecastSnapshotService` để đọc dự báo đã lưu. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `service2` và MongoDB `weather_db` | `AdministrativeBoundaryRepository` → `administrative_boundaries`; `HourlyForecastRepository` → `hourly_forecasts`; `DailyForecastRepository` → `daily_forecasts`; `ObservedWeatherHistoryRepository` → `observed_weather_history`. Cache và cơ chế làm mới dự báo được lược giản ở mức kịch bản. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Tra cứu dự báo theo giờ/ngày hoặc dữ liệu thời tiết đã qua của một vị trí. Chức năng công khai; vị trí tồn tại. Tra cứu lịch sử cần khoảng ngày hợp lệ và có dữ liệu quan trắc tương ứng.

**Kịch bản tương tác chính:**

1. Người dùng mở chức năng **Dự báo thời tiết**.
2. Hệ thống hiển thị vị trí hiện tại hoặc vị trí mặc định cùng thông tin thời tiết đang có.
3. Người dùng tìm kiếm địa danh, chọn vị trí trên bản đồ hoặc cho phép sử dụng vị trí thiết bị.
4. Hệ thống xác định vị trí và hiển thị các chế độ tra cứu phù hợp.
5. Người dùng chọn dự báo theo giờ hoặc theo ngày; khi tra cứu thời tiết đã qua, người dùng chọn thêm khoảng ngày cần xem.
6. Hệ thống kiểm tra vị trí và thời gian, sau đó lấy đúng dữ liệu dự báo hoặc quan trắc lịch sử theo lựa chọn.
7. Hệ thống trả về các chỉ số thời tiết và hiển thị dưới dạng bảng hoặc biểu đồ, kèm thông tin thời gian và đơn vị đo.
8. Người dùng chọn một giờ hoặc ngày để xem chi tiết các chỉ số tại thời điểm đó.
9. Hệ thống hiển thị thông tin chi tiết và ghi chú các giá trị còn thiếu nếu có.

**Luồng thay thế và ngoại lệ:**

1. Người dùng không cấp quyền vị trí thiết bị. Hệ thống cho phép tìm kiếm và chọn địa điểm thủ công.
2. Người dùng chọn địa điểm không tìm thấy hoặc khoảng ngày không hợp lệ. Hệ thống thông báo và yêu cầu điều chỉnh lựa chọn.
3. Hệ thống không có dữ liệu cho một phần hoặc toàn bộ thời gian được hỏi. Hệ thống ghi rõ phần còn thiếu, không tự thay bằng số không hoặc dữ liệu của thời điểm khác.
4. Người dùng chọn đối chiếu ngày hôm trước trên chức năng hỗ trợ. Hệ thống hiển thị dự báo đã phát hành và quan trắc tương ứng để người dùng so sánh.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện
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

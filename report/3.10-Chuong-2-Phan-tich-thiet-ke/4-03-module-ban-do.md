### 4.3. Module xem bản đồ thời tiết thời gian thực

Kịch bản này làm rõ tương tác của chức năng tại mục 2.3.

**Phạm vi đối chiếu với use case:** Hình mô tả việc mở bản đồ, chọn lớp, khu vực và thời điểm tại mục 2.3; thể hiện nhánh không có dữ liệu và cảnh báo dữ liệu cũ. Tìm kiếm, định vị và các lớp phủ chuyên biệt là các tương tác bổ sung của cùng use case.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Giao diện bản đồ thời tiết: bản đồ, bộ chọn lớp dữ liệu, khu vực, mốc thời gian và chú giải; hiển thị dữ liệu cùng cảnh báo thời điểm cập nhật. |
| C | **Control** | Tầng API của `service1` | Nhóm `MapController`, `BoundaryController`, `WeatherMapController`: cung cấp cấu hình, ranh giới và giá trị thời tiết. |
| S | **Control** | Tầng nghiệp vụ của `service1` | Nhóm `MapConfigService`, `BoundaryService`, `WeatherQueryService`, `GridService`: dựng cấu hình và truy vấn dữ liệu hiển thị. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `service1` và MongoDB `weather_db` | Tiêu biểu: `WeatherLayerConfigRepository` → `weather_layer_configs`; `AdministrativeBoundaryRepository` → `administrative_boundaries`; `GridPointRepository` → `grid_points`; `RegionWeatherCurrentRepository` → `region_weather_current`; `WeatherGridForecastRepository` → `weather_grid_forecast`. Một số dữ liệu tham chiếu/cấu hình còn được đọc từ tài nguyên và cấu hình ứng dụng; cache được lược giản trong hình. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Hiển thị lớp dữ liệu thời tiết tại khu vực và mốc thời gian người dùng chọn. Chức năng công khai; cấu hình lớp và dữ liệu tương ứng đã được tác vụ nền thu thập. Thiết bị hỗ trợ bản đồ.

**Kịch bản:**

1. Người dùng mở chức năng Bản đồ trên giao diện bản đồ thời tiết.
2. Giao diện bản đồ thời tiết yêu cầu API bản đồ cung cấp cấu hình lớp, ranh giới và các mốc thời gian khả dụng.
3. API bản đồ yêu cầu dịch vụ xử lý đọc cấu hình và dữ liệu tham chiếu.
4. Dịch vụ xử lý yêu cầu kho dữ liệu truy vấn cấu hình và ranh giới.
5. Kho dữ liệu trả dữ liệu tham chiếu cho dịch vụ xử lý.
6. Dịch vụ xử lý trả cấu hình bản đồ cho API bản đồ.
7. API bản đồ trả thông tin dựng bản đồ về giao diện bản đồ thời tiết.
8. Giao diện bản đồ thời tiết hiển thị bản đồ và danh sách lớp cho người dùng.
9. Người dùng chọn lớp dữ liệu, khu vực và thời điểm trên giao diện bản đồ thời tiết.
10. Giao diện bản đồ thời tiết gửi yêu cầu truy vấn dữ liệu bản đồ đến API bản đồ.
11. API bản đồ yêu cầu dịch vụ xử lý kiểm tra lựa chọn và lấy dữ liệu.
12. Dịch vụ xử lý yêu cầu kho dữ liệu đọc dữ liệu lưới hoặc dữ liệu theo đơn vị hành chính.
13. Kho dữ liệu trả dữ liệu cùng thời điểm cập nhật cho dịch vụ xử lý.
14. Nếu lựa chọn không hợp lệ hoặc không có dữ liệu, dịch vụ xử lý trả lỗi hoặc kết quả không có dữ liệu cho API bản đồ.
15. API bản đồ chuyển thông tin phản hồi về giao diện bản đồ thời tiết.
16. Nếu mốc thời gian nằm ngoài phạm vi hỗ trợ, giao diện bản đồ thời tiết tự đưa lựa chọn về mốc hợp lệ gần nhất.
17. Giao diện bản đồ thời tiết thông báo cho người dùng và hiển thị lựa chọn hợp lệ.
18. Nếu có dữ liệu, dịch vụ xử lý trả giá trị của lớp và thông tin thời điểm cho API bản đồ.
19. API bản đồ trả dữ liệu hiển thị bản đồ về giao diện bản đồ thời tiết.
20. Giao diện bản đồ thời tiết cập nhật màu, chú giải và đơn vị đo để người dùng quan sát.
21. Nếu dữ liệu cũ so với ngưỡng hiển thị, giao diện bản đồ thời tiết cảnh báo thời điểm cập nhật cho người dùng.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện bản đồ thời tiết
    participant C as «control» API bản đồ (service1)
    participant S as «control» Dịch vụ cấu hình / lưới / thời tiết
    participant D as Repository / weather_db (Lifeline gộp)
    U->>UI: Mở Bản đồ
    UI->>C: Lấy cấu hình lớp, ranh giới và mốc khả dụng
    C->>S: Đọc cấu hình và dữ liệu tham chiếu
    S->>D: Truy vấn cấu hình và ranh giới
    D-->>S: Dữ liệu tham chiếu
    S-->>C: Cấu hình bản đồ
    C-->>UI: Thông tin dựng bản đồ
    UI-->>U: Bản đồ và danh sách lớp
    U->>UI: Chọn lớp, khu vực và thời điểm
    UI->>C: Truy vấn dữ liệu bản đồ
    C->>S: Kiểm tra lựa chọn và lấy dữ liệu
    S->>D: Đọc dữ liệu lưới hoặc theo đơn vị hành chính
    D-->>S: Dữ liệu và thời điểm cập nhật
    alt Lựa chọn không hợp lệ hoặc không có dữ liệu
        S-->>C: Lỗi hoặc kết quả không có dữ liệu
        C-->>UI: Thông tin phản hồi
        opt Mốc thời gian ngoài phạm vi
            UI->>UI: Đưa lựa chọn về mốc hợp lệ gần nhất
        end
        UI-->>U: Thông báo và hiển thị lựa chọn hợp lệ
    else Có dữ liệu
        S-->>C: Giá trị lớp và thông tin thời điểm
        C-->>UI: Dữ liệu hiển thị bản đồ
        UI-->>U: Cập nhật màu, chú giải và đơn vị
        opt Dữ liệu cũ so với ngưỡng hiển thị
            UI-->>U: Cảnh báo thời điểm cập nhật
        end
    end
```

**Hình 22: Biểu đồ tuần tự module xem bản đồ thời tiết thời gian thực**

**Kết quả:** Bản đồ thể hiện dữ liệu của đúng lựa chọn; các yêu cầu xem không mặc định kích hoạt tải trực tiếp từ nguồn thời tiết ngoài.

### 4.3. Module xem bản đồ thời tiết

Kịch bản này làm rõ tương tác của chức năng tại mục 2.3.

**Phạm vi đối chiếu với use case:** Hình mô tả việc mở bản đồ, chọn lớp, khu vực và thời điểm tại mục 2.3; thể hiện nhánh không có dữ liệu và cảnh báo dữ liệu cũ. Tìm kiếm, định vị và các lớp phủ chuyên biệt là các tương tác bổ sung của cùng use case.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. |
| C | **Control** | Tầng API của `service1` | Nhóm `MapController`, `BoundaryController`, `WeatherMapController`: cung cấp cấu hình, ranh giới và giá trị thời tiết. |
| S | **Control** | Tầng nghiệp vụ của `service1` | Nhóm `MapConfigService`, `BoundaryService`, `WeatherQueryService`, `GridService`: dựng cấu hình và truy vấn dữ liệu hiển thị. |
| D | **Lifeline thường** — nhóm Repository/Database | Repository của `service1` và MongoDB `weather_db` | Tiêu biểu: `WeatherLayerConfigRepository` → `weather_layer_configs`; `AdministrativeBoundaryRepository` → `administrative_boundaries`; `GridPointRepository` → `grid_points`; `RegionWeatherCurrentRepository` → `region_weather_current`; `WeatherGridForecastRepository` → `weather_grid_forecast`. Một số dữ liệu tham chiếu/cấu hình còn được đọc từ tài nguyên và cấu hình ứng dụng; cache được lược giản trong hình. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Hiển thị lớp dữ liệu thời tiết tại khu vực và mốc thời gian người dùng chọn. Chức năng công khai; cấu hình lớp và dữ liệu tương ứng đã được tác vụ nền thu thập. Thiết bị hỗ trợ bản đồ.

**Kịch bản tương tác chính:**

1. Người dùng mở chức năng **Bản đồ thời tiết**.
2. Hệ thống hiển thị bản đồ Việt Nam, lớp thời tiết mặc định, danh sách lớp và chú giải.
3. Người dùng chọn lớp dữ liệu muốn xem, chẳng hạn nhiệt độ, lượng mưa hoặc gió.
4. Hệ thống kiểm tra lựa chọn và hiển thị giá trị của lớp dữ liệu tương ứng trên bản đồ.
5. Người dùng chọn tỉnh hoặc xã, thay đổi mức phóng to và chọn mốc thời gian cần quan sát.
6. Hệ thống lấy dữ liệu phù hợp với khu vực và thời điểm đã chọn, đồng thời cập nhật bản đồ, chú giải và đơn vị đo.
7. Người dùng xem thông tin tại khu vực đang quan tâm.
8. Hệ thống hiển thị thời điểm dữ liệu để người dùng nhận biết độ mới của thông tin.

**Luồng thay thế và ngoại lệ:**

1. Người dùng chọn lớp hoặc thời điểm chưa có dữ liệu. Hệ thống thông báo thiếu dữ liệu và cho phép chọn lại.
2. Người dùng chọn mốc thời gian nằm ngoài phạm vi hỗ trợ. Hệ thống thông báo và đưa lựa chọn về mốc hợp lệ gần nhất.
3. Hệ thống nhận thấy dữ liệu đã cũ so với ngưỡng hiển thị. Hệ thống ghi rõ thời điểm cập nhật và cảnh báo độ mới.
4. Người dùng bật lớp phủ biển, bão hoặc lũ. Hệ thống hiển thị dữ liệu lớp phủ nếu khả dụng; nếu tải thất bại, hệ thống thông báo và giữ bản đồ chính.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện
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

**Hình 22: Biểu đồ tuần tự module xem bản đồ thời tiết**

**Kết quả:** Bản đồ thể hiện dữ liệu của đúng lựa chọn; các yêu cầu xem không mặc định kích hoạt tải trực tiếp từ nguồn thời tiết ngoài.

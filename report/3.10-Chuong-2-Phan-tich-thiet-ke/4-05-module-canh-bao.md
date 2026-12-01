### 4.5. Module xem cảnh báo thời tiết và quản lý địa điểm yêu thích

Kịch bản này làm rõ tương tác của chức năng tại mục 2.5.

**Phạm vi đối chiếu với use case:** Hình mô tả luồng xem cảnh báo và lưu địa điểm/khung giờ của mục 2.5. Việc xem cảnh báo công khai; riêng lưu thông tin cá nhân cần phiên hợp lệ. Danh sách cảnh báo rỗng và lỗi tải dữ liệu là hai tình huống khác nhau theo đặc tả.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Giao diện cảnh báo và địa điểm yêu thích: bộ chọn tỉnh, danh sách và chi tiết cảnh báo, phần lưu địa điểm cùng khung giờ theo tài khoản. |
| C | **Control** | Tầng API của `service1` | `AdvisoryController` và `FavoriteController`: tiếp nhận truy vấn cảnh báo, lưu địa điểm và khung giờ. |
| S | **Control** | Tầng nghiệp vụ của `service1` | `AdvisoryService` và `FavoriteService`; phối hợp `WeatherSnapshotService`, `MarineService`, `StormService`, `FloodService` khi cần. |
| D | **Lifeline thường** — nhóm Repository/Database | Nhóm lưu trữ của `service1`: repository/MongoDB và bộ nhớ đệm Hazelcast | `UserPreferenceRepository` → `weather_db.user_preferences` để lưu địa điểm/khung giờ. Dữ liệu liên quan gồm `marine_forecasts`, `tropical_cyclones`, `river_stations`, `river_discharge` qua các repository tương ứng. Snapshot cảnh báo và chuỗi dự báo được truy cập qua `GeoCache` trên Hazelcast; không có collection MongoDB riêng mang tên “cảnh báo” trong kịch bản này. `ForecastServiceClient` gọi `service2` khi cần lấy chuỗi dự báo. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Xem cảnh báo theo tỉnh, lưu địa điểm quan tâm và khung giờ đi làm để sử dụng lại. Xem cảnh báo công khai; lưu địa điểm và khung giờ phải có JWT hợp lệ. Tỉnh và dữ liệu khung giờ đáp ứng quy tắc kiểm tra.

**Kịch bản:**

1. Người dùng mở cảnh báo và chọn tỉnh trên giao diện cảnh báo và địa điểm yêu thích.
2. Giao diện cảnh báo và địa điểm yêu thích yêu cầu API cảnh báo và địa điểm lấy cảnh báo theo khu vực.
3. API yêu cầu dịch vụ xử lý đọc cảnh báo và thông tin liên quan.
4. Dịch vụ xử lý yêu cầu kho dữ liệu đọc snapshot cảnh báo, chuỗi dự báo trong bộ nhớ đệm và dữ liệu liên quan.
5. Kho dữ liệu trả kết quả cảnh báo cho dịch vụ xử lý.
6. Dịch vụ xử lý trả danh sách cảnh báo, mức độ và thời gian cho API.
7. API trả thông tin cảnh báo về giao diện cảnh báo và địa điểm yêu thích.
8. Giao diện cảnh báo và địa điểm yêu thích hiển thị chi tiết cảnh báo cho người dùng.
9. Khi muốn lưu địa điểm hoặc khung giờ, người dùng chọn địa điểm, nhập giờ và chọn Lưu trên giao diện cảnh báo và địa điểm yêu thích.
10. Giao diện cảnh báo và địa điểm yêu thích gửi yêu cầu cập nhật kèm JWT đến API.
11. Nếu chưa có phiên hợp lệ, API trả phản hồi từ chối yêu cầu được bảo vệ về giao diện cảnh báo và địa điểm yêu thích.
12. Giao diện cảnh báo và địa điểm yêu thích mời người dùng đăng nhập.
13. Nếu có phiên hợp lệ, API yêu cầu dịch vụ xử lý lưu lựa chọn theo tài khoản.
14. Dịch vụ xử lý kiểm tra tỉnh, khung giờ và giới hạn cho phép.
15. Nếu dữ liệu không hợp lệ, dịch vụ xử lý trả lỗi cho API và không ghi cập nhật.
16. API trả nội dung cần sửa về giao diện cảnh báo và địa điểm yêu thích.
17. Giao diện cảnh báo và địa điểm yêu thích giữ lựa chọn đã lưu của người dùng.
18. Nếu dữ liệu hợp lệ, dịch vụ xử lý yêu cầu kho dữ liệu cập nhật tùy chọn của người dùng.
19. Kho dữ liệu trả danh sách sau cập nhật cho dịch vụ xử lý.
20. Dịch vụ xử lý trả địa điểm và thông tin liên quan cho API.
21. API trả kết quả lưu về giao diện cảnh báo và địa điểm yêu thích.
22. Giao diện cảnh báo và địa điểm yêu thích cập nhật danh sách cá nhân để người dùng xem.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện cảnh báo và địa điểm yêu thích
    participant C as «control» API cảnh báo và địa điểm (service1)
    participant S as «control» AdvisoryService / FavoriteService
    participant D as Repository / MongoDB và Hazelcast (Lifeline gộp)
    U->>UI: Mở cảnh báo và chọn tỉnh
    UI->>C: Lấy cảnh báo theo khu vực
    C->>S: Đọc cảnh báo và thông tin liên quan
    S->>D: Đọc snapshot/chuỗi dự báo trong cache và dữ liệu liên quan
    D-->>S: Kết quả cảnh báo
    S-->>C: Danh sách, mức độ và thời gian
    C-->>UI: Thông tin cảnh báo
    UI-->>U: Hiển thị chi tiết
    opt Người dùng lưu địa điểm hoặc khung giờ
        U->>UI: Chọn địa điểm, nhập giờ và chọn Lưu
        UI->>C: Gửi cập nhật kèm JWT
        alt Chưa có phiên hợp lệ
            C-->>UI: Từ chối yêu cầu được bảo vệ
            UI-->>U: Mời đăng nhập
        else Có phiên hợp lệ
            C->>S: Lưu lựa chọn theo tài khoản
            S->>S: Kiểm tra tỉnh, khung giờ và giới hạn
            alt Dữ liệu không hợp lệ
                S-->>C: Lỗi, không ghi cập nhật
                C-->>UI: Nội dung cần sửa
                UI-->>U: Giữ lựa chọn đã lưu
            else Dữ liệu hợp lệ
                S->>D: Cập nhật tùy chọn của người dùng
                D-->>S: Danh sách sau cập nhật
                S-->>C: Địa điểm và thông tin liên quan
                C-->>UI: Kết quả lưu
                UI-->>U: Cập nhật danh sách cá nhân
            end
        end
    end
```

**Hình 24: Biểu đồ tuần tự module xem cảnh báo thời tiết và quản lý địa điểm yêu thích**

**Kết quả:** Cảnh báo được trình bày theo dữ liệu sẵn có; địa điểm và khung giờ được lưu riêng theo tài khoản.

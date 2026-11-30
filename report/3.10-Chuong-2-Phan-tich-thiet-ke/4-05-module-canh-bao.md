### 4.5. Module cảnh báo và địa điểm yêu thích

Kịch bản này làm rõ tương tác của chức năng tại mục 2.5.

**Phạm vi đối chiếu với use case:** Hình mô tả luồng xem cảnh báo và lưu địa điểm/khung giờ của mục 2.5. Việc xem cảnh báo công khai; riêng lưu thông tin cá nhân cần phiên hợp lệ. Danh sách cảnh báo rỗng và lỗi tải dữ liệu là hai tình huống khác nhau theo đặc tả.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày của ứng dụng khách | Màn hình hoặc thành phần giao diện tương ứng; chỉ trao đổi với backend qua API. |
| C | **Control** | Tầng API của `service1` | `AdvisoryController` và `FavoriteController`: tiếp nhận truy vấn cảnh báo, lưu địa điểm và khung giờ. |
| S | **Control** | Tầng nghiệp vụ của `service1` | `AdvisoryService` và `FavoriteService`; phối hợp `WeatherSnapshotService`, `MarineService`, `StormService`, `FloodService` khi cần. |
| D | **Lifeline thường** — nhóm Repository/Database | Nhóm lưu trữ của `service1`: repository/MongoDB và bộ nhớ đệm Hazelcast | `UserPreferenceRepository` → `weather_db.user_preferences` để lưu địa điểm/khung giờ. Dữ liệu liên quan gồm `marine_forecasts`, `tropical_cyclones`, `river_stations`, `river_discharge` qua các repository tương ứng. Snapshot cảnh báo và chuỗi dự báo được truy cập qua `GeoCache` trên Hazelcast; không có collection MongoDB riêng mang tên “cảnh báo” trong kịch bản này. `ForecastServiceClient` gọi `service2` khi cần lấy chuỗi dự báo. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Xem cảnh báo theo tỉnh, lưu địa điểm quan tâm và khung giờ đi làm để sử dụng lại. Xem cảnh báo công khai; lưu địa điểm và khung giờ phải có JWT hợp lệ. Tỉnh và dữ liệu khung giờ đáp ứng quy tắc kiểm tra.

**Kịch bản tương tác chính:**

1. Người dùng mở phần **Cảnh báo thời tiết**.
2. Hệ thống hiển thị danh sách khu vực có cảnh báo, loại hiện tượng, mức độ và thời gian hiệu lực.
3. Người dùng chọn một tỉnh cần theo dõi.
4. Hệ thống hiển thị cảnh báo chi tiết của tỉnh và thông tin liên quan đến khung giờ đi làm nếu đã có cài đặt.
5. Người dùng đã đăng nhập chọn **Lưu địa điểm** để thêm tỉnh vào danh sách quan tâm.
6. Hệ thống kiểm tra địa điểm, lưu lựa chọn theo tài khoản và trả về danh sách đã cập nhật.
7. Người dùng nhập hoặc điều chỉnh khung giờ đi làm rồi chọn **Lưu**.
8. Hệ thống kiểm tra khung giờ, lưu thông tin hợp lệ và thông báo thành công.
9. Người dùng xem lại địa điểm yêu thích và đánh giá thời tiết trong khung giờ đã lưu.

**Luồng thay thế và ngoại lệ:**

1. Khách chưa đăng nhập yêu cầu lưu địa điểm hoặc khung giờ. Hệ thống mời khách đăng nhập trước khi lưu, nhưng vẫn cho xem cảnh báo công khai.
2. Người dùng nhập khung giờ sai hoặc chọn địa điểm không hợp lệ. Hệ thống thông báo nội dung cần sửa và giữ lựa chọn đã lưu trước đó.
3. Hệ thống không có cảnh báo hiện hành cho khu vực. Hệ thống hiển thị trạng thái chưa có cảnh báo thay vì báo lỗi truy cập dữ liệu.
4. Hệ thống không lấy được dữ liệu cảnh báo. Hệ thống thông báo chưa thể tải thông tin để người dùng thử lại.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện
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

**Hình 24: Biểu đồ tuần tự module cảnh báo và địa điểm yêu thích**

**Kết quả:** Cảnh báo được trình bày theo dữ liệu sẵn có; địa điểm và khung giờ được lưu riêng theo tài khoản.

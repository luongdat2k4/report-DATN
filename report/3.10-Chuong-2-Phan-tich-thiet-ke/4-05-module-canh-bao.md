### 4.5. Module xem cảnh báo thời tiết và quản lý địa điểm yêu thích

Hai nền tảng dùng chung module nhưng có kịch bản tương tác riêng. Phần web giữ các tương tác của giao diện web; phần app dưới đây đối chiếu mã DATN_Mobile và kịch bản tại mục 2.5 cùng biểu đồ hoạt động tại mục 3.5. Các hình dùng hậu tố a cho web và b cho app.

**Luồng trên web**

Kịch bản này làm rõ tương tác của chức năng tại mục 2.5.

**Phạm vi đối chiếu với use case:** Hình mô tả luồng xem cảnh báo và lưu địa điểm/khung giờ của mục 2.5. Việc xem cảnh báo công khai; riêng lưu thông tin cá nhân cần phiên hợp lệ. Danh sách cảnh báo rỗng và lỗi tải dữ liệu là hai tình huống khác nhau theo đặc tả.

**Các đối tượng tham gia và loại UML khi vẽ:**

| Ký hiệu | Loại UML cần chọn | Thuộc thành phần / tầng | Đối tượng hoặc dữ liệu tương ứng trong backend |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài hệ thống | Người sử dụng chức năng, với trạng thái đăng nhập/vai trò theo điều kiện của kịch bản. |
| UI | **Boundary** | Tầng trình bày web | Giao diện cảnh báo và địa điểm yêu thích: bộ chọn tỉnh, danh sách và chi tiết cảnh báo, phần lưu địa điểm cùng khung giờ theo tài khoản. |
| C | **Control** | Tầng API của `service1` | `AdvisoryController` và `FavoriteController`: tiếp nhận truy vấn cảnh báo, lưu địa điểm và khung giờ. |
| S | **Control** | Tầng nghiệp vụ của `service1` | `AdvisoryService` và `FavoriteService`; phối hợp `WeatherSnapshotService`, `MarineService`, `StormService`, `FloodService` khi cần. |
| D | **Lifeline thường** — nhóm Repository/Database | Nhóm lưu trữ của `service1`: repository/MongoDB và bộ nhớ đệm Hazelcast | `UserPreferenceRepository` → `weather_db.user_preferences` để lưu địa điểm/khung giờ. Dữ liệu liên quan gồm `marine_forecasts`, `tropical_cyclones`, `river_stations`, `river_discharge` qua các repository tương ứng. Snapshot cảnh báo và chuỗi dự báo được truy cập qua `GeoCache` trên Hazelcast; không có collection MongoDB riêng mang tên “cảnh báo” trong kịch bản này. `ForecastServiceClient` gọi `service2` khi cần lấy chuỗi dự báo. |

**Cách chọn ký hiệu khi vẽ:** Chọn Actor cho `U`, Boundary cho `UI`, Control cho các đối tượng xử lý ghi trong bảng. Các thành phần lưu trữ và dịch vụ phối hợp dùng Lifeline thông thường. Với `D`, nếu vẽ chi tiết thì tách các repository thành Lifeline ghi `«repository»` và MongoDB thành Lifeline ghi `«database»` (hoặc biểu tượng Database nếu công cụ hỗ trợ); trong hình hiện tại, `D` là đường sống gộp. Các model dữ liệu là Entity về vai trò phân tích nhưng không có nghĩa phải thêm một đường sống Entity cho từng collection.

**Mục tiêu và điều kiện:** Xem cảnh báo theo tỉnh, lưu địa điểm quan tâm và khung giờ đi làm để sử dụng lại. Xem cảnh báo công khai; lưu địa điểm và khung giờ phải có JWT hợp lệ. Tỉnh và dữ liệu khung giờ đáp ứng quy tắc kiểm tra.

**Kịch bản trên web:**

1. Người dùng mở cảnh báo và chọn tỉnh trên giao diện cảnh báo và địa điểm yêu thích.
2. Giao diện cảnh báo và giờ đi làm gọi hàm "`AdvisoryController.region(regionCode, commute, user)`" để lấy cảnh báo theo khu vực.
3. Bộ điều khiển gọi hàm "`AdvisoryService.region(regionCode, commute, userId)`" để đọc cảnh báo và thông tin liên quan.
4. Dịch vụ xử lý gọi hàm "`GeoCache.getJson(...)`" để đọc snapshot/chuỗi dự báo trong cache và dữ liệu liên quan.
5. Kho dữ liệu trả kết quả cảnh báo cho dịch vụ xử lý.
6. Dịch vụ xử lý trả danh sách cảnh báo, mức độ và thời gian cho bộ điều khiển.
7. Bộ điều khiển trả thông tin cảnh báo về giao diện cảnh báo và địa điểm yêu thích.
8. Giao diện cảnh báo và địa điểm yêu thích hiển thị chi tiết cảnh báo cho người dùng.
9. Khi muốn lưu địa điểm hoặc khung giờ, người dùng chọn địa điểm, nhập giờ và chọn Lưu trên giao diện cảnh báo và địa điểm yêu thích.
10. Giao diện cảnh báo và giờ đi làm gọi các hàm "`FavoriteController.save(request, user)`" hoặc "`FavoriteController.saveCommute(request, user)`" để gửi cập nhật kèm JWT.
11. Nếu chưa có phiên hợp lệ, bộ điều khiển trả phản hồi từ chối yêu cầu được bảo vệ về giao diện cảnh báo và địa điểm yêu thích.
12. Giao diện cảnh báo và địa điểm yêu thích mời người dùng đăng nhập.
13. Nếu có phiên hợp lệ, bộ điều khiển gọi các hàm "`FavoriteService.saveRegions(userId, request)`" hoặc "`FavoriteService.saveCommuteWindows(userId, request)`" để lưu lựa chọn theo tài khoản.
14. Dịch vụ xử lý thực hiện các lời gọi "`UnitCatalog.province(code)`", "`AdvisoryService.validateWindows(windows)`" để kiểm tra tỉnh, khung giờ và giới hạn.
15. Nếu dữ liệu không hợp lệ, dịch vụ xử lý trả lỗi cho bộ điều khiển và không ghi cập nhật.
16. Bộ điều khiển trả nội dung cần sửa về giao diện cảnh báo và địa điểm yêu thích.
17. Giao diện cảnh báo và địa điểm yêu thích giữ lựa chọn đã lưu của người dùng.
18. Nếu dữ liệu hợp lệ, dịch vụ xử lý gọi các hàm "`UserPreferenceRepository.setWatchedRegionCodes(...)`" hoặc "`UserPreferenceRepository.setCommuteWindows(...)`" để cập nhật tùy chọn của người dùng.
19. Kho dữ liệu trả danh sách sau cập nhật cho dịch vụ xử lý.
20. Dịch vụ xử lý trả địa điểm và thông tin liên quan cho bộ điều khiển.
21. Bộ điều khiển trả kết quả lưu về giao diện cảnh báo và địa điểm yêu thích.
22. Giao diện cảnh báo và địa điểm yêu thích cập nhật danh sách cá nhân để người dùng xem.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng
    participant UI as «boundary» Giao diện cảnh báo và địa điểm yêu thích trên web
    participant C as «control» AdvisoryController / FavoriteController
    participant S as «control» AdvisoryService / FavoriteService
    participant D as Repository / MongoDB và Hazelcast (Lifeline gộp)
    U->>UI: Mở cảnh báo và chọn tỉnh
    UI->>C: AdvisoryController.region(regionCode, commute, user)
    C->>S: AdvisoryService.region(regionCode, commute, userId)
    S->>D: GeoCache.getJson(...)
    D-->>S: Kết quả cảnh báo
    S-->>C: Danh sách, mức độ và thời gian
    C-->>UI: Thông tin cảnh báo
    UI-->>U: Hiển thị chi tiết
    opt Người dùng lưu địa điểm hoặc khung giờ
        U->>UI: Chọn địa điểm, nhập giờ và chọn Lưu
        UI->>C: FavoriteController.save(request, user) / FavoriteController.saveCommute(request, user)
        alt Chưa có phiên hợp lệ
            C-->>UI: Từ chối yêu cầu được bảo vệ
            UI-->>U: Mời đăng nhập
        else Có phiên hợp lệ
            C->>S: FavoriteService.saveRegions(userId, request) / FavoriteService.saveCommuteWindows(userId, request)
            S->>S: UnitCatalog.province(code)#59; AdvisoryService.validateWindows(windows)
            alt Dữ liệu không hợp lệ
                S-->>C: Lỗi, không ghi cập nhật
                C-->>UI: Nội dung cần sửa
                UI-->>U: Giữ lựa chọn đã lưu
            else Dữ liệu hợp lệ
                S->>D: UserPreferenceRepository.setWatchedRegionCodes(...) / UserPreferenceRepository.setCommuteWindows(...)
                D-->>S: Danh sách sau cập nhật
                S-->>C: Địa điểm và thông tin liên quan
                C-->>UI: Kết quả lưu
                UI-->>U: Cập nhật danh sách cá nhân
            end
        end
    end
```

**Hình 24a: Biểu đồ tuần tự module xem cảnh báo thời tiết và quản lý địa điểm yêu thích trên web**

**Mã PlantUML tương ứng:**

```plantuml
@startuml
skinparam dpi 100
skinparam backgroundColor White
skinparam shadowing false
skinparam defaultFontName Arial
skinparam defaultFontSize 14
skinparam BoxPadding 5
skinparam MaxMessageSize 150
skinparam RoundCorner 12
skinparam responseMessageBelowArrow true

skinparam sequence {
    ArrowColor Black
    ArrowThickness 1
    ArrowFontSize 13
    ArrowFontColor Black
    ActorBackgroundColor #87CEEB
    ActorBorderColor #407B91
    ActorFontSize 14
    ParticipantBackgroundColor #87CEEB
    ParticipantBorderColor #407B91
    ParticipantFontColor Black
    ParticipantFontSize 14
    ParticipantBorderThickness 1
    LifeLineBorderColor Black
    LifeLineBackgroundColor #E8F5FC
    LifeLineBorderThickness 1
    GroupBackgroundColor White
    GroupBorderColor Black
    GroupBorderThickness 1
    GroupHeaderFontSize 13
    GroupFontSize 13
    GroupFontColor Black
    GroupHeaderFontColor Black
    DividerBackgroundColor White
    DividerBorderColor Black
    MessageAlign center
}

hide footbox
autonumber
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng" as U
participant "«boundary»\nGiao diện cảnh báo và địa\nđiểm yêu thích trên web" as UI
participant "«control»\nAdvisoryController /\nFavoriteController" as C
participant "«control»\nAdvisoryService /\nFavoriteService" as S
participant "Repository / MongoDB và\nHazelcast (Lifeline gộp)" as D
U -> UI : Mở cảnh báo và chọn tỉnh
UI -> C : AdvisoryController.region(regionCode, commute, user)
C -> S : AdvisoryService.region(regionCode, commute, userId)
S -> D : GeoCache.getJson(...)
activate D
D --> S : Kết quả cảnh báo
deactivate D
S --> C : Danh sách, mức độ và thời gian
C --> UI : Thông tin cảnh báo
UI --> U : Hiển thị chi tiết
opt Người dùng lưu địa điểm hoặc khung giờ
    U -> UI : Chọn địa điểm, nhập giờ và chọn Lưu
    UI -> C : FavoriteController.save(request, user) /\nFavoriteController.saveCommute(request, user)
    alt Chưa có phiên hợp lệ
        C --> UI : Từ chối yêu cầu được bảo vệ
        UI --> U : Mời đăng nhập
    else Có phiên hợp lệ
        C -> S : FavoriteService.saveRegions(userId, request) /\nFavoriteService.saveCommuteWindows(userId, request)
        activate S
        S -> S : UnitCatalog.province(code);\nAdvisoryService.validateWindows(windows)
        deactivate S
        alt Dữ liệu không hợp lệ
            S --> C : Lỗi, không ghi cập nhật
            C --> UI : Nội dung cần sửa
            UI --> U : Giữ lựa chọn đã lưu
        else Dữ liệu hợp lệ
            S -> D : UserPreferenceRepository.setWatchedRegionCodes(...) /\nUserPreferenceRepository.setCommuteWindows(...)
            activate D
            D --> S : Danh sách sau cập nhật
            deactivate D
            S --> C : Địa điểm và thông tin liên quan
            C --> UI : Kết quả lưu
            UI --> U : Cập nhật danh sách cá nhân
        end
    end
end
@enduml
```

**Kết quả:** Cảnh báo được trình bày theo dữ liệu sẵn có; địa điểm và khung giờ được lưu riêng theo tài khoản.

**Luồng trên ứng dụng di động**

**Các đối tượng tham gia trên app:**

| Ký hiệu | Loại UML | Thành phần / tầng | Ánh xạ và trách nhiệm |
|---|---|---|---|
| U | **Actor** | Tác nhân bên ngoài | Người dùng trên ứng dụng di động; điều kiện tài khoản theo kịch bản. |
| UI | **Boundary** | Tầng trình bày Flutter | `MapAdvisorySheetWidget`, `MapCommuteOutlookWidget`, `AccountSettingsScreen(commute: true)`: Cảnh báo bản đồ và giờ đi làm trên app. |
| M | **Control** | Xử lý và giao tiếp API phía app | `WeatherMapRepositories`, `WeatherMapService`, `AccountSettingsService` và trạng thái màn hình cài đặt. Đây là xử lý phía thiết bị, không phải repository truy cập MongoDB trực tiếp. |
| C | **Control** | Tầng API của `service1` | `AdvisoryController` và `FavoriteController`: tiếp nhận truy vấn cảnh báo, lưu địa điểm và khung giờ. |
| S | **Control** | Tầng nghiệp vụ của `service1` | `AdvisoryService` và `FavoriteService`; phối hợp `WeatherSnapshotService`, `MarineService`, `StormService`, `FloodService` khi cần. |
| D | **Lifeline thường** — nhóm Repository/Database | Nhóm lưu trữ của `service1`: repository/MongoDB và bộ nhớ đệm Hazelcast | `UserPreferenceRepository` → `weather_db.user_preferences` để lưu địa điểm/khung giờ. Dữ liệu liên quan gồm `marine_forecasts`, `tropical_cyclones`, `river_stations`, `river_discharge` qua các repository tương ứng. Snapshot cảnh báo và chuỗi dự báo được truy cập qua `GeoCache` trên Hazelcast; không có collection MongoDB riêng mang tên “cảnh báo” trong kịch bản này. `ForecastServiceClient` gọi `service2` khi cần lấy chuỗi dự báo. |

**Mục tiêu và điều kiện trên app:** Người dùng đã vào app xem cảnh báo, kết luận mưa giờ đi làm và lưu khung giờ theo tài khoản. Không bao gồm thao tác thêm/xóa địa điểm yêu thích của web.

**Kịch bản trên app:**

1. Người dùng mở Cảnh báo từ Bản đồ trên giao diện cảnh báo và giờ đi làm.
2. Giao diện cảnh báo và giờ đi làm trên app gọi hàm "`WeatherMapRepositories.loadAdvisories()`" để tải danh sách cảnh báo.
3. Bộ xử lý cảnh báo và giờ đi làm trên app gọi hàm "`AdvisoryController.all()`" để lấy danh sách cảnh báo.
4. Bộ điều khiển gọi hàm "`AdvisoryService.all()`" để lấy cảnh báo.
5. Dịch vụ xử lý gọi hàm "`GeoCache.getJson(...)`" để đọc snapshot cảnh báo và dữ liệu liên quan.
6. Dịch vụ cảnh báo và địa điểm trả danh sách và thời điểm hoặc lỗi cho bộ điều khiển cảnh báo và địa điểm.
7. Bộ điều khiển cảnh báo và địa điểm trả kết quả cho bộ xử lý cảnh báo và cài đặt trên app.
8. Nếu tải lỗi, bộ xử lý cảnh báo và cài đặt trên app trả phản hồi để giao diện cảnh báo và giờ đi làm báo lỗi và cho Thử lại.
9. Nếu tải thành công, bộ xử lý cảnh báo và cài đặt trên app trả các nhóm tỉnh hoặc trạng thái trống cho giao diện cảnh báo và giờ đi làm.
10. Nếu người dùng lọc / mở rộng nhóm, người dùng chọn hôm nay, nguy hiểm hoặc mở nhóm tỉnh trên giao diện cảnh báo và giờ đi làm.
11. Giao diện cảnh báo và giờ đi làm trên app gọi hàm "`setState(...)`" để cập nhật bộ lọc.
12. Bộ xử lý cảnh báo và cài đặt trên app trả danh sách và ký hiệu theo dữ liệu đã tải cho giao diện cảnh báo và giờ đi làm.
13. Nếu xem mưa giờ đi làm tại khu vực, người dùng chọn Mưa giờ đi làm trong bảng thông tin trên giao diện cảnh báo và giờ đi làm.
14. Giao diện cảnh báo và giờ đi làm trên app gọi hàm "`_CommuteSheetState.fetch()`" để tra cứu tỉnh chứa khu vực.
15. Bộ xử lý cảnh báo và giờ đi làm trên app gọi hàm "`AdvisoryController.region(regionCode, commute, user)`" để lấy cảnh báo và kết luận theo tỉnh.
16. Bộ điều khiển gọi hàm "`AdvisoryService.region(regionCode, commute, userId)`" để lấy kết luận theo khung giờ phù hợp.
17. Dịch vụ cảnh báo và địa điểm trả kết luận hoặc lỗi cho bộ điều khiển cảnh báo và địa điểm.
18. Bộ điều khiển cảnh báo và địa điểm trả kết quả cho bộ xử lý cảnh báo và cài đặt trên app.
19. Bộ xử lý cảnh báo và cài đặt trên app trả kết luận, trạng thái trống hoặc nút Thử lại cho giao diện cảnh báo và giờ đi làm.
20. Nếu chỉnh khung giờ trong Tài khoản, người dùng mở Giờ đi làm / tan làm trên giao diện cảnh báo và giờ đi làm.
21. Giao diện cảnh báo và giờ đi làm trên app gọi hàm "`_AccountSettingsScreenState.load()`" để tải khung giờ.
22. Bộ xử lý cảnh báo và giờ đi làm trên app gọi hàm "`FavoriteController.get(user)`" để lấy khung giờ đã lưu.
23. Bộ điều khiển gọi hàm "`FavoriteService.get(userId)`" để đọc thông tin cá nhân.
24. Dịch vụ xử lý gọi hàm "`UserPreferenceRepository.findFavoritesById(userId)`" để đọc user_preferences của tài khoản.
25. Kho dữ liệu trả tùy chọn cho dịch vụ cảnh báo và địa điểm.
26. Dịch vụ cảnh báo và địa điểm trả khung giờ đã lưu cho bộ điều khiển cảnh báo và địa điểm.
27. Bộ điều khiển cảnh báo và địa điểm trả dữ liệu cho bộ xử lý cảnh báo và cài đặt trên app.
28. Bộ xử lý cảnh báo và cài đặt trên app trả khung giờ đã lưu hoặc giá trị mặc định khi rỗng cho giao diện cảnh báo và giờ đi làm.
29. Người dùng chỉnh giờ và chọn Lưu trên giao diện cảnh báo và giờ đi làm.
30. Giao diện cảnh báo và giờ đi làm trên app gọi hàm "`_AccountSettingsScreenState.save()`" để kiểm tra danh sách khung giờ.
31. Nếu rỗng, quá 3 khung hoặc giờ không hợp lệ, bộ xử lý cảnh báo và cài đặt trên app trả phản hồi để giao diện cảnh báo và giờ đi làm báo lỗi, chưa gửi cập nhật.
32. Nếu hợp lệ, bộ xử lý cảnh báo và giờ đi làm trên app gọi hàm "`FavoriteController.saveCommute(request, user)`" để lưu khung giờ đi làm và tan làm.
33. Bộ điều khiển gọi hàm "`FavoriteService.saveCommuteWindows(userId, request)`" để kiểm tra và lưu theo tài khoản.
34. Dịch vụ xử lý gọi hàm "`UserPreferenceRepository.setCommuteWindows(...)`" để cập nhật khung giờ nếu hợp lệ.
35. Dịch vụ cảnh báo và địa điểm thông báo thành công hoặc lỗi cho bộ điều khiển cảnh báo và địa điểm.
36. Bộ điều khiển cảnh báo và địa điểm trả kết quả cho bộ xử lý cảnh báo và cài đặt trên app.
37. Bộ xử lý cảnh báo và cài đặt trên app trả phản hồi để giao diện cảnh báo và giờ đi làm thành công thì quay lại, lỗi thì giữ màn hình.

```mermaid
sequenceDiagram
    autonumber
    actor U as Người dùng trên app
    participant UI as «boundary» Cảnh báo / giờ đi làm
    participant M as «control» Repository / Service và trạng thái cài đặt
    participant C as «control» AdvisoryController / FavoriteController
    participant S as «control» AdvisoryService / FavoriteService
    participant D as Repository / MongoDB và Hazelcast
    U->>UI: Mở Cảnh báo từ Bản đồ
    UI->>M: WeatherMapRepositories.loadAdvisories()
    M->>C: AdvisoryController.all()
    C->>S: AdvisoryService.all()
    S->>D: GeoCache.getJson(...)
    S-->>C: Danh sách và thời điểm hoặc lỗi
    C-->>M: Kết quả
    alt Tải lỗi
        M-->>UI: Báo lỗi và cho Thử lại
    else Tải thành công
        M-->>UI: Các nhóm tỉnh hoặc trạng thái trống
        opt Người dùng lọc / mở rộng nhóm
            U->>UI: Chọn hôm nay, nguy hiểm hoặc mở nhóm tỉnh
            UI->>M: setState(...)
            M-->>UI: Danh sách và ký hiệu theo dữ liệu đã tải
        end
    end
    opt Xem mưa giờ đi làm tại khu vực
        U->>UI: Chọn Mưa giờ đi làm trong bảng thông tin
        UI->>M: _CommuteSheetState.fetch()
        M->>C: AdvisoryController.region(regionCode, commute, user)
        C->>S: AdvisoryService.region(regionCode, commute, userId)
        S-->>C: Kết luận hoặc lỗi
        C-->>M: Kết quả
        M-->>UI: Kết luận, trạng thái trống hoặc nút Thử lại
    end
    opt Chỉnh khung giờ trong Tài khoản
        U->>UI: Mở Giờ đi làm / tan làm
        UI->>M: _AccountSettingsScreenState.load()
        M->>C: FavoriteController.get(user)
        C->>S: FavoriteService.get(userId)
        S->>D: UserPreferenceRepository.findFavoritesById(userId)
        D-->>S: Tùy chọn
        S-->>C: Khung giờ đã lưu
        C-->>M: Dữ liệu
        M-->>UI: Khung giờ đã lưu hoặc giá trị mặc định khi rỗng
        U->>UI: Chỉnh giờ và chọn Lưu
        UI->>M: _AccountSettingsScreenState.save()
        alt Rỗng, quá 3 khung hoặc giờ không hợp lệ
            M-->>UI: Báo lỗi, chưa gửi cập nhật
        else Hợp lệ
            M->>C: FavoriteController.saveCommute(request, user)
            C->>S: FavoriteService.saveCommuteWindows(userId, request)
            S->>D: UserPreferenceRepository.setCommuteWindows(...)
            S-->>C: Thành công hoặc lỗi
            C-->>M: Kết quả
            M-->>UI: Thành công thì quay lại, lỗi thì giữ màn hình
        end
    end
```

**Hình 24b: Biểu đồ tuần tự xem cảnh báo thời tiết và quản lý địa điểm yêu thích trên ứng dụng di động**

**Mã PlantUML tương ứng:**

```plantuml
@startuml
skinparam dpi 100
skinparam backgroundColor White
skinparam shadowing false
skinparam defaultFontName Arial
skinparam defaultFontSize 14
skinparam BoxPadding 5
skinparam MaxMessageSize 150
skinparam RoundCorner 12
skinparam responseMessageBelowArrow true

skinparam sequence {
    ArrowColor Black
    ArrowThickness 1
    ArrowFontSize 13
    ArrowFontColor Black
    ActorBackgroundColor #87CEEB
    ActorBorderColor #407B91
    ActorFontSize 14
    ParticipantBackgroundColor #87CEEB
    ParticipantBorderColor #407B91
    ParticipantFontColor Black
    ParticipantFontSize 14
    ParticipantBorderThickness 1
    LifeLineBorderColor Black
    LifeLineBackgroundColor #E8F5FC
    LifeLineBorderThickness 1
    GroupBackgroundColor White
    GroupBorderColor Black
    GroupBorderThickness 1
    GroupHeaderFontSize 13
    GroupFontSize 13
    GroupFontColor Black
    GroupHeaderFontColor Black
    DividerBackgroundColor White
    DividerBorderColor Black
    MessageAlign center
}

hide footbox
autonumber
' Activation rút gọn cho lời gọi nội bộ và cặp gọi–trả trực tiếp.
actor "Người dùng trên app" as U
participant "«boundary»\nCảnh báo / giờ đi làm" as UI
participant "«control»\nRepository / Service và\ntrạng thái cài đặt" as M
participant "«control»\nAdvisoryController /\nFavoriteController" as C
participant "«control»\nAdvisoryService /\nFavoriteService" as S
participant "Repository / MongoDB và\nHazelcast" as D
U -> UI : Mở Cảnh báo từ Bản đồ
UI -> M : WeatherMapRepositories.loadAdvisories()
M -> C : AdvisoryController.all()
C -> S : AdvisoryService.all()
S -> D : GeoCache.getJson(...)
S --> C : Danh sách và thời điểm hoặc lỗi
C --> M : Kết quả
alt Tải lỗi
    M --> UI : Báo lỗi và cho Thử lại
else Tải thành công
    M --> UI : Các nhóm tỉnh hoặc trạng thái trống
    opt Người dùng lọc / mở rộng nhóm
        U -> UI : Chọn hôm nay, nguy hiểm hoặc mở nhóm tỉnh
        UI -> M : setState(...)
        activate M
        M --> UI : Danh sách và ký hiệu theo dữ liệu đã tải
        deactivate M
    end
end
opt Xem mưa giờ đi làm tại khu vực
    U -> UI : Chọn Mưa giờ đi làm trong bảng thông tin
    UI -> M : _CommuteSheetState.fetch()
    M -> C : AdvisoryController.region(regionCode, commute, user)
    C -> S : AdvisoryService.region(regionCode, commute, userId)
    activate S
    S --> C : Kết luận hoặc lỗi
    deactivate S
    C --> M : Kết quả
    M --> UI : Kết luận, trạng thái trống hoặc nút Thử lại
end
opt Chỉnh khung giờ trong Tài khoản
    U -> UI : Mở Giờ đi làm / tan làm
    UI -> M : _AccountSettingsScreenState.load()
    M -> C : FavoriteController.get(user)
    C -> S : FavoriteService.get(userId)
    S -> D : UserPreferenceRepository.findFavoritesById(userId)
    activate D
    D --> S : Tùy chọn
    deactivate D
    S --> C : Khung giờ đã lưu
    C --> M : Dữ liệu
    M --> UI : Khung giờ đã lưu hoặc giá trị mặc định khi\nrỗng
    U -> UI : Chỉnh giờ và chọn Lưu
    UI -> M : _AccountSettingsScreenState.save()
    alt Rỗng, quá 3 khung hoặc giờ không hợp lệ
        M --> UI : Báo lỗi, chưa gửi cập nhật
    else Hợp lệ
        M -> C : FavoriteController.saveCommute(request, user)
        C -> S : FavoriteService.saveCommuteWindows(userId, request)
        S -> D : UserPreferenceRepository.setCommuteWindows(...)
        S --> C : Thành công hoặc lỗi
        C --> M : Kết quả
        M --> UI : Thành công thì quay lại, lỗi thì giữ màn\nhình
    end
end
@enduml
```

**Kết quả trên app:** App tách việc lọc cảnh báo trên dữ liệu đã tải, xem kết luận mưa và lưu khung giờ; không cập nhật danh sách địa điểm khi lưu giờ.

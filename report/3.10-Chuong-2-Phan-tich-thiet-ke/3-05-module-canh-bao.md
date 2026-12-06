### 3.5. Module xem cảnh báo thời tiết và quản lý địa điểm yêu thích

Luồng cảnh báo và lưu địa điểm trên web được mô tả tại Hình 11a; luồng xem cảnh báo và chỉnh giờ đi làm trên app được mô tả tại Hình 11b.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Cảnh báo"]
      N4["Chọn tỉnh để xem chi tiết và mưa<br/>giờ đi làm"]
      N5{"Muốn lưu địa điểm hoặc khung giờ?"}
      N7["Chọn địa điểm hoặc nhập khung giờ<br/>cần lưu"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị cảnh báo hiện hành hoặc<br/>trạng thái trống"]
      N6{"Đã đăng nhập?"}
      N8["Kiểm tra và lưu thiết lập"]
      N9{"Lưu thành công?"}
      N10["Cập nhật địa điểm và khung giờ<br/>theo tài khoản"]
      N11["Thông báo lỗi và giữ thiết lập cũ"]
      N12["Yêu cầu đăng nhập trước khi lưu"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 -- Có --> N6
    N6 -- Có --> N7
    N7 --> N8
    N8 --> N9
    N9 -- Có --> N10
    N9 -- Không --> N11
    N6 -- Không --> N12
    N5 -- Không --> N1
    N10 --> N1
    N11 --> N1
    N12 --> N1
```

**Mã PlantUML tương ứng:**

```plantuml
@startuml
skinparam dpi 100
skinparam backgroundColor White
skinparam shadowing false
skinparam defaultFontName Arial
skinparam defaultFontSize 16
skinparam ArrowColor Black
skinparam ArrowThickness 1.2
skinparam RoundCorner 20
skinparam Padding 4
skinparam nodesep 20
skinparam ranksep 30
skinparam ConditionEndStyle diamond

skinparam activity {
    BackgroundColor #87CEEB
    BorderColor #407B91
    BorderThickness 1.2
    FontColor Black
    FontSize 16
    DiamondBackgroundColor #87CEEB
    DiamondBorderColor #407B91
    DiamondFontSize 15
    StartColor Black
    EndColor Black
}
skinparam swimlane {
    BorderColor Black
    BorderThickness 1.5
    TitleBackgroundColor White
    TitleFontColor Black
    TitleFontSize 17
}

|Người dùng|
start
|Người dùng|
:Mở Cảnh báo;
|Hệ thống|
:Hiển thị cảnh báo hiện hành hoặc\ntrạng thái trống;
|Người dùng|
:Chọn tỉnh để xem chi tiết và mưa\ngiờ đi làm;
|Người dùng|
if (Muốn lưu địa điểm hoặc khung giờ?) then (Có)
|Hệ thống|
if (Đã đăng nhập?) then (Có)
|Người dùng|
:Chọn địa điểm hoặc nhập khung giờ\ncần lưu;
|Hệ thống|
:Kiểm tra và lưu thiết lập;
|Hệ thống|
if (Lưu thành công?) then (Có)
|Hệ thống|
:Cập nhật địa điểm và khung giờ\ntheo tài khoản;
else (Không)
|Hệ thống|
:Thông báo lỗi và giữ thiết lập cũ;
endif
else (Không)
|Hệ thống|
:Yêu cầu đăng nhập trước khi lưu;
endif
endif
|Người dùng|
stop
@enduml
```

**Hình 11a: Biểu đồ hoạt động module xem cảnh báo thời tiết và quản lý địa điểm yêu thích trên web**

Người dùng có thể chỉ xem cảnh báo. Khung giờ nhập để tra cứu tạm thời không được lưu vào tài khoản; địa điểm và khung giờ không hợp lệ phải được sửa trước khi lưu.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Cảnh báo từ Bản đồ"]
      N4["Lọc và xem cảnh báo hoặc mưa giờ<br/>đi làm"]
      N5{"Muốn đổi khung giờ?"}
      N6["Mở cài đặt giờ đi làm, chỉnh sửa<br/>và lưu"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị cảnh báo theo nhóm tỉnh"]
      N7["Kiểm tra và lưu khung giờ"]
      N8{"Lưu thành công?"}
      N9["Xác nhận và quay lại"]
      N10["Thông báo lỗi và giữ màn hình<br/>chỉnh sửa"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 -- Có --> N6
    N6 --> N7
    N7 --> N8
    N8 -- Có --> N9
    N8 -- Không --> N10
    N5 -- Không --> N1
    N9 --> N1
    N10 --> N1
```

**Mã PlantUML tương ứng:**

```plantuml
@startuml
skinparam dpi 100
skinparam backgroundColor White
skinparam shadowing false
skinparam defaultFontName Arial
skinparam defaultFontSize 16
skinparam ArrowColor Black
skinparam ArrowThickness 1.2
skinparam RoundCorner 20
skinparam Padding 4
skinparam nodesep 20
skinparam ranksep 30
skinparam ConditionEndStyle diamond

skinparam activity {
    BackgroundColor #87CEEB
    BorderColor #407B91
    BorderThickness 1.2
    FontColor Black
    FontSize 16
    DiamondBackgroundColor #87CEEB
    DiamondBorderColor #407B91
    DiamondFontSize 15
    StartColor Black
    EndColor Black
}
skinparam swimlane {
    BorderColor Black
    BorderThickness 1.5
    TitleBackgroundColor White
    TitleFontColor Black
    TitleFontSize 17
}

|Người dùng|
start
|Người dùng|
:Mở Cảnh báo từ Bản đồ;
|Hệ thống|
:Hiển thị cảnh báo theo nhóm tỉnh;
|Người dùng|
:Lọc và xem cảnh báo hoặc mưa giờ\nđi làm;
|Người dùng|
if (Muốn đổi khung giờ?) then (Có)
|Người dùng|
:Mở cài đặt giờ đi làm, chỉnh sửa\nvà lưu;
|Hệ thống|
:Kiểm tra và lưu khung giờ;
|Hệ thống|
if (Lưu thành công?) then (Có)
|Hệ thống|
:Xác nhận và quay lại;
else (Không)
|Hệ thống|
:Thông báo lỗi và giữ màn hình\nchỉnh sửa;
endif
endif
|Người dùng|
stop
@enduml
```

**Hình 11b: Biểu đồ hoạt động xem cảnh báo và quản lý giờ đi làm trên ứng dụng di động**

Không có cảnh báo phù hợp thì hiển thị trạng thái trống; lỗi tải cho phép thử lại. Khung giờ phải đáp ứng giới hạn của kịch bản. App chỉ mô tả xem cảnh báo và quản lý giờ đi làm, không bổ sung luồng lưu địa điểm yêu thích.

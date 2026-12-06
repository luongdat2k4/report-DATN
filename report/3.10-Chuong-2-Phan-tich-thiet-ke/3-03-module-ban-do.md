### 3.3. Module xem bản đồ thời tiết thời gian thực

Luồng xem bản đồ trên web được mô tả tại Hình 9a; thao tác bản đồ bằng cảm ứng trên app được mô tả tại Hình 9b.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Bản đồ"]
      N5["Chọn lớp dữ liệu, khu vực hoặc<br/>thời điểm"]
      N10{"Tiếp tục xem?"}
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị bản đồ và lớp thời tiết<br/>mặc định"]
      N6["Lấy dữ liệu theo lựa chọn"]
      N7{"Có dữ liệu phù hợp?"}
      N8["Cập nhật bản đồ, chú giải và thông<br/>tin khu vực"]
      N9["Thông báo không có dữ liệu hoặc<br/>lỗi tải"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N5
    N5 --> N6
    N6 --> N7
    N7 -- Có --> N8
    N7 -- Không --> N9
    N8 --> N10
    N9 --> N10
    N10 -- Có --> N5
    N10 -- Không --> N1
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
:Mở Bản đồ;
|Hệ thống|
:Hiển thị bản đồ và lớp thời tiết\nmặc định;
|Người dùng|
repeat
|Người dùng|
:Chọn lớp dữ liệu, khu vực hoặc\nthời điểm;
|Hệ thống|
:Lấy dữ liệu theo lựa chọn;
|Hệ thống|
if (Có dữ liệu phù hợp?) then (Có)
|Hệ thống|
:Cập nhật bản đồ, chú giải và thông\ntin khu vực;
else (Không)
|Hệ thống|
:Thông báo không có dữ liệu hoặc\nlỗi tải;
endif
|Người dùng|
repeat while (Tiếp tục xem?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 9a: Biểu đồ hoạt động module xem bản đồ thời tiết thời gian thực trên web**

Tìm kiếm và định vị là các cách chọn khu vực; không định vị được thì chọn thủ công. Người dùng có thể bật lớp phủ biển, bão, lũ; lỗi lớp phủ vẫn giữ bản đồ chính. Mốc ngoài phạm vi được đưa về mốc hợp lệ, dữ liệu cũ có cảnh báo.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Bản đồ"]
      N5["Chọn lớp dữ liệu, khu vực hoặc<br/>thời điểm"]
      N10{"Tiếp tục xem?"}
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị bản đồ và lớp thời tiết<br/>mặc định"]
      N6["Lấy dữ liệu theo lựa chọn"]
      N7{"Có dữ liệu phù hợp?"}
      N8["Cập nhật bản đồ, chú giải và thông<br/>tin khu vực"]
      N9["Thông báo không có dữ liệu hoặc<br/>lỗi tải"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N5
    N5 --> N6
    N6 --> N7
    N7 -- Có --> N8
    N7 -- Không --> N9
    N8 --> N10
    N9 --> N10
    N10 -- Có --> N5
    N10 -- Không --> N1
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
:Mở Bản đồ;
|Hệ thống|
:Hiển thị bản đồ và lớp thời tiết\nmặc định;
|Người dùng|
repeat
|Người dùng|
:Chọn lớp dữ liệu, khu vực hoặc\nthời điểm;
|Hệ thống|
:Lấy dữ liệu theo lựa chọn;
|Hệ thống|
if (Có dữ liệu phù hợp?) then (Có)
|Hệ thống|
:Cập nhật bản đồ, chú giải và thông\ntin khu vực;
else (Không)
|Hệ thống|
:Thông báo không có dữ liệu hoặc\nlỗi tải;
endif
|Người dùng|
repeat while (Tiếp tục xem?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 9b: Biểu đồ hoạt động xem bản đồ thời tiết thời gian thực trên ứng dụng di động**

Tìm kiếm và định vị là các cách chọn khu vực; không định vị được thì chọn thủ công. Người dùng có thể phát/dừng theo thời gian và mở danh sách cảnh báo. Lỗi tải cảnh báo có thể thử lại riêng.

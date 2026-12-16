### 3.3. Module xem bản đồ thời tiết thời gian thực

> **Phần trình bày rút gọn đề xuất:** Chọn một biểu đồ hoạt động đại diện trên web. Người dùng chọn lớp dữ liệu, khu vực và thời điểm; hệ thống tải và cập nhật bản đồ cùng chú giải. Trên app, người dùng thao tác cảm ứng và có thể mở chi tiết khu vực.
>
> **Phần đầy đủ:** Các biểu đồ và mô tả hiện có được giữ bên dưới để đối chiếu và lựa chọn khi dàn trang.


Luồng xem bản đồ trên web được mô tả tại Hình 2.7; thao tác bản đồ bằng cảm ứng trên app được mô tả tại Hình 2.8.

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

**Hình 2.7: Biểu đồ hoạt động module xem bản đồ thời tiết thời gian thực trên web**

Biểu đồ mô tả quy trình xem bản đồ thời tiết trên website. Người dùng mở mục Bản đồ, hệ thống hiển thị bản đồ cùng lớp thời tiết mặc định. Người dùng lựa chọn lớp dữ liệu, khu vực hoặc thời điểm cần xem; hệ thống lấy dữ liệu tương ứng và kiểm tra khả năng cung cấp dữ liệu. Nếu có dữ liệu phù hợp, bản đồ, chú giải và thông tin khu vực được cập nhật; nếu không có dữ liệu hoặc tải thất bại, website hiển thị thông báo. Người dùng có thể tiếp tục thay đổi lựa chọn hoặc kết thúc việc xem bản đồ. Khu vực có thể được chọn bằng tìm kiếm hoặc định vị; các lớp phủ biển, bão và lũ được bật thêm khi cần, còn dữ liệu cũ hoặc mốc thời gian ngoài phạm vi được thông báo và xử lý phù hợp.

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

**Hình 2.8: Biểu đồ hoạt động xem bản đồ thời tiết thời gian thực trên ứng dụng di động**

Biểu đồ mô tả quy trình xem bản đồ thời tiết trên ứng dụng di động. Người dùng mở mục Bản đồ, ứng dụng hiển thị bản đồ và lớp thời tiết mặc định. Khi người dùng chọn lớp dữ liệu, khu vực hoặc thời điểm, hệ thống lấy dữ liệu theo lựa chọn để cập nhật màu bản đồ, chú giải và bảng thông tin khu vực. Nếu chưa có dữ liệu phù hợp hoặc xảy ra lỗi tải, ứng dụng hiển thị thông báo để người dùng chọn lại hoặc thử lại. Người dùng có thể tiếp tục xem các khu vực, lớp dữ liệu và mốc thời gian khác cho đến khi kết thúc. Ngoài thao tác chọn trực tiếp, ứng dụng hỗ trợ tìm kiếm, định vị, phát/dừng theo thời gian và mở danh sách cảnh báo; lỗi định vị vẫn cho phép chọn khu vực thủ công.

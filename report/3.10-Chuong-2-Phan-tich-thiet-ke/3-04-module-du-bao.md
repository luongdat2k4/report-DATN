### 3.4. Module xem dự báo thời tiết theo vị trí

Luồng chọn vị trí và chế độ dự báo trên web được mô tả tại Hình 10a; luồng dự báo theo vị trí thiết bị trên app được mô tả tại Hình 10b.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Dự báo"]
      N5["Chọn vị trí và chế độ xem"]
      N9["Chọn thời điểm để xem chi tiết"]
      N11{"Tiếp tục xem?"}
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị thời tiết tại vị trí hiện<br/>tại hoặc mặc định"]
      N6["Lấy dữ liệu tương ứng"]
      N7{"Có dữ liệu phù hợp?"}
      N8["Hiển thị dự báo theo giờ/ngày hoặc<br/>số liệu lịch sử"]
      N10["Thông báo chưa có dữ liệu"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N5
    N5 --> N6
    N6 --> N7
    N7 -- Có --> N8
    N8 --> N9
    N7 -- Không --> N10
    N9 --> N11
    N10 --> N11
    N11 -- Có --> N5
    N11 -- Không --> N1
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
:Mở Dự báo;
|Hệ thống|
:Hiển thị thời tiết tại vị trí hiện\ntại hoặc mặc định;
|Người dùng|
repeat
|Người dùng|
:Chọn vị trí và chế độ xem;
|Hệ thống|
:Lấy dữ liệu tương ứng;
|Hệ thống|
if (Có dữ liệu phù hợp?) then (Có)
|Hệ thống|
:Hiển thị dự báo theo giờ/ngày hoặc\nsố liệu lịch sử;
|Người dùng|
:Chọn thời điểm để xem chi tiết;
else (Không)
|Hệ thống|
:Thông báo chưa có dữ liệu;
endif
|Người dùng|
repeat while (Tiếp tục xem?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 10a: Biểu đồ hoạt động module xem dự báo thời tiết theo vị trí trên web**

Có thể chọn vị trí bằng tìm kiếm, bản đồ, định vị hoặc địa điểm đã lưu. Tra cứu lịch sử cần khoảng ngày hợp lệ và dữ liệu quan trắc; đối chiếu hôm qua và chất lượng không khí là các lựa chọn xem thêm. Thiếu số liệu được ghi chú rõ.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Dự báo"]
      N8["Chọn giờ hoặc ngày để xem chi tiết"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Lấy vị trí thiết bị"]
      N4{"Xác định được vị trí?"}
      N5["Lấy dự báo theo giờ và theo ngày"]
      N6{"Có dữ liệu dự báo?"}
      N7["Hiển thị thời tiết và dự báo"]
      N9["Thông báo chưa có dữ liệu hoặc lỗi<br/>tải"]
      N10["Thông báo lỗi vị trí và cho thử<br/>lại"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 -- Có --> N5
    N5 --> N6
    N6 -- Có --> N7
    N7 --> N8
    N6 -- Không --> N9
    N4 -- Không --> N10
    N8 --> N1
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
:Mở Dự báo;
|Hệ thống|
:Lấy vị trí thiết bị;
|Hệ thống|
if (Xác định được vị trí?) then (Có)
|Hệ thống|
:Lấy dự báo theo giờ và theo ngày;
|Hệ thống|
if (Có dữ liệu dự báo?) then (Có)
|Hệ thống|
:Hiển thị thời tiết và dự báo;
|Người dùng|
:Chọn giờ hoặc ngày để xem chi tiết;
else (Không)
|Hệ thống|
:Thông báo chưa có dữ liệu hoặc lỗi\ntải;
endif
else (Không)
|Hệ thống|
:Thông báo lỗi vị trí và cho thử\nlại;
endif
|Người dùng|
stop
@enduml
```

**Hình 10b: Biểu đồ hoạt động xem dự báo thời tiết theo vị trí trên ứng dụng di động**

Dự báo trên app sử dụng vị trí thiết bị. Sau khi có dự báo, app hiển thị thêm so sánh hôm qua/hôm nay nếu có số liệu; thiếu dữ liệu so sánh vẫn giữ dự báo đã tải.

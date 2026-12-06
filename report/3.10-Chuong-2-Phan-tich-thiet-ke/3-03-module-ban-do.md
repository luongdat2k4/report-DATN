### 3.3. Module xem bản đồ thời tiết thời gian thực

Luồng xem bản đồ trên web được mô tả tại Hình 9a; thao tác bản đồ bằng cảm ứng trên app được mô tả tại Hình 9b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở trang Bản đồ"]
      U2{"Chọn thao tác?"}
      U3["Chọn lớp, khu vực và thời điểm"]
      U4["Chọn lớp phủ biển, bão hoặc lũ"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Tải bản đồ, chú giải và các mốc khả dụng"]
      S2{"Mốc thời gian hợp lệ?"}
      S3["Chuyển về mốc khả dụng gần nhất"]
      S4{"Có dữ liệu cho lựa chọn?"}
      S5["Thông báo chưa có dữ liệu"]
      S6["Cập nhật bản đồ và chú giải"]
      S7{"Dữ liệu đã cũ?"}
      S8["Hiển thị cảnh báo độ mới"]
      S9["Tải lớp phủ được chọn"]
      S10{"Tải lớp phủ thành công?"}
      S11["Hiển thị lớp phủ"]
      S12["Thông báo lỗi lớp phủ; giữ bản đồ chính"]
    end
    U0 --> U1 --> S1 --> U2
    U2 -- Lớp / khu vực / thời gian --> U3 --> S2
    S2 -- Không --> S3 --> S4
    S2 -- Có --> S4
    S4 -- Không --> S5 --> U2
    S4 -- Có --> S6 --> S7
    S7 -- Có --> S8 --> U2
    S7 -- Không --> U2
    U2 -- Lớp phủ --> U4 --> S9 --> S10
    S10 -- Có --> S11 --> U2
    S10 -- Không --> S12 --> U2
    U2 -- Kết thúc xem --> UZ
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
:Mở trang Bản đồ;
|Hệ thống|
:Tải bản đồ, chú giải và\ncác mốc khả dụng;
|Người dùng|
repeat
|Người dùng|
if (Chọn thao tác?) then (Lớp / khu vực / thời\ngian)
|Người dùng|
:Chọn lớp, khu vực và thời\nđiểm;
|Hệ thống|
if (Mốc thời gian hợp lệ?) then (Không)
|Hệ thống|
:Chuyển về mốc khả dụng\ngần nhất;
endif
|Hệ thống|
if (Có dữ liệu cho lựa chọn?) then (Có)
|Hệ thống|
:Cập nhật bản đồ và chú\ngiải;
|Hệ thống|
if (Dữ liệu đã cũ?) then (Có)
|Hệ thống|
:Hiển thị cảnh báo độ mới;
endif
else (Không)
|Hệ thống|
:Thông báo chưa có dữ liệu;
endif
elseif (Chọn thao tác\nPhương án: Lớp phủ?) then (Lớp phủ)
|Người dùng|
:Chọn lớp phủ biển, bão\nhoặc lũ;
|Hệ thống|
:Tải lớp phủ được chọn;
|Hệ thống|
if (Tải lớp phủ thành công?) then (Có)
|Hệ thống|
:Hiển thị lớp phủ;
else (Không)
|Hệ thống|
:Thông báo lỗi lớp phủ,\ngiữ bản đồ chính;
endif
else (Kết thúc xem)
stop
endif
|Người dùng|
repeat while (Chưa chọn Kết thúc xem?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 9a: Biểu đồ hoạt động module xem bản đồ thời tiết thời gian thực trên web**

Người dùng chọn lớp dữ liệu, khu vực, thời điểm hoặc lớp phủ trên website. Website điều chỉnh mốc không hợp lệ, thông báo khi thiếu dữ liệu và giữ bản đồ chính nếu lớp phủ tải lỗi.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Chọn Bản đồ trên thanh điều hướng dưới"]
      U2["Chọn Thử lại"]
      U3{"Chọn thao tác trên bản đồ?"}
      U4["Chọn lớp, giờ hoặc phát / dừng thời gian"]
      U5["Tìm địa danh hoặc chạm tỉnh / xã"]
      U6["Chọn định vị thiết bị"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Tải cấu hình, ranh giới và dữ liệu bản đồ"]
      S2{"Tải được ranh giới để hiển thị?"}
      S3["Hiển thị lỗi / không có dữ liệu và nút Thử lại"]
      S4["Hiển thị bản đồ; tải thêm cảnh báo"]
      S5["Cập nhật màu, chú giải và mốc giờ"]
      S6["Mở bảng thông tin khu vực; báo nếu thiếu số liệu"]
      S7{"Lấy được vị trí thiết bị?"}
      S8["Thông báo lỗi quyền hoặc vị trí"]
      S9["Mở danh sách cảnh báo"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> S2
    S2 -- Không --> S3
    S3 --> U2
    U2 --> S1
    S2 -- Có --> S4
    S4 --> U3
    U3 -- Lớp / thời gian --> U4
    U4 --> S5
    S5 --> U3
    U3 -- Chọn khu vực --> U5
    U5 --> S6
    S6 --> U3
    U3 -- Định vị --> U6
    U6 --> S7
    S7 -- Có --> S6
    S7 -- Không --> S8
    S8 --> U3
    U3 -- Cảnh báo --> S9
    S9 --> U3
    U3 -- Quay lại --> UZ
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
:Chọn Bản đồ trên thanh\nđiều hướng dưới;
|Hệ thống|
repeat
|Hệ thống|
:Tải cấu hình, ranh giới\nvà dữ liệu bản đồ;
|Hệ thống|
if (Tải được ranh giới để\nhiển thị?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Hiển thị lỗi / không có\ndữ liệu và nút Thử lại;
|Người dùng|
:Chọn Thử lại;
endif
|Hệ thống|
repeat while (Chưa tải được ranh giới\nđể hiển thị bản đồ?) is (Có) not (Không)
|Hệ thống|
:Hiển thị bản đồ, tải thêm\ncảnh báo;
|Người dùng|
repeat
|Người dùng|
if (Chọn thao tác trên bản\nđồ?) then (Lớp / thời gian)
|Người dùng|
:Chọn lớp, giờ hoặc phát /\ndừng thời gian;
|Hệ thống|
:Cập nhật màu, chú giải và\nmốc giờ;
elseif (Chọn thao tác trên bản\nđồ\nPhương án: Chọn khu vực?) then (Chọn khu vực)
|Người dùng|
:Tìm địa danh hoặc chạm\ntỉnh / xã;
|Hệ thống|
:Mở bảng thông tin khu\nvực, báo nếu thiếu số\nliệu;
elseif (Chọn thao tác trên bản\nđồ\nPhương án: Định vị?) then (Định vị)
|Người dùng|
:Chọn định vị thiết bị;
|Hệ thống|
if (Lấy được vị trí thiết bị?) then (Có)
|Hệ thống|
:Mở bảng thông tin khu\nvực, báo nếu thiếu số\nliệu;
else (Không)
|Hệ thống|
:Thông báo lỗi quyền hoặc\nvị trí;
endif
elseif (Chọn thao tác trên bản\nđồ\nPhương án: Cảnh báo?) then (Cảnh báo)
|Hệ thống|
:Mở danh sách cảnh báo;
else (Quay lại)
stop
endif
|Người dùng|
repeat while (Chưa chọn Quay lại?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 9b: Biểu đồ hoạt động xem bản đồ thời tiết thời gian thực trên ứng dụng di động**

Người dùng chọn lớp, khu vực, thời điểm hoặc định vị trên bản đồ app. Lỗi định vị vẫn cho phép chọn địa điểm thủ công; lỗi tải cảnh báo không làm mất bản đồ chính. Mô phỏng được mở từ bảng thông tin khu vực khi người dùng có quyền phù hợp.

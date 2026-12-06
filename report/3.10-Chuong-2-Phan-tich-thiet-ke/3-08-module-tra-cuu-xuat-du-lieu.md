### 3.8. Module tra cứu và xuất dữ liệu khí tượng

Luồng tra cứu và tải tệp trên web được mô tả tại Hình 14a; luồng Dữ liệu & AI và chia sẻ tệp trên app được mô tả tại Hình 14b.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Dữ liệu"]
      N3["Chọn loại dữ liệu và bộ lọc"]
      N5{"Yêu cầu xuất Excel?"}
      N6["Chọn Xuất Excel"]
      N9["Chọn tải tệp"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N4["Tra cứu và hiển thị kết quả hoặc<br/>trạng thái trống"]
      N7["Tạo và xử lý yêu cầu xuất"]
      N8{"Tệp được tạo thành công?"}
      N10["Kiểm tra quyền và hiệu lực tệp"]
      N11{"Được phép tải?"}
      N12["Tải tệp về máy"]
      N13["Thông báo không thể tải tệp"]
      N14["Thông báo lỗi yêu cầu xuất"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 -- Có --> N6
    N6 --> N7
    N7 --> N8
    N8 -- Có --> N9
    N9 --> N10
    N10 --> N11
    N11 -- Có --> N12
    N11 -- Không --> N13
    N8 -- Không --> N14
    N5 -- Không --> N1
    N12 --> N1
    N13 --> N1
    N14 --> N1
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
:Mở Dữ liệu;
|Người dùng|
:Chọn loại dữ liệu và bộ lọc;
|Hệ thống|
:Tra cứu và hiển thị kết quả hoặc\ntrạng thái trống;
|Người dùng|
if (Yêu cầu xuất Excel?) then (Có)
|Người dùng|
:Chọn Xuất Excel;
|Hệ thống|
:Tạo và xử lý yêu cầu xuất;
|Hệ thống|
if (Tệp được tạo thành công?) then (Có)
|Người dùng|
:Chọn tải tệp;
|Hệ thống|
:Kiểm tra quyền và hiệu lực tệp;
|Hệ thống|
if (Được phép tải?) then (Có)
|Hệ thống|
:Tải tệp về máy;
else (Không)
|Hệ thống|
:Thông báo không thể tải tệp;
endif
else (Không)
|Hệ thống|
:Thông báo lỗi yêu cầu xuất;
endif
endif
|Người dùng|
stop
@enduml
```

**Hình 14a: Biểu đồ hoạt động module tra cứu và xuất dữ liệu khí tượng trên web**

Điều kiện: tài khoản nghiên cứu hoặc quản trị. Bộ lọc phải hợp lệ; có thể chỉ tra cứu mà không xuất. Có thể tra cứu lượt thu thập hoặc xuất kết quả mô phỏng. Tệp bị giới hạn số dòng phải có ghi chú.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Dữ liệu & AI"]
      N3["Chọn loại dữ liệu và bộ lọc"]
      N5{"Yêu cầu xuất Excel?"}
      N6["Chọn Xuất Excel"]
      N9["Chọn tải tệp"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N4["Tra cứu và hiển thị kết quả hoặc<br/>trạng thái trống"]
      N7["Tạo và xử lý yêu cầu xuất"]
      N8{"Tệp được tạo thành công?"}
      N10["Kiểm tra quyền và hiệu lực tệp"]
      N11{"Được phép tải?"}
      N12["Tải tệp và mở bảng chia sẻ của<br/>thiết bị"]
      N13["Thông báo không thể tải tệp"]
      N14["Thông báo lỗi yêu cầu xuất"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 -- Có --> N6
    N6 --> N7
    N7 --> N8
    N8 -- Có --> N9
    N9 --> N10
    N10 --> N11
    N11 -- Có --> N12
    N11 -- Không --> N13
    N8 -- Không --> N14
    N5 -- Không --> N1
    N12 --> N1
    N13 --> N1
    N14 --> N1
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
:Mở Dữ liệu & AI;
|Người dùng|
:Chọn loại dữ liệu và bộ lọc;
|Hệ thống|
:Tra cứu và hiển thị kết quả hoặc\ntrạng thái trống;
|Người dùng|
if (Yêu cầu xuất Excel?) then (Có)
|Người dùng|
:Chọn Xuất Excel;
|Hệ thống|
:Tạo và xử lý yêu cầu xuất;
|Hệ thống|
if (Tệp được tạo thành công?) then (Có)
|Người dùng|
:Chọn tải tệp;
|Hệ thống|
:Kiểm tra quyền và hiệu lực tệp;
|Hệ thống|
if (Được phép tải?) then (Có)
|Hệ thống|
:Tải tệp và mở bảng chia sẻ của\nthiết bị;
else (Không)
|Hệ thống|
:Thông báo không thể tải tệp;
endif
else (Không)
|Hệ thống|
:Thông báo lỗi yêu cầu xuất;
endif
endif
|Người dùng|
stop
@enduml
```

**Hình 14b: Biểu đồ hoạt động tra cứu và xuất dữ liệu khí tượng trên ứng dụng di động**

Điều kiện: tài khoản nghiên cứu hoặc quản trị. Bộ lọc phải hợp lệ; có thể chỉ tra cứu mà không xuất. App tra cứu Thực đo hoặc Lượt thu thập; có thể tạo yêu cầu trực tiếp tại Xuất file. Người dùng chọn nơi lưu hoặc ứng dụng nhận tệp qua bảng chia sẻ.

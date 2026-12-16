### 3.8. Module tra cứu và xuất dữ liệu khí tượng

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Luồng tra cứu và tải tệp trên web được mô tả tại Hình 2.17; luồng Dữ liệu & AI và chia sẻ tệp trên app được mô tả tại Hình 2.18.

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

**Hình 2.17: Biểu đồ hoạt động module tra cứu và xuất dữ liệu khí tượng trên web**

Biểu đồ mô tả quy trình tra cứu và xuất dữ liệu khí tượng trên website dành cho người dùng có vai trò nghiên cứu hoặc quản trị. Người dùng mở mục Dữ liệu, chọn loại dữ liệu và thiết lập bộ lọc; hệ thống tra cứu rồi hiển thị kết quả hoặc trạng thái không có dữ liệu. Người dùng có thể kết thúc sau khi xem hoặc chọn Xuất Excel để tạo yêu cầu xuất theo phạm vi đã chọn. Hệ thống xử lý yêu cầu và thông báo lỗi nếu không tạo được tệp. Khi tệp được tạo thành công, người dùng chọn tải xuống; hệ thống kiểm tra quyền truy cập và hiệu lực tệp trước khi cho trình duyệt tải về máy. Nếu không đáp ứng điều kiện tải, website hiển thị thông báo; tệp bị giới hạn số dòng được ghi chú để người dùng điều chỉnh bộ lọc khi cần.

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

**Hình 2.18: Biểu đồ hoạt động tra cứu và xuất dữ liệu khí tượng trên ứng dụng di động**

Biểu đồ mô tả quy trình tra cứu và xuất dữ liệu trên ứng dụng di động. Người dùng có vai trò nghiên cứu hoặc quản trị mở Dữ liệu & AI, chọn dữ liệu Thực đo hoặc Lượt thu thập và thiết lập bộ lọc; ứng dụng hiển thị các bản ghi phù hợp hoặc trạng thái trống. Nếu muốn xuất dữ liệu, người dùng chọn Xuất Excel hoặc tạo yêu cầu trực tiếp tại Xuất file, sau đó theo dõi quá trình xử lý. Khi tệp được tạo thành công, người dùng chọn tải; hệ thống kiểm tra quyền và hiệu lực tệp, tải tệp về thiết bị rồi mở bảng chia sẻ để người dùng chọn nơi lưu hoặc ứng dụng nhận tệp. Nếu tạo yêu cầu, xử lý hoặc tải tệp thất bại, ứng dụng hiển thị lỗi để người dùng xử lý hoặc thử lại.

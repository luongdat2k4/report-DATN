### 3.4. Module xem dự báo thời tiết theo vị trí

Luồng chọn vị trí và chế độ dự báo trên web được mô tả tại Hình 10a; luồng dự báo theo vị trí thiết bị trên app được mô tả tại Hình 10b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở trang Dự báo"]
      U2["Chọn vị trí và chế độ xem"]
      U3["Nhập khoảng ngày và độ chi tiết lịch sử"]
      U4{"Tiếp tục xem?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị vị trí và thời tiết hiện tại"]
      S2{"Chọn tra cứu lịch sử?"}
      S3{"Vị trí và thời gian hợp lệ?"}
      S4["Thông báo lỗi vị trí, định vị hoặc khoảng ngày"]
      S5["Tải dữ liệu theo chế độ đã chọn"]
      S6{"Có dữ liệu?"}
      S7["Thông báo chưa có dữ liệu"]
      S8["Hiển thị số liệu và ghi chú phần còn thiếu"]
    end
    U0 --> U1 --> S1 --> U2 --> S2
    S2 -- Có --> U3 --> S3
    S2 -- Không --> S3
    S3 -- Không --> S4 --> U2
    S3 -- Có --> S5 --> S6
    S6 -- Không --> S7 --> U4
    S6 -- Có --> S8 --> U4
    U4 -- Có --> U2
    U4 -- Không --> UZ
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
:Mở trang Dự báo;
|Hệ thống|
:Hiển thị vị trí và thời\ntiết hiện tại;
|Người dùng|
repeat
|Hệ thống|
repeat
|Người dùng|
:Chọn vị trí và chế độ xem;
|Hệ thống|
if (Chọn tra cứu lịch sử?) then (Có)
|Người dùng|
:Nhập khoảng ngày và độ\nchi tiết lịch sử;
endif
|Hệ thống|
if (Vị trí và thời gian hợp\nlệ?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Thông báo lỗi vị trí,\nđịnh vị hoặc khoảng ngày;
endif
|Hệ thống|
repeat while (Vị trí hoặc thời gian\nchưa hợp lệ?) is (Có) not (Không)
|Hệ thống|
:Tải dữ liệu theo chế độ\nđã chọn;
|Hệ thống|
if (Có dữ liệu?) then (Có)
|Hệ thống|
:Hiển thị số liệu và ghi\nchú phần còn thiếu;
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

Người dùng chọn vị trí và chế độ trước khi website kiểm tra và tải dữ liệu. Tra cứu lịch sử cần thêm khoảng ngày và độ chi tiết; nếu thiếu dữ liệu hoặc định vị thất bại, website thông báo để người dùng chọn lại.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở hoặc trở về Dự báo"]
      U2["Khắc phục quyền / kết nối và chọn Thử lại"]
      U3{"Chọn cách xem dự báo?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Lấy tọa độ thiết bị và xác định địa điểm"]
      S2{"Xác định được vị trí?"}
      S3["Hiển thị lỗi và nút Thử lại"]
      S4["Tải đồng thời dự báo giờ và ngày"]
      S5{"Kết quả tải dự báo?"}
      S6["Hiển thị trạng thái chưa có dữ liệu"]
      S7["Hiển thị thời tiết, danh sách giờ / ngày và biểu đồ"]
      S8["Tải bổ sung số liệu so sánh hôm qua / hôm nay"]
      S9{"Có dữ liệu so sánh?"}
      S10["Hiển thị thêm thẻ so sánh"]
      S11["Giữ dự báo; không hiển thị thẻ so sánh"]
      S12["Mở chi tiết theo giờ từ dữ liệu đã tải"]
      S13["Mở chi tiết theo ngày từ dữ liệu đã tải"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> S2
    S2 -- Không --> S3
    S3 --> U2
    U2 --> S1
    S2 -- Có --> S4
    S4 --> S5
    S5 -- Lỗi --> S3
    S5 -- Không có dữ liệu --> S6
    S6 --> UZ
    S5 -- Có dữ liệu --> S7
    S7 --> S8
    S8 --> S9
    S9 -- Có --> S10
    S9 -- Không / lỗi --> S11
    S10 --> U3
    S11 --> U3
    U3 -- Theo giờ --> S12
    S12 --> U3
    U3 -- Theo ngày --> S13
    S13 --> U3
    U3 -- Kết thúc xem --> UZ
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
:Mở hoặc trở về Dự báo;
|Hệ thống|
repeat
|Hệ thống|
:Lấy tọa độ thiết bị và\nxác định địa điểm;
|Hệ thống|
if (Xác định được vị trí?) then (Có)
|Hệ thống|
:Tải đồng thời dự báo giờ\nvà ngày;
|Hệ thống|
if (Kết quả tải dự báo?) then (Có dữ liệu)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
elseif (Kết quả tải dự báo\nPhương án: Không có dữ liệu?) then (Không có dữ liệu)
|Hệ thống|
:Hiển thị trạng thái chưa\ncó dữ liệu;
stop
else (Lỗi)
|Hệ thống|
:Hiển thị lỗi và nút Thử\nlại;
|Người dùng|
:Khắc phục quyền / kết nối\nvà chọn Thử lại;
endif
else (Không)
|Hệ thống|
:Hiển thị lỗi và nút Thử\nlại;
|Người dùng|
:Khắc phục quyền / kết nối\nvà chọn Thử lại;
endif
|Hệ thống|
repeat while (Chưa xác định được vị trí\nhoặc tải dự báo gặp lỗi?) is (Có) not (Không)
|Hệ thống|
:Hiển thị thời tiết, danh\nsách giờ / ngày và biểu\nđồ;
|Hệ thống|
:Tải bổ sung số liệu so\nsánh hôm qua / hôm nay;
|Hệ thống|
if (Có dữ liệu so sánh?) then (Có)
|Hệ thống|
:Hiển thị thêm thẻ so sánh;
else (Không / lỗi)
|Hệ thống|
:Giữ dự báo, không hiển\nthị thẻ so sánh;
endif
|Người dùng|
repeat
|Người dùng|
if (Chọn cách xem dự báo?) then (Theo giờ)
|Hệ thống|
:Mở chi tiết theo giờ từ\ndữ liệu đã tải;
elseif (Chọn cách xem dự báo\nPhương án: Theo ngày?) then (Theo ngày)
|Hệ thống|
:Mở chi tiết theo ngày từ\ndữ liệu đã tải;
else (Kết thúc xem)
stop
endif
|Người dùng|
repeat while (Chưa chọn Kết thúc xem?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 10b: Biểu đồ hoạt động xem dự báo thời tiết theo vị trí trên ứng dụng di động**

App lấy vị trí thiết bị để tải dự báo giờ và ngày; các màn hình chi tiết sử dụng dữ liệu đã tải. Thẻ so sánh hôm qua/hôm nay chỉ hiển thị khi có số liệu; lỗi phần so sánh không làm mất dự báo.

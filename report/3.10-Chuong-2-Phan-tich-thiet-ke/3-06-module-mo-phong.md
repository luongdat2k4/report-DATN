### 3.6. Module tạo và chạy kịch bản mô phỏng thời tiết

Luồng lưu kịch bản rồi chạy trên web được mô tả tại Hình 12a; luồng khởi chạy trực tiếp từ bản đồ trên app được mô tả tại Hình 12b.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Mô phỏng và tạo kịch bản"]
      N3["Chọn vùng, thời gian và tham số"]
      N5["Chọn Lưu kịch bản"]
      N8{"Chạy ngay?"}
      N9["Chọn Chạy mô phỏng"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N4["Hiển thị dữ liệu nền để đối chiếu"]
      N6["Kiểm tra và lưu kịch bản"]
      N7{"Lưu thành công?"}
      N10["Kiểm tra khả năng chạy và tiếp<br/>nhận mô phỏng"]
      N11{"Có thể khởi chạy?"}
      N12["Chạy mô phỏng và hiển thị tiến độ"]
      N13{"Phiên hoàn tất thành công?"}
      N14["Mở kết quả mô phỏng"]
      N15["Hiển thị trạng thái thất bại và lý<br/>do"]
      N16["Thông báo chưa thể chạy"]
      N18["Thông báo lỗi và cho chỉnh lại<br/>kịch bản"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
    N6 --> N7
    N7 -- Có --> N8
    N8 -- Có --> N9
    N9 --> N10
    N10 --> N11
    N11 -- Có --> N12
    N12 --> N13
    N13 -- Có --> N14
    N13 -- Không --> N15
    N11 -- Không --> N16
    N8 -- Không --> N1
    N7 -- Không --> N18
    N14 --> N1
    N15 --> N1
    N16 --> N1
    N18 --> N1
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
:Mở Mô phỏng và tạo kịch bản;
|Người dùng|
:Chọn vùng, thời gian và tham số;
|Hệ thống|
:Hiển thị dữ liệu nền để đối chiếu;
|Người dùng|
:Chọn Lưu kịch bản;
|Hệ thống|
:Kiểm tra và lưu kịch bản;
|Hệ thống|
if (Lưu thành công?) then (Có)
|Người dùng|
if (Chạy ngay?) then (Có)
|Người dùng|
:Chọn Chạy mô phỏng;
|Hệ thống|
:Kiểm tra khả năng chạy và tiếp\nnhận mô phỏng;
|Hệ thống|
if (Có thể khởi chạy?) then (Có)
|Hệ thống|
:Chạy mô phỏng và hiển thị tiến độ;
|Hệ thống|
if (Phiên hoàn tất thành công?) then (Có)
|Hệ thống|
:Mở kết quả mô phỏng;
else (Không)
|Hệ thống|
:Hiển thị trạng thái thất bại và lý\ndo;
endif
else (Không)
|Hệ thống|
:Thông báo chưa thể chạy;
endif
endif
else (Không)
|Hệ thống|
:Thông báo lỗi và cho chỉnh lại\nkịch bản;
endif
|Người dùng|
stop
@enduml
```

**Hình 12a: Biểu đồ hoạt động module tạo và chạy kịch bản mô phỏng thời tiết trên web**

Điều kiện: tài khoản nghiên cứu hoặc quản trị. Có thể chỉ lưu để chạy sau. Chưa có mô hình sẵn sàng hoặc yêu cầu không được tiếp nhận thì giữ kịch bản đã lưu; phiên đã tiếp nhận nhưng lỗi được ghi nhận thất bại. Luồng đề xuất qua trợ lý xem mục 3.13.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Chọn khu vực trên Bản đồ và mở Mô<br/>phỏng"]
      N4["Điều chỉnh tham số và chọn Bắt đầu"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị dữ liệu nền và giới hạn<br/>tham số"]
      N5["Kiểm tra tham số và khả năng chạy"]
      N6{"Đủ điều kiện chạy?"}
      N7["Tạo kịch bản và yêu cầu chạy"]
      N8["Theo dõi trạng thái phiên"]
      N9{"Phiên hoàn tất thành công?"}
      N10["Hiển thị kết quả trên bản đồ"]
      N11["Thông báo lỗi tạo, chạy hoặc thực<br/>thi"]
      N12["Thông báo lý do và cho chỉnh lại"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
    N6 -- Có --> N7
    N7 --> N8
    N8 --> N9
    N9 -- Có --> N10
    N9 -- Không --> N11
    N6 -- Không --> N12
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
:Chọn khu vực trên Bản đồ và mở Mô\nphỏng;
|Hệ thống|
:Hiển thị dữ liệu nền và giới hạn\ntham số;
|Người dùng|
:Điều chỉnh tham số và chọn Bắt đầu;
|Hệ thống|
:Kiểm tra tham số và khả năng chạy;
|Hệ thống|
if (Đủ điều kiện chạy?) then (Có)
|Hệ thống|
:Tạo kịch bản và yêu cầu chạy;
|Hệ thống|
:Theo dõi trạng thái phiên;
|Hệ thống|
if (Phiên hoàn tất thành công?) then (Có)
|Hệ thống|
:Hiển thị kết quả trên bản đồ;
else (Không)
|Hệ thống|
:Thông báo lỗi tạo, chạy hoặc thực\nthi;
endif
else (Không)
|Hệ thống|
:Thông báo lý do và cho chỉnh lại;
endif
|Người dùng|
stop
@enduml
```

**Hình 12b: Biểu đồ hoạt động tạo và chạy kịch bản mô phỏng thời tiết trên ứng dụng di động**

Điều kiện: tài khoản nghiên cứu hoặc quản trị và khu vực có dữ liệu. App tự tạo kịch bản toàn tỉnh trong 24 giờ từ giờ hiện tại, không có bước lưu riêng. Hủy bản nháp bỏ các điều chỉnh; Dừng mô phỏng chỉ dừng theo dõi/hiển thị, không hủy tác vụ trên máy chủ.

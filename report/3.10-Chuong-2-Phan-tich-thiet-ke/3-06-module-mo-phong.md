### 3.6. Module tạo và chạy kịch bản mô phỏng thời tiết

> **Phần trình bày rút gọn đề xuất:** Chọn một biểu đồ hoạt động đại diện trên web. Người có quyền thiết lập khu vực, thời gian và tham số; hệ thống kiểm tra, tiếp nhận phiên chạy nền và trả trạng thái, kết quả. Web cho lưu kịch bản trước; app khởi chạy từ bản đồ.
>
> **Phần đầy đủ:** Các biểu đồ và mô tả hiện có được giữ bên dưới để đối chiếu và lựa chọn khi dàn trang.


Luồng lưu kịch bản rồi chạy trên web được mô tả tại Hình 2.13; luồng khởi chạy trực tiếp từ bản đồ trên app được mô tả tại Hình 2.14.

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

**Hình 2.13: Biểu đồ hoạt động module tạo và chạy kịch bản mô phỏng thời tiết trên web**

Biểu đồ mô tả quy trình tạo và chạy kịch bản mô phỏng thời tiết trên website dành cho người dùng có vai trò nghiên cứu hoặc quản trị. Người dùng mở mục Mô phỏng, tạo kịch bản và lựa chọn vùng tác động, thời gian cùng các tham số; hệ thống hiển thị dữ liệu nền để đối chiếu. Khi người dùng chọn Lưu kịch bản, hệ thống kiểm tra và lưu thông tin; nếu có lỗi, website thông báo để chỉnh sửa. Sau khi lưu thành công, người dùng có thể kết thúc để chạy sau hoặc chọn Chạy mô phỏng. Hệ thống kiểm tra khả năng chạy và tiếp nhận yêu cầu; nếu đủ điều kiện thì xử lý, hiển thị tiến độ và mở kết quả khi hoàn tất thành công. Nếu chưa thể chạy hoặc phiên xử lý thất bại, hệ thống thông báo lý do và giữ kịch bản đã lưu để người dùng xử lý tiếp.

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

**Hình 2.14: Biểu đồ hoạt động tạo và chạy kịch bản mô phỏng thời tiết trên ứng dụng di động**

Biểu đồ mô tả quy trình tạo và chạy mô phỏng từ bản đồ trên ứng dụng di động. Người dùng có vai trò nghiên cứu hoặc quản trị chọn khu vực có dữ liệu và mở chức năng Mô phỏng; ứng dụng hiển thị dữ liệu nền cùng giới hạn tham số. Sau khi điều chỉnh tham số, người dùng chọn Bắt đầu, hệ thống kiểm tra thông tin và khả năng chạy. Nếu chưa đủ điều kiện, ứng dụng thông báo lý do để chỉnh lại; nếu đủ điều kiện, ứng dụng tự tạo kịch bản cho toàn tỉnh trong 24 giờ từ giờ hiện tại và gửi yêu cầu chạy. Ứng dụng theo dõi trạng thái phiên, hiển thị kết quả trên bản đồ khi thành công hoặc báo lỗi khi tạo, chạy hay thực thi thất bại. Người dùng có thể hủy bản nháp; thao tác Dừng mô phỏng chỉ dừng theo dõi và hiển thị, không hủy tác vụ đang chạy trên máy chủ.

### 3.9. Module quản lý nguồn dữ liệu và phiên bản mô hình AI

Luồng quản lý tài nguyên trên web được mô tả tại Hình 15a; luồng quản lý tại các thẻ của Dữ liệu & AI trên app được mô tả tại Hình 15b.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Nguồn dữ liệu hoặc Mô hình AI"]
      N4["Chọn thao tác và xác nhận thay đổi"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị danh sách và trạng thái<br/>tài nguyên"]
      N5["Kiểm tra dữ liệu, quyền và ràng<br/>buộc"]
      N6{"Thao tác hợp lệ?"}
      N7["Thực hiện thao tác quản lý"]
      N8{"Thực hiện thành công?"}
      N9["Cập nhật danh sách và trạng thái<br/>tài nguyên"]
      N10["Thông báo lỗi thao tác"]
      N11["Từ chối thao tác và nêu lý do"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
    N6 -- Có --> N7
    N7 --> N8
    N8 -- Có --> N9
    N8 -- Không --> N10
    N6 -- Không --> N11
    N9 --> N1
    N10 --> N1
    N11 --> N1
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
:Mở Nguồn dữ liệu hoặc Mô hình AI;
|Hệ thống|
:Hiển thị danh sách và trạng thái\ntài nguyên;
|Người dùng|
:Chọn thao tác và xác nhận thay đổi;
|Hệ thống|
:Kiểm tra dữ liệu, quyền và ràng\nbuộc;
|Hệ thống|
if (Thao tác hợp lệ?) then (Có)
|Hệ thống|
:Thực hiện thao tác quản lý;
|Hệ thống|
if (Thực hiện thành công?) then (Có)
|Hệ thống|
:Cập nhật danh sách và trạng thái\ntài nguyên;
else (Không)
|Hệ thống|
:Thông báo lỗi thao tác;
endif
else (Không)
|Hệ thống|
:Từ chối thao tác và nêu lý do;
endif
|Người dùng|
stop
@enduml
```

**Hình 15a: Biểu đồ hoạt động module quản lý nguồn dữ liệu và phiên bản mô hình AI trên web**

Điều kiện: tài khoản quản trị. ,Các thao tác quản lý được gộp theo cùng luồng kiểm tra và cập nhật. Với mô hình AI, cần đối chiếu trạng thái quản lý với trạng thái nạp thực tế; nhãn triển khai không đồng nghĩa đã sẵn sàng, lỗi nạp không tự hoàn tác trạng thái đã lưu.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Nguồn dữ liệu hoặc Mô hình AI"]
      N5["Chọn thao tác và xác nhận thay đổi"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị danh sách và trạng thái<br/>tài nguyên"]
      N4{"Có quyền quản trị?"}
      N6["Kiểm tra dữ liệu, quyền và ràng<br/>buộc"]
      N7{"Thao tác hợp lệ?"}
      N8["Thực hiện thao tác quản lý"]
      N9{"Thực hiện thành công?"}
      N10["Cập nhật danh sách và trạng thái<br/>tài nguyên"]
      N11["Thông báo lỗi thao tác"]
      N12["Từ chối thao tác và nêu lý do"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 -- Có --> N5
    N5 --> N6
    N6 --> N7
    N7 -- Có --> N8
    N8 --> N9
    N9 -- Có --> N10
    N9 -- Không --> N11
    N7 -- Không --> N12
    N4 -- Không --> N1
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
:Mở Nguồn dữ liệu hoặc Mô hình AI;
|Hệ thống|
:Hiển thị danh sách và trạng thái\ntài nguyên;
|Hệ thống|
if (Có quyền quản trị?) then (Có)
|Người dùng|
:Chọn thao tác và xác nhận thay đổi;
|Hệ thống|
:Kiểm tra dữ liệu, quyền và ràng\nbuộc;
|Hệ thống|
if (Thao tác hợp lệ?) then (Có)
|Hệ thống|
:Thực hiện thao tác quản lý;
|Hệ thống|
if (Thực hiện thành công?) then (Có)
|Hệ thống|
:Cập nhật danh sách và trạng thái\ntài nguyên;
else (Không)
|Hệ thống|
:Thông báo lỗi thao tác;
endif
else (Không)
|Hệ thống|
:Từ chối thao tác và nêu lý do;
endif
endif
|Người dùng|
stop
@enduml
```

**Hình 15b: Biểu đồ hoạt động quản lý nguồn dữ liệu và phiên bản mô hình AI trên ứng dụng di động**

Tài khoản nghiên cứu được xem; thêm, sửa, đồng bộ, đổi trạng thái và xóa cần quyền quản trị. ,Các thao tác quản lý được gộp theo cùng luồng kiểm tra và cập nhật. Với mô hình AI, cần đối chiếu trạng thái quản lý với trạng thái nạp thực tế; nhãn triển khai không đồng nghĩa đã sẵn sàng, lỗi nạp không tự hoàn tác trạng thái đã lưu.

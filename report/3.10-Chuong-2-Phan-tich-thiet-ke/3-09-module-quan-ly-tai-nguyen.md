### 3.9. Module quản lý nguồn dữ liệu và phiên bản mô hình AI

Luồng quản lý tài nguyên trên web được mô tả tại Hình 15a; luồng quản lý tại các thẻ của Dữ liệu & AI trên app được mô tả tại Hình 15b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Dữ liệu với vai trò quản trị"]
      U2{"Chọn thao tác?"}
      U3["Thêm, sửa, đổi trạng thái hoặc đồng bộ nguồn"]
      U4["Xác nhận xóa nguồn"]
      U5["Thêm hoặc cập nhật phiên bản mô hình"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị nguồn, phiên bản và trạng thái engine"]
      S2{"Thao tác nguồn được chấp nhận?"}
      S3["Thông báo lỗi; giữ dữ liệu hiện tại"]
      S4["Cập nhật danh sách và kết quả thao tác nguồn"]
      S5{"Nguồn đủ điều kiện xóa?"}
      S6["Xóa nguồn; cập nhật danh sách"]
      S7["Báo nguồn còn ràng buộc; gợi ý tạm ngừng"]
      S8{"Thao tác mô hình hợp lệ?"}
      S9["Lưu thông tin và trạng thái quản lý phiên bản"]
      S10{"Cần cập nhật mô hình đang phục vụ?"}
      S11["Yêu cầu engine nạp lại mô hình"]
      S12{"Engine phản hồi và nạp thành công?"}
      S13["Hiển thị mô hình đã nạp thực tế"]
      S14["Giữ trạng thái đã lưu; hiển thị lỗi nạp hoặc lỗi kết nối"]
    end
    U0 --> U1 --> S1 --> U2
    U2 -- Quản lý nguồn --> U3 --> S2
    S2 -- Không --> S3 --> U2
    S2 -- Có --> S4 --> U2
    U2 -- Xóa nguồn --> U4 --> S5
    S5 -- Có --> S6 --> U2
    S5 -- Không --> S7 --> U2
    U2 -- Quản lý mô hình --> U5 --> S8
    S8 -- Không --> S3
    S8 -- Có --> S9 --> S10
    S10 -- Không --> U2
    S10 -- Có --> S11 --> S12
    S12 -- Có --> S13 --> U2
    S12 -- Không --> S14 --> U2
    U2 -- Kết thúc --> UZ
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
:Mở Dữ liệu với vai trò\nquản trị;
|Hệ thống|
:Hiển thị nguồn, phiên bản\nvà trạng thái engine;
|Người dùng|
repeat
|Người dùng|
if (Chọn thao tác?) then (Quản lý nguồn)
|Người dùng|
:Thêm, sửa, đổi trạng thái\nhoặc đồng bộ nguồn;
|Hệ thống|
if (Thao tác nguồn được chấp\nnhận?) then (Có)
|Hệ thống|
:Cập nhật danh sách và kết\nquả thao tác nguồn;
else (Không)
|Hệ thống|
:Thông báo lỗi, giữ dữ\nliệu hiện tại;
endif
elseif (Chọn thao tác\nPhương án: Xóa nguồn?) then (Xóa nguồn)
|Người dùng|
:Xác nhận xóa nguồn;
|Hệ thống|
if (Nguồn đủ điều kiện xóa?) then (Có)
|Hệ thống|
:Xóa nguồn, cập nhật danh\nsách;
else (Không)
|Hệ thống|
:Báo nguồn còn ràng buộc,\ngợi ý tạm ngừng;
endif
elseif (Chọn thao tác\nPhương án: Quản lý mô hình?) then (Quản lý mô hình)
|Người dùng|
:Thêm hoặc cập nhật phiên\nbản mô hình;
|Hệ thống|
if (Thao tác mô hình hợp lệ?) then (Có)
|Hệ thống|
:Lưu thông tin và trạng\nthái quản lý phiên bản;
|Hệ thống|
if (Cần cập nhật mô hình đang\nphục vụ?) then (Có)
|Hệ thống|
:Yêu cầu engine nạp lại mô\nhình;
|Hệ thống|
if (Engine phản hồi và nạp\nthành công?) then (Có)
|Hệ thống|
:Hiển thị mô hình đã nạp\nthực tế;
else (Không)
|Hệ thống|
:Giữ trạng thái đã lưu,\nhiển thị lỗi nạp hoặc lỗi\nkết nối;
endif
endif
else (Không)
|Hệ thống|
:Thông báo lỗi, giữ dữ\nliệu hiện tại;
endif
else (Kết thúc)
stop
endif
|Người dùng|
repeat while (Chưa chọn Kết thúc?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 15a: Biểu đồ hoạt động module quản lý nguồn dữ liệu và phiên bản mô hình AI trên web**

Người dùng có vai trò quản trị quản lý nguồn dữ liệu và phiên bản mô hình. Hệ thống kiểm tra ràng buộc trước khi xóa nguồn. Trạng thái phiên bản đã lưu và trạng thái nạp thực tế của engine được hiển thị riêng; lỗi nạp không tự hoàn tác trạng thái quản lý.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Dữ liệu & AI; chọn Nguồn hoặc Model AI"]
      U2["Xem danh sách hoặc mở chi tiết"]
      U3{"Chọn thao tác quản trị?"}
      U4["Nhập biểu mẫu nguồn hoặc xác nhận thao tác nguồn"]
      U5["Nhập biểu mẫu model hoặc xác nhận đổi trạng thái / xóa"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1{"Có quyền mở Dữ liệu & AI?"}
      S2["Thông báo không có quyền"]
      S3["Tải tài nguyên; tải thêm trạng thái engine ở Model AI"]
      S4{"Có quyền quản trị?"}
      S5["Chỉ hiển thị chức năng xem"]
      S6["Gửi yêu cầu theo thao tác đã chọn"]
      S7{"Backend chấp nhận?"}
      S8["Hiển thị lỗi; giữ dữ liệu hiện tại"]
      S9["Thông báo kết quả và tải lại danh sách"]
      S10{"Đang ở Model AI?"}
      S11["Tải lại trạng thái engine; hiển thị riêng nếu lỗi"]
    end
    U0 --> U1
    U1 --> S1
    S1 -- Không --> S2
    S2 --> UZ
    S1 -- Có --> S3
    S3 --> U2
    U2 --> S4
    S4 -- Không --> S5
    S5 --> UZ
    S4 -- Có --> U3
    U3 -- Nguồn --> U4
    U3 -- Model AI --> U5
    U3 -- Kết thúc xem --> UZ
    U4 --> S6
    U5 --> S6
    S6 --> S7
    S7 -- Không --> S8
    S8 --> U3
    S7 -- Có --> S9
    S9 --> S10
    S10 -- Có --> S11
    S11 --> U2
    S10 -- Không --> U2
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
:Mở Dữ liệu & AI, chọn\nNguồn hoặc Model AI;
|Hệ thống|
if (Có quyền mở Dữ liệu & AI?) then (Có)
|Hệ thống|
:Tải tài nguyên, tải thêm\ntrạng thái engine ở Model\nAI;
|Hệ thống|
repeat
|Người dùng|
:Xem danh sách hoặc mở chi\ntiết;
|Hệ thống|
if (Có quyền quản trị?) then (Có)
|Hệ thống|
repeat
|Người dùng|
if (Chọn thao tác quản trị?) then (Nguồn)
|Người dùng|
:Nhập biểu mẫu nguồn hoặc\nxác nhận thao tác nguồn;
elseif (Chọn thao tác quản trị\nPhương án: Model AI?) then (Model AI)
|Người dùng|
:Nhập biểu mẫu model hoặc\nxác nhận đổi trạng thái /\nxóa;
else (Kết thúc xem)
stop
endif
|Hệ thống|
:Gửi yêu cầu theo thao tác\nđã chọn;
|Hệ thống|
if (Backend chấp nhận?) then (Có)
|Hệ thống|
:Thông báo kết quả và tải\nlại danh sách;
|Hệ thống|
if (Đang ở Model AI?) then (Có)
|Hệ thống|
:Tải lại trạng thái\nengine, hiển thị riêng\nnếu lỗi;
endif
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Hiển thị lỗi, giữ dữ liệu\nhiện tại;
endif
|Hệ thống|
repeat while (Backend chưa chấp nhận\nthao tác quản trị?) is (Có) not (Không)
else (Không)
|Hệ thống|
:Chỉ hiển thị chức năng\nxem;
stop
endif
|Hệ thống|
repeat while (Thao tác vừa thành công\nvà quay lại danh sách?) is (Có) not (Không)
else (Không)
|Hệ thống|
:Thông báo không có quyền;
endif
|Người dùng|
stop
@enduml
```

**Hình 15b: Biểu đồ hoạt động quản lý nguồn dữ liệu và phiên bản mô hình AI trên ứng dụng di động**

Người dùng có vai trò nghiên cứu được xem tài nguyên; các thao tác thay đổi cần vai trò quản trị. Sau khi lưu, app tải lại danh sách và kiểm tra riêng trạng thái engine đối với mô hình AI.

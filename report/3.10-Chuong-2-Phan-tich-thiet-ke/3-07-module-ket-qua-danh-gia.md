### 3.7. Module xem kết quả và đánh giá sai số của mô phỏng

Luồng xem lại phiên và yêu cầu đánh giá trên web được mô tả tại Hình 13a; luồng xem kết quả ngay trên bản đồ app được mô tả tại Hình 13b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở danh sách và chọn phiên mô phỏng"]
      U2{"Chọn thao tác với kết quả?"}
      U3["Chọn giờ, tỉnh hoặc biểu đồ"]
      U4["Nhập ghi chú và chọn Lưu"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1{"Phiên hoàn tất và được phép xem?"}
      S2["Hiển thị trạng thái hoặc lỗi truy cập"]
      S3["Hiển thị bản đồ, bảng và dữ liệu nền"]
      S4["Cập nhật kết quả theo lựa chọn"]
      S5{"Lưu ghi chú thành công?"}
      S6["Hiển thị ghi chú đã lưu"]
      S7["Thông báo lỗi; giữ nội dung để sửa"]
      S8{"Đã có đánh giá được lưu?"}
      S9["Hiển thị đánh giá đã lưu"]
      S10{"Có quan trắc phù hợp?"}
      S11["Tính, lưu và hiển thị sai số cùng mức phủ dữ liệu"]
      S12["Thông báo chưa thể đánh giá; giữ kết quả"]
    end
    U0 --> U1 --> S1
    S1 -- Không --> S2 --> UZ
    S1 -- Có --> S3 --> U2
    U2 -- Xem theo giờ / tỉnh --> U3 --> S4 --> U2
    U2 -- Lưu ghi chú --> U4 --> S5
    S5 -- Có --> S6 --> U2
    S5 -- Không --> S7 --> U4
    U2 -- Xem đánh giá --> S8
    S8 -- Có --> S9 --> U2
    S8 -- Không --> S10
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
:Mở danh sách và chọn\nphiên mô phỏng;
|Hệ thống|
if (Phiên hoàn tất và được\nphép xem?) then (Có)
|Hệ thống|
:Hiển thị bản đồ, bảng và\ndữ liệu nền;
|Người dùng|
repeat
|Người dùng|
if (Chọn thao tác với kết\nquả?) then (Xem theo giờ / tỉnh)
|Người dùng|
:Chọn giờ, tỉnh hoặc biểu\nđồ;
|Hệ thống|
:Cập nhật kết quả theo lựa\nchọn;
elseif (Chọn thao tác với kết\nquả\nPhương án: Lưu ghi chú?) then (Lưu ghi chú)
|Hệ thống|
repeat
|Người dùng|
:Nhập ghi chú và chọn Lưu;
|Hệ thống|
if (Lưu ghi chú thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Thông báo lỗi, giữ nội\ndung để sửa;
endif
|Hệ thống|
repeat while (Ghi chú chưa được lưu\nthành công?) is (Có) not (Không)
|Hệ thống|
:Hiển thị ghi chú đã lưu;
elseif (Chọn thao tác với kết\nquả\nPhương án: Xem đánh giá?) then (Xem đánh giá)
|Hệ thống|
if (Đã có đánh giá được lưu?) then (Có)
|Hệ thống|
:Hiển thị đánh giá đã lưu;
else (Không)
|Hệ thống|
if (Có quan trắc phù hợp?) then (Có)
|Hệ thống|
:Tính, lưu và hiển thị sai\nsố cùng mức phủ dữ liệu;
else (Không)
|Hệ thống|
:Thông báo chưa thể đánh\ngiá, giữ kết quả;
endif
endif
else (Kết thúc xem)
stop
endif
|Người dùng|
repeat while (Chưa chọn Kết thúc xem?) is (Có) not (Không)
else (Không)
|Hệ thống|
:Hiển thị trạng thái hoặc\nlỗi truy cập;
endif
|Người dùng|
stop
@enduml
```

**Hình 13a: Biểu đồ hoạt động module xem kết quả và đánh giá sai số của mô phỏng trên web**

Người dùng có vai trò nghiên cứu hoặc quản trị xem phiên được phép truy cập, đổi giờ hoặc tỉnh và lưu ghi chú khi cần. Hệ thống hiển thị đánh giá đã lưu hoặc tính sai số khi có quan trắc phù hợp; thiếu quan trắc không ngăn xem kết quả. Trợ lý có thể giải thích kết quả nhưng không thay thế phép tính sai số.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1{"Chọn thao tác khi xem kết quả?"}
      U2["Đổi mốc giờ hoặc phát / dừng chuỗi giờ"]
      U3["Đổi lớp bản đồ"]
      U4["Chọn Dừng mô phỏng"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Nhận trạng thái hoàn tất của phiên đang theo dõi"]
      S2["Tải chuỗi kết quả cho tỉnh mô phỏng"]
      S3{"Có chuỗi kết quả?"}
      S4["Hiển thị lỗi chưa lấy được kết quả"]
      S5["Mở giờ đầu; hiển thị chỉ số và so với nền"]
      S6["Cập nhật kết quả theo giờ và lớp đang chọn"]
      S7{"Lớp có trong kết quả mô phỏng?"}
      S8["Cập nhật màu tỉnh theo kết quả"]
      S9["Ghi chú lớp không có số liệu mô phỏng"]
      S10["Dừng phát, bỏ lớp kết quả và về bản đồ thời tiết"]
    end
    U0 --> S1
    S1 --> S2
    S2 --> S3
    S3 -- Không / lỗi tải --> S4
    S4 --> UZ
    S3 -- Có --> S5
    S5 --> U1
    U1 -- Thời gian --> U2
    U2 --> S6
    S6 --> S7
    U1 -- Lớp dữ liệu --> U3
    U3 --> S7
    S7 -- Có --> S8
    S7 -- Không --> S9
    S8 --> U1
    S9 --> U1
    U1 -- Thoát kết quả --> U4
    U4 --> S10
    S10 --> UZ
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
|Hệ thống|
:Nhận trạng thái hoàn tất\ncủa phiên đang theo dõi;
|Hệ thống|
:Tải chuỗi kết quả cho\ntỉnh mô phỏng;
|Hệ thống|
if (Có chuỗi kết quả?) then (Có)
|Hệ thống|
:Mở giờ đầu, hiển thị chỉ\nsố và so với nền;
|Người dùng|
repeat
|Người dùng|
if (Chọn thao tác khi xem kết\nquả?) then (Thời gian)
|Người dùng|
:Đổi mốc giờ hoặc phát /\ndừng chuỗi giờ;
|Hệ thống|
:Cập nhật kết quả theo giờ\nvà lớp đang chọn;
|Hệ thống|
if (Lớp có trong kết quả mô\nphỏng?) then (Có)
|Hệ thống|
:Cập nhật màu tỉnh theo\nkết quả;
else (Không)
|Hệ thống|
:Ghi chú lớp không có số\nliệu mô phỏng;
endif
elseif (Chọn thao tác khi xem kết\nquả\nPhương án: Lớp dữ liệu?) then (Lớp dữ liệu)
|Người dùng|
:Đổi lớp bản đồ;
|Hệ thống|
if (Lớp có trong kết quả mô\nphỏng?) then (Có)
|Hệ thống|
:Cập nhật màu tỉnh theo\nkết quả;
else (Không)
|Hệ thống|
:Ghi chú lớp không có số\nliệu mô phỏng;
endif
else (Thoát kết quả)
|Người dùng|
:Chọn Dừng mô phỏng;
|Hệ thống|
:Dừng phát, bỏ lớp kết quả\nvà về bản đồ thời tiết;
stop
endif
|Người dùng|
repeat while (Chưa chọn thoát kết quả?) is (Có) not (Không)
else (Không / lỗi tải)
|Hệ thống|
:Hiển thị lỗi chưa lấy\nđược kết quả;
endif
|Người dùng|
stop
@enduml
```

**Hình 13b: Biểu đồ hoạt động xem kết quả mô phỏng trên bản đồ ứng dụng di động**

App tải kết quả phiên đang theo dõi và hiển thị trên bản đồ theo giờ, lớp dữ liệu. Người dùng có thể đổi giờ, phát/dừng chuỗi kết quả và đối chiếu với dữ liệu nền; app chưa có thao tác tính sai số với quan trắc.

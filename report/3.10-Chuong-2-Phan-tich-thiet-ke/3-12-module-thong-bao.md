### 3.12. Module quản lý thông báo

Luồng thông báo trên web được mô tả tại Hình 18a; luồng danh sách và cài đặt thông báo trên app được mô tả tại Hình 18b.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Thông báo hoặc Cài đặt thông<br/>báo"]
      N3{"Chỉnh cài đặt?"}
      N4["Điều chỉnh lựa chọn nhận thông báo<br/>và lưu"]
      N10["Lọc, mở nội dung hoặc cập nhật<br/>trạng thái thông báo"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N5["Kiểm tra và lưu cài đặt"]
      N6{"Lưu thành công?"}
      N7["Hiển thị cài đặt có hiệu lực"]
      N8["Thông báo lỗi và giữ cài đặt cũ"]
      N9["Hiển thị danh sách và số chưa đọc"]
      N11["Xử lý yêu cầu và hiển thị nội dung<br/>hoặc kết quả thao tác"]
    end
    N0 --> N2
    N2 --> N3
    N3 -- Có --> N4
    N4 --> N5
    N5 --> N6
    N6 -- Có --> N7
    N6 -- Không --> N8
    N3 -- Không --> N9
    N9 --> N10
    N10 --> N11
    N7 --> N1
    N8 --> N1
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
:Mở Thông báo hoặc Cài đặt thông\nbáo;
|Người dùng|
if (Chỉnh cài đặt?) then (Có)
|Người dùng|
:Điều chỉnh lựa chọn nhận thông báo\nvà lưu;
|Hệ thống|
:Kiểm tra và lưu cài đặt;
|Hệ thống|
if (Lưu thành công?) then (Có)
|Hệ thống|
:Hiển thị cài đặt có hiệu lực;
else (Không)
|Hệ thống|
:Thông báo lỗi và giữ cài đặt cũ;
endif
else (Không)
|Hệ thống|
:Hiển thị danh sách và số chưa đọc;
|Người dùng|
:Lọc, mở nội dung hoặc cập nhật\ntrạng thái thông báo;
|Hệ thống|
:Xử lý yêu cầu và hiển thị nội dung\nhoặc kết quả thao tác;
endif
|Người dùng|
stop
@enduml
```

**Hình 18a: Biểu đồ hoạt động module quản lý thông báo trên web**

Điều kiện: đã đăng nhập. Xem danh sách và chỉnh cài đặt là hai lựa chọn độc lập. Có thể đánh dấu tất cả đã đọc hoặc ẩn thông báo. Quản trị viên còn có luồng gửi thông báo hệ thống: nhập nội dung, xác nhận gửi và xem danh sách đã gửi. Chỉ thông báo thuộc tài khoản mới được cập nhật; cài đặt không hợp lệ phải được sửa trước khi lưu.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Thông báo hoặc Cài đặt thông<br/>báo"]
      N3{"Chỉnh cài đặt?"}
      N4["Điều chỉnh lựa chọn nhận thông báo<br/>và lưu"]
      N10["Lọc, mở nội dung hoặc cập nhật<br/>trạng thái thông báo"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N5["Kiểm tra và lưu cài đặt"]
      N6{"Lưu thành công?"}
      N7["Hiển thị cài đặt có hiệu lực"]
      N8["Thông báo lỗi và giữ cài đặt cũ"]
      N9["Hiển thị danh sách và số chưa đọc"]
      N11["Xử lý yêu cầu và hiển thị nội dung<br/>hoặc kết quả thao tác"]
    end
    N0 --> N2
    N2 --> N3
    N3 -- Có --> N4
    N4 --> N5
    N5 --> N6
    N6 -- Có --> N7
    N6 -- Không --> N8
    N3 -- Không --> N9
    N9 --> N10
    N10 --> N11
    N7 --> N1
    N8 --> N1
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
:Mở Thông báo hoặc Cài đặt thông\nbáo;
|Người dùng|
if (Chỉnh cài đặt?) then (Có)
|Người dùng|
:Điều chỉnh lựa chọn nhận thông báo\nvà lưu;
|Hệ thống|
:Kiểm tra và lưu cài đặt;
|Hệ thống|
if (Lưu thành công?) then (Có)
|Hệ thống|
:Hiển thị cài đặt có hiệu lực;
else (Không)
|Hệ thống|
:Thông báo lỗi và giữ cài đặt cũ;
endif
else (Không)
|Hệ thống|
:Hiển thị danh sách và số chưa đọc;
|Người dùng|
:Lọc, mở nội dung hoặc cập nhật\ntrạng thái thông báo;
|Hệ thống|
:Xử lý yêu cầu và hiển thị nội dung\nhoặc kết quả thao tác;
endif
|Người dùng|
stop
@enduml
```

**Hình 18b: Biểu đồ hoạt động quản lý thông báo trên ứng dụng di động**

Điều kiện: đã đăng nhập. Xem danh sách và chỉnh cài đặt là hai lựa chọn độc lập. Có thể đọc tất cả hoặc xóa thông báo khỏi danh sách cá nhân; lỗi tải/cập nhật cho phép thử lại. App chưa tích hợp FCM, sơ đồ không mô tả nhận thông báo đẩy. Chỉ thông báo thuộc tài khoản mới được cập nhật; cài đặt không hợp lệ phải được sửa trước khi lưu.

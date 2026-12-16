### 3.12. Module quản lý thông báo

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Luồng thông báo trên web được mô tả tại Hình 2.25; luồng danh sách và cài đặt thông báo trên app được mô tả tại Hình 2.26.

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

**Hình 2.25: Biểu đồ hoạt động module quản lý thông báo trên web**

Biểu đồ mô tả quy trình xem và cài đặt thông báo trên website. Sau khi đăng nhập, người dùng mở mục Thông báo để xem danh sách cùng số lượng chưa đọc, sau đó có thể lọc, mở nội dung, đánh dấu đã đọc hoặc ẩn thông báo khỏi danh sách cá nhân. Hệ thống xử lý yêu cầu và hiển thị nội dung hoặc kết quả thao tác đối với các thông báo thuộc tài khoản. Nếu muốn thay đổi cách nhận thông báo, người dùng mở Cài đặt thông báo, điều chỉnh các lựa chọn và chọn Lưu. Hệ thống kiểm tra và lưu cài đặt; nếu thành công thì hiển thị thiết lập có hiệu lực, nếu thất bại thì báo lỗi và giữ giá trị cũ. Ngoài ra, quản trị viên có thể nhập nội dung, xác nhận gửi thông báo hệ thống và xem danh sách đã gửi.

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

**Hình 2.26: Biểu đồ hoạt động quản lý thông báo trên ứng dụng di động**

Biểu đồ mô tả quy trình quản lý thông báo trên ứng dụng di động. Người dùng đã đăng nhập mở màn hình Thông báo để xem danh sách và số lượng chưa đọc, lựa chọn bộ lọc, mở nội dung hoặc thực hiện đánh dấu tất cả đã đọc và xóa khỏi danh sách cá nhân. Hệ thống xử lý yêu cầu rồi hiển thị nội dung hoặc kết quả cập nhật; nếu xảy ra lỗi, ứng dụng thông báo để người dùng thử lại. Người dùng cũng có thể mở trực tiếp Cài đặt thông báo, thay đổi các lựa chọn nhận thông báo và chọn Lưu. Nếu kiểm tra và lưu thành công, ứng dụng hiển thị cài đặt có hiệu lực; nếu không, ứng dụng báo lỗi và giữ thiết lập cũ. Luồng này mô tả danh sách và cài đặt thông báo trong ứng dụng; chức năng nhận thông báo đẩy qua FCM chưa được tích hợp.

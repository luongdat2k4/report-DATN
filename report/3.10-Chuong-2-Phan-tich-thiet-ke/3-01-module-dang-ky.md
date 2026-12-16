### 3.1. Module đăng ký tài khoản

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Luồng đăng ký trên web được mô tả tại Hình 2.3; luồng đăng ký trên ứng dụng di động được mô tả riêng tại Hình 2.4.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Đăng ký"]
      N4["Nhập thông tin và xác nhận đăng ký"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị biểu mẫu đăng ký"]
      N5["Kiểm tra thông tin đăng ký"]
      N6{"Thông tin hợp lệ và chưa được sử<br/>dụng?"}
      N7["Tạo tài khoản người dùng"]
      N8{"Tạo thành công?"}
      N9["Đăng nhập và mở trang chính"]
      N10["Thông báo lỗi và cho thử lại"]
      N11["Thông báo thông tin cần sửa"]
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
:Mở Đăng ký;
|Hệ thống|
:Hiển thị biểu mẫu đăng ký;
|Người dùng|
:Nhập thông tin và xác nhận đăng ký;
|Hệ thống|
:Kiểm tra thông tin đăng ký;
|Hệ thống|
if (Thông tin hợp lệ và chưa được sử\ndụng?) then (Có)
|Hệ thống|
:Tạo tài khoản người dùng;
|Hệ thống|
if (Tạo thành công?) then (Có)
|Hệ thống|
:Đăng nhập và mở trang chính;
else (Không)
|Hệ thống|
:Thông báo lỗi và cho thử lại;
endif
else (Không)
|Hệ thống|
:Thông báo thông tin cần sửa;
endif
|Người dùng|
stop
@enduml
```

**Hình 2.3: Biểu đồ hoạt động module đăng ký tài khoản trên web**

Biểu đồ mô tả quy trình đăng ký tài khoản trên website. Người dùng mở trang Đăng ký, hệ thống hiển thị biểu mẫu để nhập các thông tin cần thiết. Sau khi người dùng xác nhận đăng ký, hệ thống kiểm tra tính hợp lệ của thông tin và việc trùng định danh. Nếu thông tin không hợp lệ hoặc đã được sử dụng, hệ thống thông báo nội dung cần sửa; nếu hợp lệ, hệ thống tiến hành tạo tài khoản. Khi tạo tài khoản thành công, hệ thống đăng nhập cho người dùng và chuyển đến trang chính; nếu xảy ra lỗi, hệ thống thông báo để người dùng thử lại. Ngoài ra, người dùng có thể đăng ký qua Google hoặc Microsoft khi phương thức tương ứng khả dụng.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Đăng ký"]
      N4["Nhập thông tin, đồng ý điều khoản<br/>và đăng ký"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị biểu mẫu đăng ký"]
      N5["Kiểm tra thông tin đăng ký"]
      N6{"Thông tin hợp lệ và chưa được sử<br/>dụng?"}
      N7["Tạo tài khoản người dùng"]
      N8{"Tạo thành công?"}
      N9["Đăng nhập và mở Dự báo"]
      N10["Thông báo lỗi và cho thử lại"]
      N11["Thông báo thông tin cần sửa"]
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
:Mở Đăng ký;
|Hệ thống|
:Hiển thị biểu mẫu đăng ký;
|Người dùng|
:Nhập thông tin, đồng ý điều khoản\nvà đăng ký;
|Hệ thống|
:Kiểm tra thông tin đăng ký;
|Hệ thống|
if (Thông tin hợp lệ và chưa được sử\ndụng?) then (Có)
|Hệ thống|
:Tạo tài khoản người dùng;
|Hệ thống|
if (Tạo thành công?) then (Có)
|Hệ thống|
:Đăng nhập và mở Dự báo;
else (Không)
|Hệ thống|
:Thông báo lỗi và cho thử lại;
endif
else (Không)
|Hệ thống|
:Thông báo thông tin cần sửa;
endif
|Người dùng|
stop
@enduml
```

**Hình 2.4: Biểu đồ hoạt động đăng ký tài khoản trên ứng dụng di động**

Biểu đồ mô tả quy trình đăng ký tài khoản trên ứng dụng di động. Từ màn hình Đăng nhập, người dùng chọn Đăng ký để mở biểu mẫu đăng ký. Người dùng nhập đầy đủ thông tin, đồng ý điều khoản và xác nhận đăng ký; hệ thống kiểm tra thông tin đã nhập và việc trùng định danh. Nếu thông tin không hợp lệ hoặc đã được sử dụng, ứng dụng hiển thị lỗi để người dùng chỉnh sửa. Nếu thông tin hợp lệ, hệ thống tạo tài khoản, thiết lập phiên đăng nhập và mở màn hình Dự báo sau khi đăng ký thành công. Trường hợp không tạo được tài khoản, ứng dụng thông báo lỗi để người dùng thử lại; người dùng cũng có thể quay về Đăng nhập mà không tiếp tục đăng ký.

### 3.11. Module quản lý hồ sơ và tùy chọn cá nhân

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Luồng cập nhật tài khoản trên web được mô tả tại Hình 2.23; các nhánh hồ sơ, mật khẩu và tự lưu tùy chọn trên app được mô tả tại Hình 2.24.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Tài khoản"]
      N4{"Chỉnh tùy chọn hiển thị?"}
      N5["Chọn đơn vị đo, ngôn ngữ hoặc tùy<br/>chọn khác"]
      N10["Chỉnh hồ sơ hoặc đổi/đặt mật khẩu<br/>và xác nhận"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị hồ sơ và các tùy chọn"]
      N6["Kiểm tra và lưu tùy chọn"]
      N7{"Lưu thành công?"}
      N8["Áp dụng tùy chọn mới"]
      N9["Thông báo lỗi và giữ tùy chọn cũ"]
      N11["Kiểm tra và lưu thông tin tài<br/>khoản"]
      N12{"Cập nhật thành công?"}
      N13["Hiển thị thông tin mới và cập nhật<br/>phiên nếu đổi mật khẩu"]
      N14["Thông báo thông tin cần sửa hoặc<br/>lỗi lưu"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 -- Có --> N5
    N5 --> N6
    N6 --> N7
    N7 -- Có --> N8
    N7 -- Không --> N9
    N4 -- Không --> N10
    N10 --> N11
    N11 --> N12
    N12 -- Có --> N13
    N12 -- Không --> N14
    N8 --> N1
    N9 --> N1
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
:Mở Tài khoản;
|Hệ thống|
:Hiển thị hồ sơ và các tùy chọn;
|Người dùng|
if (Chỉnh tùy chọn hiển thị?) then (Có)
|Người dùng|
:Chọn đơn vị đo, ngôn ngữ hoặc tùy\nchọn khác;
|Hệ thống|
:Kiểm tra và lưu tùy chọn;
|Hệ thống|
if (Lưu thành công?) then (Có)
|Hệ thống|
:Áp dụng tùy chọn mới;
else (Không)
|Hệ thống|
:Thông báo lỗi và giữ tùy chọn cũ;
endif
else (Không)
|Người dùng|
:Chỉnh hồ sơ hoặc đổi/đặt mật khẩu\nvà xác nhận;
|Hệ thống|
:Kiểm tra và lưu thông tin tài\nkhoản;
|Hệ thống|
if (Cập nhật thành công?) then (Có)
|Hệ thống|
:Hiển thị thông tin mới và cập nhật\nphiên nếu đổi mật khẩu;
else (Không)
|Hệ thống|
:Thông báo thông tin cần sửa hoặc\nlỗi lưu;
endif
endif
|Người dùng|
stop
@enduml
```

**Hình 2.23: Biểu đồ hoạt động module quản lý hồ sơ và tùy chọn cá nhân trên web**

Biểu đồ mô tả quy trình cập nhật hồ sơ và tùy chọn cá nhân trên website. Sau khi đăng nhập, người dùng mở mục Tài khoản, hệ thống hiển thị hồ sơ cùng các lựa chọn chỉnh sửa. Nếu chọn tùy chọn hiển thị, người dùng điều chỉnh đơn vị đo, ngôn ngữ hoặc các thiết lập khác rồi lưu; hệ thống kiểm tra, lưu theo tài khoản và áp dụng khi thành công, còn nếu thất bại thì thông báo lỗi và giữ giá trị cũ. Nếu chọn chỉnh hồ sơ hoặc đổi/đặt mật khẩu, người dùng nhập thông tin và xác nhận để hệ thống kiểm tra, cập nhật và hiển thị kết quả. Khi đổi mật khẩu thành công, phiên đăng nhập cũng được cập nhật; tài khoản đã có mật khẩu cần cung cấp mật khẩu hiện tại, còn tài khoản chưa có thực hiện đặt mật khẩu lần đầu. Người dùng có thể mở lịch sử hoạt động từ mục Tài khoản.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Tài khoản"]
      N4{"Chỉnh tùy chọn hiển thị?"}
      N5["Chọn đơn vị đo, ngôn ngữ hoặc tùy<br/>chọn khác"]
      N10["Chỉnh hồ sơ hoặc đổi/đặt mật khẩu<br/>và xác nhận"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị hồ sơ và các tùy chọn"]
      N6["Tự lưu tùy chọn trên thiết bị"]
      N7{"Lưu thành công?"}
      N8["Áp dụng tùy chọn mới"]
      N9["Thông báo lỗi và giữ tùy chọn cũ"]
      N11["Kiểm tra và lưu thông tin tài<br/>khoản"]
      N12{"Cập nhật thành công?"}
      N13["Hiển thị thông tin mới và cập nhật<br/>phiên nếu đổi mật khẩu"]
      N14["Thông báo thông tin cần sửa hoặc<br/>lỗi lưu"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 -- Có --> N5
    N5 --> N6
    N6 --> N7
    N7 -- Có --> N8
    N7 -- Không --> N9
    N4 -- Không --> N10
    N10 --> N11
    N11 --> N12
    N12 -- Có --> N13
    N12 -- Không --> N14
    N8 --> N1
    N9 --> N1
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
:Mở Tài khoản;
|Hệ thống|
:Hiển thị hồ sơ và các tùy chọn;
|Người dùng|
if (Chỉnh tùy chọn hiển thị?) then (Có)
|Người dùng|
:Chọn đơn vị đo, ngôn ngữ hoặc tùy\nchọn khác;
|Hệ thống|
:Tự lưu tùy chọn trên thiết bị;
|Hệ thống|
if (Lưu thành công?) then (Có)
|Hệ thống|
:Áp dụng tùy chọn mới;
else (Không)
|Hệ thống|
:Thông báo lỗi và giữ tùy chọn cũ;
endif
else (Không)
|Người dùng|
:Chỉnh hồ sơ hoặc đổi/đặt mật khẩu\nvà xác nhận;
|Hệ thống|
:Kiểm tra và lưu thông tin tài\nkhoản;
|Hệ thống|
if (Cập nhật thành công?) then (Có)
|Hệ thống|
:Hiển thị thông tin mới và cập nhật\nphiên nếu đổi mật khẩu;
else (Không)
|Hệ thống|
:Thông báo thông tin cần sửa hoặc\nlỗi lưu;
endif
endif
|Người dùng|
stop
@enduml
```

**Hình 2.24: Biểu đồ hoạt động quản lý hồ sơ và tùy chọn cá nhân trên ứng dụng di động**

Biểu đồ mô tả quy trình quản lý hồ sơ và tùy chọn cá nhân trên ứng dụng di động. Người dùng mở Tài khoản để xem hồ sơ và lựa chọn nội dung cần thay đổi. Khi chỉnh đơn vị đo, ngôn ngữ hoặc tùy chọn hiển thị khác, ứng dụng tự lưu riêng cho tài khoản trên thiết bị và áp dụng sau khi thành công; nếu lưu thất bại, ứng dụng thông báo lỗi và giữ tùy chọn cũ. Khi chỉnh hồ sơ hoặc đổi/đặt mật khẩu, người dùng nhập thông tin rồi xác nhận, hệ thống kiểm tra và lưu thay đổi. Nếu thành công, ứng dụng hiển thị thông tin mới và cập nhật phiên khi đổi mật khẩu; nếu thất bại, ứng dụng thông báo để người dùng sửa hoặc thử lại. Từ Tài khoản, người dùng cũng có thể xem lịch sử hoạt động hoặc đăng xuất.

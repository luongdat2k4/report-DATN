### 3.2. Module đăng nhập và cấp lại phiên đăng nhập

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Luồng đăng nhập trên web được mô tả tại Hình 2.5; luồng khởi động, kiểm tra phiên và đăng nhập trên app được mô tả tại Hình 2.6.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Đăng nhập"]
      N4["Chọn phương thức và cung cấp thông<br/>tin xác thực"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị phương thức khả dụng"]
      N5["Kiểm tra thông tin và trạng thái<br/>tài khoản"]
      N6{"Xác thực thành công?"}
      N7["Thiết lập phiên và mở trang chính"]
      N8["Thông báo lỗi và cho đăng nhập lại"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
    N6 -- Có --> N7
    N6 -- Không --> N8
    N7 --> N1
    N8 --> N1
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
:Mở Đăng nhập;
|Hệ thống|
:Hiển thị phương thức khả dụng;
|Người dùng|
:Chọn phương thức và cung cấp thông\ntin xác thực;
|Hệ thống|
:Kiểm tra thông tin và trạng thái\ntài khoản;
|Hệ thống|
if (Xác thực thành công?) then (Có)
|Hệ thống|
:Thiết lập phiên và mở trang chính;
else (Không)
|Hệ thống|
:Thông báo lỗi và cho đăng nhập lại;
endif
|Người dùng|
stop
@enduml
```

**Hình 2.5: Biểu đồ hoạt động module đăng nhập và cấp lại phiên đăng nhập trên web**

Biểu đồ mô tả quy trình đăng nhập trên website. Người dùng mở trang Đăng nhập, hệ thống hiển thị các phương thức xác thực đang khả dụng. Người dùng chọn phương thức phù hợp và cung cấp thông tin xác thực bằng mật khẩu, mã OTP hoặc tài khoản Google/Microsoft. Hệ thống kiểm tra thông tin cùng trạng thái tài khoản; nếu xác thực thành công, hệ thống thiết lập phiên đăng nhập và chuyển người dùng đến trang chính. Nếu xác thực thất bại, website hiển thị thông báo lỗi và cho phép đăng nhập lại. Trong quá trình sử dụng, khi phiên hết hạn, hệ thống thực hiện làm mới để duy trì thao tác; nếu không thể làm mới, người dùng được yêu cầu đăng nhập lại.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở ứng dụng"]
      N7["Nhập thông tin hoặc chọn Google"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Kiểm tra phiên đã lưu"]
      N4{"Có phiên hợp lệ?"}
      N6["Hiển thị Đăng nhập"]
      N8["Xác thực tài khoản"]
      N9{"Xác thực thành công?"}
      N10["Thiết lập phiên đăng nhập"]
      N11["Thông báo lỗi và giữ Đăng nhập"]
      N12["Mở Dự báo"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 -- Có --> N12
    N4 -- Không --> N6
    N6 --> N7
    N7 --> N8
    N8 --> N9
    N9 -- Có --> N10
    N9 -- Không --> N11
    N11 --> N1
    N10 --> N12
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
:Mở ứng dụng;
|Hệ thống|
:Kiểm tra phiên đã lưu;
|Hệ thống|
if (Có phiên hợp lệ?) then (Có)
else (Không)
|Hệ thống|
:Hiển thị Đăng nhập;
|Người dùng|
:Nhập thông tin hoặc chọn Google;
|Hệ thống|
:Xác thực tài khoản;
|Hệ thống|
if (Xác thực thành công?) then (Có)
|Hệ thống|
:Thiết lập phiên đăng nhập;
else (Không)
|Hệ thống|
:Thông báo lỗi và giữ Đăng nhập;
stop
endif
endif
|Hệ thống|
:Mở Dự báo;
|Người dùng|
stop
@enduml
```

**Hình 2.6: Biểu đồ hoạt động đăng nhập và cấp lại phiên đăng nhập trên ứng dụng di động**

Biểu đồ mô tả quy trình kiểm tra phiên và đăng nhập trên ứng dụng di động. Khi người dùng mở ứng dụng, hệ thống kiểm tra phiên đã lưu; nếu phiên còn hợp lệ, ứng dụng chuyển đến màn hình Dự báo. Nếu chưa có phiên hợp lệ, ứng dụng hiển thị màn hình Đăng nhập để người dùng nhập thông tin hoặc chọn đăng nhập bằng Google. Hệ thống xác thực tài khoản, thiết lập phiên theo lựa chọn ghi nhớ và mở Dự báo khi thành công; nếu thất bại, ứng dụng thông báo lỗi và giữ màn hình Đăng nhập. Trong quá trình sử dụng, ứng dụng làm mới phiên khi cần; nếu không thể duy trì phiên thì yêu cầu đăng nhập lại, còn lỗi mạng khi kiểm tra phiên cho phép thử lại.

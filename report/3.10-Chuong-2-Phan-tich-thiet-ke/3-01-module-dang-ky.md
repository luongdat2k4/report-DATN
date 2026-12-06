### 3.1. Module đăng ký tài khoản

Luồng đăng ký trên web được mô tả tại Hình 7a; luồng đăng ký trên ứng dụng di động được mô tả riêng tại Hình 7b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở trang Đăng ký"]
      U2["Nhập thông tin và chọn Đăng ký"]
      U3["Sửa thông tin hoặc thử lại"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị biểu mẫu đăng ký"]
      S2{"Thông tin hợp lệ?"}
      S3["Đánh dấu lỗi; giữ dữ liệu đã nhập"]
      S4["Gửi yêu cầu tạo tài khoản"]
      S5{"Tạo tài khoản thành công?"}
      S6["Thông báo lỗi đăng ký hoặc kết nối"]
      S7["Lưu phiên đăng nhập và mở trang chính"]
    end
    U0 --> U1 --> S1 --> U2 --> S2
    S2 -- Không --> S3 --> U3 --> U2
    S2 -- Có --> S4 --> S5
    S5 -- Không --> S6 --> U3
    S5 -- Có --> S7 --> UZ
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
:Mở trang Đăng ký;
|Hệ thống|
:Hiển thị biểu mẫu đăng ký;
|Hệ thống|
repeat
|Người dùng|
:Nhập thông tin và chọn\nĐăng ký;
|Hệ thống|
if (Thông tin hợp lệ?) then (Có)
|Hệ thống|
:Gửi yêu cầu tạo tài khoản;
|Hệ thống|
if (Tạo tài khoản thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Thông báo lỗi đăng ký\nhoặc kết nối;
|Người dùng|
:Sửa thông tin hoặc thử\nlại;
endif
else (Không)
|Hệ thống|
:Đánh dấu lỗi, giữ dữ liệu\nđã nhập;
|Người dùng|
:Sửa thông tin hoặc thử\nlại;
endif
|Hệ thống|
repeat while (Thông tin chưa hợp lệ hoặc\ntạo tài khoản chưa thành công?) is (Có) not (Không)
|Hệ thống|
:Lưu phiên đăng nhập và mở\ntrang chính;
|Người dùng|
stop
@enduml
```

**Hình 7a: Biểu đồ hoạt động module đăng ký tài khoản trên web**

Người dùng nhập thông tin trên trang đăng ký. Website báo lỗi để sửa hoặc thử lại; khi tạo tài khoản thành công, website lưu phiên đăng nhập và mở trang chính. Đăng ký qua Google/Microsoft, khi khả dụng, sử dụng luồng xác thực của nhà cung cấp.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Chọn Đăng ký ngay từ Đăng nhập"]
      U2["Nhập thông tin, đồng ý điều khoản và chọn Đăng ký"]
      U3["Sửa thông tin hoặc thử lại"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Mở biểu mẫu Đăng ký trên app"]
      S2{"Dữ liệu và đồng ý điều khoản hợp lệ?"}
      S3["Hiển thị lỗi; giữ thông tin đã nhập"]
      S4["Gửi yêu cầu tạo tài khoản"]
      S5{"Backend tạo tài khoản thành công?"}
      S6["Lưu mã truy cập và mã làm mới"]
      S7["Đóng Đăng ký; mở Dự báo và xóa màn hình xác thực"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> U2
    U2 --> S2
    S2 -- Không --> S3
    S2 -- Có --> S4
    S4 --> S5
    S5 -- Không / lỗi kết nối --> S3
    S3 --> U3
    U3 --> U2
    S5 -- Có --> S6
    S6 --> S7
    S7 --> UZ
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
:Chọn Đăng ký ngay từ Đăng\nnhập;
|Hệ thống|
:Mở biểu mẫu Đăng ký trên\napp;
|Hệ thống|
repeat
|Người dùng|
:Nhập thông tin, đồng ý\nđiều khoản và chọn Đăng\nký;
|Hệ thống|
if (Dữ liệu và đồng ý điều\nkhoản hợp lệ?) then (Có)
|Hệ thống|
:Gửi yêu cầu tạo tài khoản;
|Hệ thống|
if (Backend tạo tài khoản\nthành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không / lỗi kết nối)
|Hệ thống|
:Hiển thị lỗi, giữ thông\ntin đã nhập;
|Người dùng|
:Sửa thông tin hoặc thử\nlại;
endif
else (Không)
|Hệ thống|
:Hiển thị lỗi, giữ thông\ntin đã nhập;
|Người dùng|
:Sửa thông tin hoặc thử\nlại;
endif
|Hệ thống|
repeat while (Dữ liệu chưa hợp lệ hoặc\nbackend chưa tạo được tài khoản?) is (Có) not (Không)
|Hệ thống|
:Lưu mã truy cập và mã làm\nmới;
|Hệ thống|
:Đóng Đăng ký, mở Dự báo\nvà xóa màn hình xác thực;
|Người dùng|
stop
@enduml
```

**Hình 7b: Biểu đồ hoạt động đăng ký tài khoản trên ứng dụng di động**

Người dùng mở Đăng ký từ màn hình Đăng nhập, nhập thông tin và đồng ý điều khoản. App kiểm tra dữ liệu trước khi gửi; khi thành công, app lưu phiên và mở Dự báo, còn lỗi được hiển thị để sửa hoặc thử lại.

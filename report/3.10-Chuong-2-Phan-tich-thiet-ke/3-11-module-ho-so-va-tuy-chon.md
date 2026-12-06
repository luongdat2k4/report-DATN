### 3.11. Module quản lý hồ sơ và tùy chọn cá nhân

Luồng cập nhật tài khoản trên web được mô tả tại Hình 17a; các nhánh hồ sơ, mật khẩu và tự lưu tùy chọn trên app được mô tả tại Hình 17b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Tài khoản trên website"]
      U2{"Chọn phần chức năng?"}
      U3["Sửa hồ sơ hoặc tùy chọn; chọn Lưu"]
      U4["Nhập thông tin đổi hoặc đặt mật khẩu"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị tài khoản và các phần chức năng"]
      S2{"Dữ liệu hợp lệ và lưu thành công?"}
      S3["Thông báo lỗi; giữ thông tin đã lưu"]
      S4["Hiển thị hồ sơ mới hoặc áp dụng tùy chọn"]
      S5["Kiểm tra mật khẩu hiện tại nếu đã có; kiểm tra mật khẩu mới"]
      S6{"Đổi hoặc đặt mật khẩu thành công?"}
      S7["Cập nhật cặp mã phiên; thông báo thành công"]
      S8["Hiển thị lịch sử của tài khoản hiện tại"]
      S9["Báo lỗi mật khẩu; giữ biểu mẫu để sửa"]
    end
    U0 --> U1 --> S1 --> U2
    U2 -- Hồ sơ / tùy chọn --> U3 --> S2
    S2 -- Không --> S3 --> U3
    S2 -- Có --> S4 --> U2
    U2 -- Mật khẩu --> U4 --> S5 --> S6
    S6 -- Không --> S9 --> U4
    S6 -- Có --> S7 --> U2
    U2 -- Lịch sử --> S8 --> U2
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
:Mở Tài khoản trên website;
|Hệ thống|
:Hiển thị tài khoản và các\nphần chức năng;
|Người dùng|
repeat
|Người dùng|
if (Chọn phần chức năng?) then (Hồ sơ / tùy chọn)
|Hệ thống|
repeat
|Người dùng|
:Sửa hồ sơ hoặc tùy chọn,\nchọn Lưu;
|Hệ thống|
if (Dữ liệu hợp lệ và lưu\nthành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Thông báo lỗi, giữ thông\ntin đã lưu;
endif
|Hệ thống|
repeat while (Dữ liệu chưa hợp lệ\nhoặc lưu chưa thành công?) is (Có) not (Không)
|Hệ thống|
:Hiển thị hồ sơ mới hoặc\náp dụng tùy chọn;
elseif (Chọn phần chức năng\nPhương án: Mật khẩu?) then (Mật khẩu)
|Hệ thống|
repeat
|Người dùng|
:Nhập thông tin đổi hoặc\nđặt mật khẩu;
|Hệ thống|
:Kiểm tra mật khẩu hiện\ntại nếu đã có, kiểm tra\nmật khẩu mới;
|Hệ thống|
if (Đổi hoặc đặt mật khẩu\nthành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Báo lỗi mật khẩu, giữ\nbiểu mẫu để sửa;
endif
|Hệ thống|
repeat while (Đổi hoặc đặt mật khẩu\nchưa thành công?) is (Có) not (Không)
|Hệ thống|
:Cập nhật cặp mã phiên,\nthông báo thành công;
elseif (Chọn phần chức năng\nPhương án: Lịch sử?) then (Lịch sử)
|Hệ thống|
:Hiển thị lịch sử của tài\nkhoản hiện tại;
else (Kết thúc)
stop
endif
|Người dùng|
repeat while (Chưa chọn Kết thúc?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 17a: Biểu đồ hoạt động module quản lý hồ sơ và tùy chọn cá nhân trên web**

Người dùng đã đăng nhập chọn cập nhật hồ sơ, tùy chọn, mật khẩu hoặc xem lịch sử cá nhân. Các thay đổi chỉ có hiệu lực khi lưu thành công; đổi hoặc đặt mật khẩu còn cập nhật cặp mã phiên trên website.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Tài khoản"]
      U2{"Chọn phần chức năng?"}
      U3["Sửa hồ sơ hoặc nhập thông tin đổi / đặt mật khẩu"]
      U4["Chọn đơn vị nhiệt độ, gió hoặc ngôn ngữ"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Tải và hiển thị tài khoản"]
      S2{"Thông tin gửi lưu hợp lệ?"}
      S3["Hiển thị lỗi; giữ màn hình chỉnh sửa"]
      S4["Gửi cập nhật hồ sơ hoặc mật khẩu"]
      S5{"Cập nhật thành công?"}
      S6{"Thao tác đổi / đặt mật khẩu?"}
      S7["Lưu cặp mã truy cập và làm mới vừa được cấp"]
      S8["Trả hồ sơ mới về màn hình Tài khoản"]
      S9["Quay lại Tài khoản"]
      S10["Tự lưu tùy chọn theo tài khoản trên thiết bị"]
      S11{"Lưu cục bộ thành công?"}
      S12["Áp dụng đơn vị và ngôn ngữ mới"]
      S13["Báo lỗi; giữ tùy chọn trước khi lưu"]
      S14["Mở lịch sử hoạt động cá nhân"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> U2
    U2 -- Hồ sơ / mật khẩu --> U3
    U3 --> S2
    S2 -- Không --> S3
    S3 --> U3
    S2 -- Có --> S4
    S4 --> S5
    S5 -- Không --> S3
    S5 -- Có --> S6
    S6 -- Có --> S7
    S7 --> S9
    S6 -- Không --> S8
    S8 --> S9
    S9 --> U2
    U2 -- Tùy chọn --> U4
    U4 --> S10
    S10 --> S11
    S11 -- Có --> S12
    S11 -- Không --> S13
    S12 --> U2
    S13 --> U4
    U2 -- Lịch sử --> S14
    S14 --> U2
    U2 -- Quay lại --> UZ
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
:Tải và hiển thị tài khoản;
|Người dùng|
repeat
|Người dùng|
if (Chọn phần chức năng?) then (Hồ sơ / mật khẩu)
|Hệ thống|
repeat
|Người dùng|
:Sửa hồ sơ hoặc nhập thông\ntin đổi / đặt mật khẩu;
|Hệ thống|
if (Thông tin gửi lưu hợp lệ?) then (Có)
|Hệ thống|
:Gửi cập nhật hồ sơ hoặc\nmật khẩu;
|Hệ thống|
if (Cập nhật thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Hiển thị lỗi, giữ màn\nhình chỉnh sửa;
endif
else (Không)
|Hệ thống|
:Hiển thị lỗi, giữ màn\nhình chỉnh sửa;
endif
|Hệ thống|
repeat while (Thông tin chưa hợp lệ\nhoặc cập nhật chưa thành công?) is (Có) not (Không)
|Hệ thống|
if (Thao tác đổi / đặt mật\nkhẩu?) then (Có)
|Hệ thống|
:Lưu cặp mã truy cập và\nlàm mới vừa được cấp;
else (Không)
|Hệ thống|
:Trả hồ sơ mới về màn hình\nTài khoản;
endif
|Hệ thống|
:Quay lại Tài khoản;
elseif (Chọn phần chức năng\nPhương án: Tùy chọn?) then (Tùy chọn)
|Hệ thống|
repeat
|Người dùng|
:Chọn đơn vị nhiệt độ, gió\nhoặc ngôn ngữ;
|Hệ thống|
:Tự lưu tùy chọn theo tài\nkhoản trên thiết bị;
|Hệ thống|
if (Lưu cục bộ thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Báo lỗi, giữ tùy chọn\ntrước khi lưu;
endif
|Hệ thống|
repeat while (Lưu tùy chọn cục bộ\nchưa thành công?) is (Có) not (Không)
|Hệ thống|
:Áp dụng đơn vị và ngôn\nngữ mới;
elseif (Chọn phần chức năng\nPhương án: Lịch sử?) then (Lịch sử)
|Hệ thống|
:Mở lịch sử hoạt động cá\nnhân;
else (Quay lại)
stop
endif
|Người dùng|
repeat while (Chưa chọn Quay lại?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 17b: Biểu đồ hoạt động quản lý hồ sơ và tùy chọn cá nhân trên ứng dụng di động**

App gửi cập nhật hồ sơ và mật khẩu tới backend; đổi hoặc đặt mật khẩu còn cập nhật cặp mã phiên. Tùy chọn đơn vị đo và ngôn ngữ được tự lưu theo tài khoản trên thiết bị, còn lịch sử chỉ hiển thị hoạt động cá nhân.

### 3.12. Module quản lý thông báo

Luồng thông báo trên web được mô tả tại Hình 18a; luồng danh sách và cài đặt thông báo trên app được mô tả tại Hình 18b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Thông báo trên website"]
      U2{"Chọn thao tác?"}
      U3["Lọc danh sách"]
      U4["Mở một thông báo"]
      U5["Chọn đọc tất cả hoặc ẩn một thông báo"]
      U6["Chỉnh cài đặt và chọn Lưu"]
      U7["Mở Thông báo hệ thống; nhập nội dung và gửi"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị danh sách và số chưa đọc"]
      S2["Hiển thị nội dung; cập nhật đã đọc"]
      S3{"Cập nhật thông báo thành công?"}
      S4["Thông báo lỗi thao tác"]
      S5{"Cài đặt hợp lệ và lưu thành công?"}
      S6["Báo lỗi; giữ cài đặt cũ"]
      S7["Áp dụng cài đặt; thông báo đã lưu"]
      S8{"Có vai trò quản trị?"}
      S9["Từ chối thao tác gửi thông báo"]
      S10{"Thông báo hợp lệ và gửi thành công?"}
      S11["Hiển thị thông báo trong danh sách đã gửi"]
    end
    U0 --> U1 --> S1 --> U2
    U2 -- Lọc --> U3 --> S1
    U2 -- Xem nội dung --> U4 --> S2 --> U2
    U2 -- Đọc tất cả / ẩn --> U5 --> S3
    S3 -- Có --> S1
    S3 -- Không --> S4 --> U2
    U2 -- Cài đặt --> U6 --> S5
    S5 -- Không --> S6 --> U6
    S5 -- Có --> S7 --> U2
    U2 -- Gửi thông báo hệ thống --> S8
    S8 -- Không --> S9 --> U2
    S8 -- Có --> U7 --> S10
    S10 -- Không --> S4
    S10 -- Có --> S11 --> U2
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
:Mở Thông báo trên website;
|Hệ thống|
:Hiển thị danh sách và số\nchưa đọc;
|Người dùng|
repeat
|Người dùng|
if (Chọn thao tác?) then (Lọc)
|Người dùng|
:Lọc danh sách;
|Hệ thống|
:Hiển thị danh sách và số\nchưa đọc;
elseif (Chọn thao tác\nPhương án: Xem nội dung?) then (Xem nội dung)
|Người dùng|
:Mở một thông báo;
|Hệ thống|
:Hiển thị nội dung, cập\nnhật đã đọc;
elseif (Chọn thao tác\nPhương án: Đọc tất cả / ẩn?) then (Đọc tất cả / ẩn)
|Người dùng|
:Chọn đọc tất cả hoặc ẩn\nmột thông báo;
|Hệ thống|
if (Cập nhật thông báo thành\ncông?) then (Có)
|Hệ thống|
:Hiển thị danh sách và số\nchưa đọc;
else (Không)
|Hệ thống|
:Thông báo lỗi thao tác;
endif
elseif (Chọn thao tác\nPhương án: Cài đặt?) then (Cài đặt)
|Hệ thống|
repeat
|Người dùng|
:Chỉnh cài đặt và chọn Lưu;
|Hệ thống|
if (Cài đặt hợp lệ và lưu\nthành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Báo lỗi, giữ cài đặt cũ;
endif
|Hệ thống|
repeat while (Cài đặt chưa hợp lệ\nhoặc lưu chưa thành công?) is (Có) not (Không)
|Hệ thống|
:Áp dụng cài đặt, thông\nbáo đã lưu;
elseif (Chọn thao tác\nPhương án: Gửi thông báo hệ thống?) then (Gửi thông báo hệ thống)
|Hệ thống|
if (Có vai trò quản trị?) then (Có)
|Người dùng|
:Mở Thông báo hệ thống,\nnhập nội dung và gửi;
|Hệ thống|
if (Thông báo hợp lệ và gửi\nthành công?) then (Có)
|Hệ thống|
:Hiển thị thông báo trong\ndanh sách đã gửi;
else (Không)
|Hệ thống|
:Thông báo lỗi thao tác;
endif
else (Không)
|Hệ thống|
:Từ chối thao tác gửi\nthông báo;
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

**Hình 18a: Biểu đồ hoạt động module quản lý thông báo trên web**

Người dùng đã đăng nhập chọn xem, lọc, cập nhật trạng thái hoặc cài đặt thông báo độc lập. Nhánh gửi thông báo hệ thống chỉ dành cho người dùng có vai trò quản trị và hiển thị kết quả trong danh sách đã gửi.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Tài khoản và chọn biểu tượng chuông"]
      U2{"Chọn thao tác với thông báo?"}
      U3["Lọc trạng thái / loại, làm mới hoặc tải thêm"]
      U4["Chạm một thông báo"]
      U5["Chọn Đọc tất cả hoặc xóa một thông báo"]
      U6["Mở cài đặt; chỉnh lựa chọn và chọn Lưu"]
      U7["Chọn Thử lại"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Tải danh sách, tổng số và số chưa đọc"]
      S2{"Tải thành công?"}
      S3["Hiển thị lỗi và thao tác thử lại"]
      S4["Hiển thị danh sách hoặc trạng thái trống"]
      S5["Nếu chưa đọc, yêu cầu đánh dấu; mở hộp thoại nội dung"]
      S6["Gửi cập nhật danh sách cá nhân"]
      S7{"Cập nhật thành công?"}
      S8["Hiển thị lỗi thao tác"]
      S9{"Cài đặt và giờ yên lặng hợp lệ?"}
      S10["Báo lỗi; giữ màn hình cài đặt"]
      S11["Gửi yêu cầu lưu cài đặt"]
      S12{"Lưu thành công?"}
      S13["Thông báo đã lưu và quay lại"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> S2
    S2 -- Không --> S3
    S3 --> U7
    U7 --> S1
    S2 -- Có --> S4
    S4 --> U2
    U2 -- Lọc / tải --> U3
    U3 --> S1
    U2 -- Xem nội dung --> U4
    U4 --> S5
    S5 --> U2
    U2 -- Đổi trạng thái / xóa --> U5
    U5 --> S6
    S6 --> S7
    S7 -- Có --> S1
    S7 -- Không --> S8
    S8 --> U2
    U2 -- Cài đặt --> U6
    U6 --> S9
    S9 -- Không --> S10
    S10 --> U6
    S9 -- Có --> S11
    S11 --> S12
    S12 -- Không --> S10
    S12 -- Có --> S13
    S13 --> U2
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
:Mở Tài khoản và chọn biểu\ntượng chuông;
|Hệ thống|
repeat
|Hệ thống|
repeat
|Hệ thống|
:Tải danh sách, tổng số và\nsố chưa đọc;
|Hệ thống|
if (Tải thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Hiển thị lỗi và thao tác\nthử lại;
|Người dùng|
:Chọn Thử lại;
endif
|Hệ thống|
repeat while (Tải danh sách thông báo\nchưa thành công?) is (Có) not (Không)
|Hệ thống|
:Hiển thị danh sách hoặc\ntrạng thái trống;
|Hệ thống|
repeat
|Người dùng|
if (Chọn thao tác với thông\nbáo?) then (Lọc / tải)
|Người dùng|
:Lọc trạng thái / loại,\nlàm mới hoặc tải thêm;
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
elseif (Chọn thao tác với thông\nbáo\nPhương án: Xem nội dung?) then (Xem nội dung)
|Người dùng|
:Chạm một thông báo;
|Hệ thống|
:Nếu chưa đọc, yêu cầu\nđánh dấu, mở hộp thoại\nnội dung;
elseif (Chọn thao tác với thông\nbáo\nPhương án: Đổi trạng thái / xóa?) then (Đổi trạng thái / xóa)
|Người dùng|
:Chọn Đọc tất cả hoặc xóa\nmột thông báo;
|Hệ thống|
:Gửi cập nhật danh sách cá\nnhân;
|Hệ thống|
if (Cập nhật thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Hiển thị lỗi thao tác;
endif
elseif (Chọn thao tác với thông\nbáo\nPhương án: Cài đặt?) then (Cài đặt)
|Hệ thống|
repeat
|Người dùng|
:Mở cài đặt, chỉnh lựa\nchọn và chọn Lưu;
|Hệ thống|
if (Cài đặt và giờ yên lặng\nhợp lệ?) then (Có)
|Hệ thống|
:Gửi yêu cầu lưu cài đặt;
|Hệ thống|
if (Lưu thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Báo lỗi, giữ màn hình cài\nđặt;
endif
else (Không)
|Hệ thống|
:Báo lỗi, giữ màn hình cài\nđặt;
endif
|Hệ thống|
repeat while (Cài đặt chưa hợp lệ\nhoặc lưu chưa thành công?) is (Có) not (Không)
|Hệ thống|
:Thông báo đã lưu và quay\nlại;
else (Quay lại)
stop
endif
|Hệ thống|
repeat while (Chưa cần tải lại\ndanh sách thông báo?) is (Có) not (Không)
|Hệ thống|
repeat while (Người dùng vừa lọc, tải thêm\nhoặc cập nhật danh sách thành công?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 18b: Biểu đồ hoạt động quản lý thông báo trên ứng dụng di động**

Người dùng xem, lọc, đánh dấu đã đọc, xóa khỏi danh sách cá nhân hoặc lưu cài đặt thông báo. Biểu đồ app thể hiện danh sách và cài đặt, chưa bao gồm tích hợp FCM hoặc gửi thông báo hệ thống.

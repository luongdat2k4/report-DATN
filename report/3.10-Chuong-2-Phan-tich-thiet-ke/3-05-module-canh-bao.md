### 3.5. Module xem cảnh báo thời tiết và quản lý địa điểm yêu thích

Luồng cảnh báo và lưu địa điểm trên web được mô tả tại Hình 11a; luồng xem cảnh báo và chỉnh giờ đi làm trên app được mô tả tại Hình 11b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở phần Cảnh báo trên website"]
      U2{"Chọn thao tác?"}
      U3["Chọn tỉnh để xem chi tiết"]
      U4["Chọn lưu địa điểm hoặc khung giờ"]
      U5["Đăng nhập hoặc sửa thông tin"]
      U6["Nhập khung giờ chỉ cho lần tra cứu"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị cảnh báo hoặc trạng thái trống"]
      S2["Hiển thị chi tiết cảnh báo và mưa giờ đi làm"]
      S3{"Đã đăng nhập và dữ liệu lưu hợp lệ?"}
      S4["Mời đăng nhập hoặc báo lỗi dữ liệu"]
      S5["Lưu lựa chọn theo tài khoản; cập nhật danh sách"]
      S6["Cập nhật kết luận; không lưu vào tài khoản"]
    end
    U0 --> U1 --> S1 --> U2
    U2 -- Xem chi tiết --> U3 --> S2 --> U2
    U2 -- Lưu lựa chọn --> U4 --> S3
    S3 -- Không --> S4 --> U5 --> U4
    S3 -- Có --> S5 --> U2
    U2 -- Tra cứu khung giờ tạm thời --> U6 --> S6 --> U2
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
:Mở phần Cảnh báo trên\nwebsite;
|Hệ thống|
:Hiển thị cảnh báo hoặc\ntrạng thái trống;
|Người dùng|
repeat
|Người dùng|
if (Chọn thao tác?) then (Xem chi tiết)
|Người dùng|
:Chọn tỉnh để xem chi tiết;
|Hệ thống|
:Hiển thị chi tiết cảnh\nbáo và mưa giờ đi làm;
elseif (Chọn thao tác\nPhương án: Lưu lựa chọn?) then (Lưu lựa chọn)
|Hệ thống|
repeat
|Người dùng|
:Chọn lưu địa điểm hoặc\nkhung giờ;
|Hệ thống|
if (Đã đăng nhập và dữ liệu\nlưu hợp lệ?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Mời đăng nhập hoặc báo\nlỗi dữ liệu;
|Người dùng|
:Đăng nhập hoặc sửa thông\ntin;
endif
|Hệ thống|
repeat while (Chưa đăng nhập hoặc\ndữ liệu lưu chưa hợp lệ?) is (Có) not (Không)
|Hệ thống|
:Lưu lựa chọn theo tài\nkhoản, cập nhật danh sách;
elseif (Chọn thao tác\nPhương án: Tra cứu khung giờ tạm\nthời?) then (Tra cứu khung giờ tạm\nthời)
|Người dùng|
:Nhập khung giờ chỉ cho\nlần tra cứu;
|Hệ thống|
:Cập nhật kết luận, không\nlưu vào tài khoản;
else (Kết thúc xem)
stop
endif
|Người dùng|
repeat while (Chưa chọn Kết thúc xem?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 11a: Biểu đồ hoạt động module xem cảnh báo thời tiết và quản lý địa điểm yêu thích trên web**

Người dùng có thể chỉ xem cảnh báo rồi kết thúc. Lưu địa điểm hoặc khung giờ là thao tác riêng, yêu cầu đăng nhập và dữ liệu hợp lệ; khung giờ tra cứu tạm thời không được lưu vào tài khoản.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1{"Chọn thao tác trên app?"}
      U2["Mở Cảnh báo trên Bản đồ"]
      U3["Lọc hôm nay / nguy hiểm; mở rộng nhóm tỉnh"]
      U4["Chọn khu vực rồi mở Mưa giờ đi làm"]
      U5["Mở Tài khoản → Giờ đi làm / tan làm"]
      U6["Thêm, xóa hoặc chỉnh khung giờ; chọn Lưu"]
      U7["Chọn Thử lại"]
      UZ(((Kết thúc)))
      U8["Chọn Thử lại kết luận mưa"]
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Tải danh sách cảnh báo"]
      S2{"Tải thành công?"}
      S3["Hiển thị lỗi và thao tác thử lại"]
      S4["Hiển thị nhóm tỉnh có cảnh báo hoặc trạng thái trống"]
      S5["Cập nhật bộ lọc, ký hiệu và chi tiết cảnh báo"]
      S6["Đọc khung giờ đã lưu; khởi tạo mặc định nếu rỗng"]
      S7{"Có 1–3 khung và giờ bắt đầu trước kết thúc?"}
      S8["Báo lỗi; giữ màn hình chỉnh sửa"]
      S9["Gửi yêu cầu lưu khung giờ theo tài khoản"]
      S10{"Lưu thành công?"}
      S11["Thông báo đã lưu và quay lại"]
      S12["Tải kết luận mưa giờ đi làm của tỉnh"]
      S13{"Có phản hồi thành công?"}
      S14["Hiển thị kết luận theo khung giờ hoặc trạng thái trống"]
      S15["Hiển thị lỗi và nút thử lại"]
    end
    U0 --> U1
    U1 -- Xem cảnh báo --> U2
    U1 -- Mưa giờ đi làm --> U4
    U2 --> S1
    S1 --> S2
    S2 -- Không --> S3
    S3 --> U7
    U7 --> S1
    S2 -- Có --> S4
    S4 --> U3
    U3 --> S5
    S5 --> UZ
    U1 -- Chỉnh giờ --> U5
    U5 --> S6
    S6 --> U6
    U6 --> S7
    S7 -- Không --> S8
    S8 --> U6
    S7 -- Có --> S9
    S9 --> S10
    S10 -- Không --> S8
    S10 -- Có --> S11
    S11 --> UZ
    U4 --> S12
    S12 --> S13
    S13 -- Có --> S14
    S14 --> UZ
    S13 -- Không --> S15
    S15 --> U8
    U8 --> S12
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
if (Chọn thao tác trên app?) then (Xem cảnh báo)
|Người dùng|
:Mở Cảnh báo trên Bản đồ;
|Hệ thống|
repeat
|Hệ thống|
:Tải danh sách cảnh báo;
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
repeat while (Chưa tải được danh sách\ncảnh báo?) is (Có) not (Không)
|Hệ thống|
:Hiển thị nhóm tỉnh có\ncảnh báo hoặc trạng thái\ntrống;
|Người dùng|
:Lọc hôm nay / nguy hiểm,\nmở rộng nhóm tỉnh;
|Hệ thống|
:Cập nhật bộ lọc, ký hiệu\nvà chi tiết cảnh báo;
elseif (Chọn thao tác trên app\nPhương án: Mưa giờ đi làm?) then (Mưa giờ đi làm)
|Người dùng|
:Chọn khu vực rồi mở Mưa\ngiờ đi làm;
|Hệ thống|
repeat
|Hệ thống|
:Tải kết luận mưa giờ đi\nlàm của tỉnh;
|Hệ thống|
if (Có phản hồi thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Hiển thị lỗi và nút thử\nlại;
|Người dùng|
:Chọn Thử lại kết luận mưa;
endif
|Hệ thống|
repeat while (Chưa nhận được kết luận\nmưa giờ đi làm thành công?) is (Có) not (Không)
|Hệ thống|
:Hiển thị kết luận theo\nkhung giờ hoặc trạng thái\ntrống;
else (Chỉnh giờ)
|Người dùng|
:Mở Tài khoản → Giờ đi làm\n/ tan làm;
|Hệ thống|
:Đọc khung giờ đã lưu,\nkhởi tạo mặc định nếu\nrỗng;
|Hệ thống|
repeat
|Người dùng|
:Thêm, xóa hoặc chỉnh\nkhung giờ, chọn Lưu;
|Hệ thống|
if (Có 1–3 khung và giờ bắt\nđầu trước kết thúc?) then (Có)
|Hệ thống|
:Gửi yêu cầu lưu khung giờ\ntheo tài khoản;
|Hệ thống|
if (Lưu thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Báo lỗi, giữ màn hình\nchỉnh sửa;
endif
else (Không)
|Hệ thống|
:Báo lỗi, giữ màn hình\nchỉnh sửa;
endif
|Hệ thống|
repeat while (Khung giờ chưa hợp lệ\nhoặc lưu chưa thành công?) is (Có) not (Không)
|Hệ thống|
:Thông báo đã lưu và quay\nlại;
endif
|Người dùng|
stop
@enduml
```

**Hình 11b: Biểu đồ hoạt động xem cảnh báo và quản lý giờ đi làm trên ứng dụng di động**

Người dùng xem cảnh báo và kết luận mưa từ bản đồ, hoặc chỉnh khung giờ tại Tài khoản. App kiểm tra khung giờ trước khi lưu; lỗi tải hoặc lưu được hiển thị để thử lại.

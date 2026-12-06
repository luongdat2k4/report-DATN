### 3.8. Module tra cứu và xuất dữ liệu khí tượng

Luồng tra cứu và tải tệp trên web được mô tả tại Hình 14a; luồng Dữ liệu & AI và chia sẻ tệp trên app được mô tả tại Hình 14b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở phần tra cứu dữ liệu trên website"]
      U2["Đặt bộ lọc và chọn Áp dụng"]
      U3{"Chọn thao tác tiếp theo?"}
      U4["Chọn Xuất Excel"]
      U5{"Tiếp tục theo dõi tác vụ?"}
      U6["Chọn Tải xuống"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1{"Bộ lọc hợp lệ?"}
      S2["Yêu cầu sửa bộ lọc"]
      S3["Hiển thị bảng số liệu hoặc trạng thái trống"]
      S4["Gửi yêu cầu tạo tệp"]
      S5{"Yêu cầu được tiếp nhận?"}
      S6["Báo lỗi hoặc hàng đợi đầy; không ghi nhận đã tiếp nhận"]
      S7["Tải trạng thái tác vụ xuất"]
      S8{"Trạng thái tác vụ?"}
      S9["Hiển thị đang chờ hoặc đang xử lý"]
      S10["Hiển thị lý do tạo tệp thất bại"]
      S11{"Tệp còn hiệu lực và được phép tải?"}
      S12["Thông báo hết hạn, mất tệp hoặc không đủ quyền"]
      S13["Hiển thị tệp sẵn sàng; ghi rõ nếu dữ liệu bị cắt bớt"]
      S14["Trình duyệt tải tệp Excel về máy"]
    end
    U0 --> U1 --> U2 --> S1
    S1 -- Không --> S2 --> U2
    S1 -- Có --> S3 --> U3
    U3 -- Đổi bộ lọc --> U2
    U3 -- Kết thúc tra cứu --> UZ
    U3 -- Xuất dữ liệu --> U4 --> S4 --> S5
    S5 -- Không --> S6 --> U3
    S5 -- Có --> S7 --> S8
    S8 -- Chờ / đang xử lý --> S9 --> U5
    U5 -- Có --> S7
    U5 -- Không --> UZ
    S8 -- Thất bại --> S10 --> U3
    S8 -- Hoàn tất --> S11
    S11 -- Không --> S12 --> U3
    S11 -- Có --> S13 --> U6 --> S14 --> U3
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
:Mở phần tra cứu dữ liệu\ntrên website;
|Người dùng|
:Đặt bộ lọc và chọn Áp\ndụng;
|Hệ thống|
repeat
|Hệ thống|
if (Bộ lọc hợp lệ?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Yêu cầu sửa bộ lọc;
|Người dùng|
:Đặt bộ lọc và chọn Áp\ndụng;
endif
|Hệ thống|
repeat while (Bộ lọc chưa hợp lệ?) is (Có) not (Không)
|Hệ thống|
:Hiển thị bảng số liệu\nhoặc trạng thái trống;
|Người dùng|
repeat
|Người dùng|
if (Chọn thao tác tiếp theo?) then (Đổi bộ lọc)
|Hệ thống|
repeat
|Người dùng|
:Đặt bộ lọc và chọn Áp\ndụng;
|Hệ thống|
if (Bộ lọc hợp lệ?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Yêu cầu sửa bộ lọc;
endif
|Hệ thống|
repeat while (Bộ lọc chưa hợp lệ?) is (Có) not (Không)
|Hệ thống|
:Hiển thị bảng số liệu\nhoặc trạng thái trống;
elseif (Chọn thao tác tiếp theo\nPhương án: Xuất dữ liệu?) then (Xuất dữ liệu)
|Người dùng|
:Chọn Xuất Excel;
|Hệ thống|
:Gửi yêu cầu tạo tệp;
|Hệ thống|
if (Yêu cầu được tiếp nhận?) then (Có)
|Hệ thống|
repeat
|Hệ thống|
:Tải trạng thái tác vụ\nxuất;
|Hệ thống|
if (Trạng thái tác vụ?) then (Chờ / đang xử lý)
|Hệ thống|
:Hiển thị đang chờ hoặc\nđang xử lý;
|Người dùng|
if (Người dùng ngừng\ntheo dõi tác vụ?) then (Ngừng theo dõi)
stop
endif
elseif (Trạng thái tác vụ\nPhương án: Thất bại?) then (Thất bại)
|Hệ thống|
:Hiển thị lý do tạo tệp\nthất bại;
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Hoàn tất)
|Hệ thống|
if (Tệp còn hiệu lực và được\nphép tải?) then (Có)
|Hệ thống|
:Hiển thị tệp sẵn sàng,\nghi rõ nếu dữ liệu bị cắt\nbớt;
|Người dùng|
:Chọn Tải xuống;
|Hệ thống|
:Trình duyệt tải tệp Excel\nvề máy;
else (Không)
|Hệ thống|
:Thông báo hết hạn, mất\ntệp hoặc không đủ quyền;
endif
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
endif
|Hệ thống|
repeat while (Tác vụ đang chờ\nhoặc đang xử lý?) is (Có) not (Không)
else (Không)
|Hệ thống|
:Báo lỗi hoặc hàng đợi\nđầy, không ghi nhận đã\ntiếp nhận;
endif
else (Kết thúc tra cứu)
stop
endif
|Người dùng|
repeat while (Chưa chọn kết thúc tra cứu?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 14a: Biểu đồ hoạt động module tra cứu và xuất dữ liệu khí tượng trên web**

Người dùng có vai trò nghiên cứu hoặc quản trị có thể chỉ tra cứu hoặc tạo yêu cầu xuất Excel. Tác vụ xuất có trạng thái chờ, đang xử lý, hoàn tất hoặc thất bại; tệp chỉ được tải khi còn hiệu lực và đúng quyền truy cập.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Chọn Dữ liệu trên thanh điều hướng dưới"]
      U2["Chọn Đầu vào / Thực đo và đặt bộ lọc"]
      U3{"Chọn thao tác sau tra cứu?"}
      U4["Chọn Xuất Excel"]
      U5["Chọn tải khi tệp sẵn sàng"]
      U6["Chọn nơi lưu / ứng dụng nhận tệp hoặc đóng bảng chia sẻ"]
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1{"Có quyền nghiên cứu hoặc quản trị?"}
      S2["Thông báo không có quyền truy cập"]
      S3["Tra cứu; hiển thị bản ghi, biểu đồ hoặc lỗi để chỉnh / thử lại"]
      S4["Gửi yêu cầu xuất theo bộ lọc"]
      S5{"Tạo yêu cầu thành công?"}
      S6["Hiển thị lỗi tạo yêu cầu"]
      S7["Chuyển sang Xuất file; tải danh sách công việc"]
      S8{"Trạng thái tệp?"}
      S9["Đợi và cập nhật lại trạng thái"]
      S10["Hiển thị lý do thất bại / hết hạn / chưa thể tải"]
      S11["Tải tệp Excel vào thư mục tạm"]
      S12{"Tải thành công?"}
      S13["Hiển thị lỗi và tải lại danh sách"]
      S14["Mở bảng chia sẻ của thiết bị"]
    end
    U0 --> U1
    U1 --> S1
    S1 -- Không --> S2
    S2 --> UZ
    S1 -- Có --> U2
    U2 --> S3
    S3 --> U3
    U3 -- Đổi bộ lọc / thử lại --> U2
    U3 -- Dừng tra cứu --> UZ
    U3 -- Xuất khi có bản ghi --> U4
    U4 --> S4
    S4 --> S5
    S5 -- Không --> S6
    S6 --> U3
    S5 -- Có --> S7
    S7 --> S8
    S8 -- Chờ / đang chạy --> S9
    S9 --> S7
    S8 -- Thất bại / không còn hiệu lực --> S10
    S10 --> UZ
    S8 -- Hoàn tất và còn hiệu lực --> U5
    U5 --> S11
    S11 --> S12
    S12 -- Không --> S13
    S13 --> S7
    S12 -- Có --> S14
    S14 --> U6
    U6 --> UZ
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
:Chọn Dữ liệu trên thanh\nđiều hướng dưới;
|Hệ thống|
if (Có quyền nghiên cứu hoặc\nquản trị?) then (Có)
|Người dùng|
:Chọn Đầu vào / Thực đo và\nđặt bộ lọc;
|Hệ thống|
:Tra cứu, hiển thị bản\nghi, biểu đồ hoặc lỗi để\nchỉnh / thử lại;
|Hệ thống|
repeat
|Người dùng|
if (Chọn thao tác sau tra\ncứu?) then (Đổi bộ lọc / thử lại)
|Người dùng|
:Chọn Đầu vào / Thực đo và\nđặt bộ lọc;
|Hệ thống|
:Tra cứu, hiển thị bản\nghi, biểu đồ hoặc lỗi để\nchỉnh / thử lại;
elseif (Chọn thao tác sau tra\ncứu\nPhương án: Xuất khi có bản ghi?) then (Xuất khi có bản ghi)
|Người dùng|
:Chọn Xuất Excel;
|Hệ thống|
:Gửi yêu cầu xuất theo bộ\nlọc;
|Hệ thống|
if (Tạo yêu cầu thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Hiển thị lỗi tạo yêu cầu;
endif
else (Dừng tra cứu)
stop
endif
|Hệ thống|
repeat while (Yêu cầu xuất chưa\nđược tạo thành công?) is (Có) not (Không)
|Hệ thống|
repeat
|Hệ thống|
repeat
|Hệ thống|
:Chuyển sang Xuất file,\ntải danh sách công việc;
|Hệ thống|
if (Trạng thái tệp?) then (Chờ / đang chạy)
|Hệ thống|
:Đợi và cập nhật lại trạng\nthái;
elseif (Trạng thái tệp\nPhương án: Thất bại / không còn hiệu\nlực?) then (Thất bại / không còn\nhiệu lực)
|Hệ thống|
:Hiển thị lý do thất bại /\nhết hạn / chưa thể tải;
stop
else (Hoàn tất và còn hiệu\nlực)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
endif
|Hệ thống|
repeat while (Tệp đang chờ\nhoặc đang tạo?) is (Có) not (Không)
|Người dùng|
:Chọn tải khi tệp sẵn sàng;
|Hệ thống|
:Tải tệp Excel vào thư mục\ntạm;
|Hệ thống|
if (Tải thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Hiển thị lỗi và tải lại\ndanh sách;
endif
|Hệ thống|
repeat while (Tải tệp chưa thành công?) is (Có) not (Không)
|Hệ thống|
:Mở bảng chia sẻ của thiết\nbị;
|Người dùng|
:Chọn nơi lưu / ứng dụng\nnhận tệp hoặc đóng bảng\nchia sẻ;
else (Không)
|Hệ thống|
:Thông báo không có quyền\ntruy cập;
endif
|Người dùng|
stop
@enduml
```

**Hình 14b: Biểu đồ hoạt động tra cứu và xuất dữ liệu khí tượng trên ứng dụng di động**

Người dùng có vai trò nghiên cứu hoặc quản trị tra cứu dữ liệu và theo dõi tác vụ xuất tại Xuất file. Khi tệp sẵn sàng, app tải Excel vào thư mục tạm và mở bảng chia sẻ để chọn nơi lưu hoặc ứng dụng nhận tệp.

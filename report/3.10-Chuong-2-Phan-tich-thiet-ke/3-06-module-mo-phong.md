### 3.6. Module tạo và chạy kịch bản mô phỏng thời tiết

Luồng lưu kịch bản rồi chạy trên web được mô tả tại Hình 12a; luồng khởi chạy trực tiếp từ bản đồ trên app được mô tả tại Hình 12b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Mô phỏng; tạo hoặc sửa kịch bản"]
      U2["Chọn vùng, thời gian và tham số"]
      U3["Xem dữ liệu nền; chọn Lưu"]
      U4{"Chạy mô phỏng ngay?"}
      U5["Chọn Chạy mô phỏng"]
      U6{"Thử lại hay chỉnh kịch bản?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S1["Hiển thị biểu mẫu và giới hạn"]
      S2{"Kịch bản hợp lệ?"}
      S3["Báo lỗi vùng hoặc tham số"]
      S4["Lưu kịch bản vào danh sách"]
      S5["Kiểm tra quyền, mô hình và tiếp nhận yêu cầu"]
      S6{"Yêu cầu chạy được tiếp nhận?"}
      S7["Thông báo chưa có mô hình hoặc hàng đợi đầy; giữ kịch bản"]
      S8["Hiển thị tiến độ; cập nhật trạng thái phiên"]
      S9{"Trạng thái phiên?"}
      S10["Lưu và hiển thị lý do phiên thất bại"]
      S11["Thông báo hoàn tất; cho mở kết quả"]
    end
    U0 --> U1 --> S1 --> U2 --> U3 --> S2
    S2 -- Không --> S3 --> U2
    S2 -- Có --> S4 --> U4
    U4 -- Không --> UZ
    U4 -- Có --> U5 --> S5 --> S6
    S6 -- Không --> S7 --> U6
    S6 -- Có --> S8 --> S9
    S9 -- Đang chờ / đang chạy --> S8
    S9 -- Thất bại --> S10 --> U6
    S9 -- Hoàn tất --> S11 --> UZ
    U6 -- Thử lại --> U5
    U6 -- Chỉnh kịch bản --> U2
    U6 -- Kết thúc --> UZ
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
:Mở Mô phỏng, tạo hoặc sửa\nkịch bản;
|Hệ thống|
:Hiển thị biểu mẫu và giới\nhạn;
|Người dùng|
repeat
|Hệ thống|
repeat
|Người dùng|
:Chọn vùng, thời gian và\ntham số;
|Người dùng|
:Xem dữ liệu nền, chọn Lưu;
|Hệ thống|
if (Kịch bản hợp lệ?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Báo lỗi vùng hoặc tham số;
endif
|Hệ thống|
repeat while (Kịch bản chưa hợp lệ?) is (Có) not (Không)
|Hệ thống|
:Lưu kịch bản vào danh\nsách;
|Người dùng|
if (Chạy mô phỏng ngay?) then (Không)
stop
endif
|Người dùng|
repeat
|Người dùng|
:Chọn Chạy mô phỏng;
|Hệ thống|
:Kiểm tra quyền, mô hình\nvà tiếp nhận yêu cầu;
|Hệ thống|
if (Yêu cầu chạy được tiếp\nnhận?) then (Có)
|Hệ thống|
repeat
|Hệ thống|
:Hiển thị tiến độ, cập\nnhật trạng thái phiên;
|Hệ thống|
repeat while (Phiên đang chờ\nhoặc đang chạy?) is (Có) not (Không)
|Hệ thống|
if (Trạng thái phiên?) then (Hoàn tất)
|Hệ thống|
:Thông báo hoàn tất, cho\nmở kết quả;
stop
else (Thất bại)
|Hệ thống|
:Lưu và hiển thị lý do\nphiên thất bại;
endif
else (Không)
|Hệ thống|
:Thông báo chưa có mô hình\nhoặc hàng đợi đầy, giữ\nkịch bản;
endif
|Người dùng|
repeat while (Sau lỗi, người dùng\nchọn Thử lại?) is (Thử lại) not (Chỉnh / kết thúc)
|Người dùng|
repeat while (Sau lỗi, người dùng\nchọn Chỉnh kịch bản?) is (Chỉnh kịch bản) not (Kết thúc)
|Người dùng|
stop
@enduml
```

**Hình 12a: Biểu đồ hoạt động module tạo và chạy kịch bản mô phỏng thời tiết trên web**

Người dùng có vai trò nghiên cứu hoặc quản trị lưu kịch bản trước khi chạy. Yêu cầu bị từ chối được phân biệt với phiên đã tiếp nhận nhưng thất bại; kịch bản đã lưu được giữ để sửa hoặc chạy lại. Mô phỏng qua trợ lý vẫn cần xác nhận thông số và mô hình sẵn sàng.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Chọn tỉnh / xã và mở bảng thông tin trên Bản đồ"]
      U2["Chọn Mô phỏng"]
      U3["Chạm chỉ số để chỉnh tham số"]
      U4{"Chọn thao tác với bản nháp?"}
      U5{"Thao tác khi đang chờ?"}
      U7{"Xử lý bản nháp chưa chạy được?"}
      U6{"Thử lại hay chỉnh tham số?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1{"Đủ quyền và khu vực có dữ liệu?"}
      S2["Không cung cấp thao tác mô phỏng khả dụng"]
      S3["Tạm dừng dự báo; lấy gốc chỉnh sửa và tải giới hạn"]
      S4{"Có điều chỉnh và mô hình sẵn sàng?"}
      S5["Giữ bản nháp; hiển thị lý do chưa chạy được"]
      S6["Tạo kịch bản tỉnh trong 24 giờ từ giờ hiện tại; yêu cầu chạy"]
      S7{"Yêu cầu được tiếp nhận?"}
      S8["Hiển thị tiến độ và định kỳ lấy trạng thái"]
      S9{"Trạng thái phiên?"}
      S10["Hiển thị lỗi"]
      S11["Tải kết quả; mở chế độ xem trên bản đồ"]
      S12["Dừng theo dõi và bỏ chế độ mô phỏng trên app"]
    end
    U0 --> U1
    U1 --> S1
    S1 -- Không --> S2
    S2 --> UZ
    S1 -- Có --> U2
    U2 --> S3
    S3 --> U3
    U3 --> U4
    U4 -- Hủy --> S12
    U4 -- Bắt đầu --> S4
    S4 -- Không --> S5
    S5 --> U7
    U7 -- Chỉnh tham số --> U3
    U7 -- Thử lại --> S4
    U7 -- Hủy --> S12
    S4 -- Có --> S6
    S6 --> S7
    S7 -- Không --> S10
    S7 -- Có --> S8
    S8 --> S9
    S9 -- Thất bại --> S10
    S9 -- Hoàn tất --> S11
    S9 -- Đang chờ / đang chạy / lỗi mạng tạm thời --> U5
    U5 -- Tiếp tục chờ --> S8
    U5 -- Dừng mô phỏng --> S12
    S10 --> U6
    S11 --> UZ
    S12 --> UZ
    U6 -- Thử lại --> S4
    U6 -- Chỉnh tham số --> U3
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
:Chọn tỉnh / xã và mở bảng\nthông tin trên Bản đồ;
|Hệ thống|
if (Đủ quyền và khu vực có dữ\nliệu?) then (Có)
|Người dùng|
:Chọn Mô phỏng;
|Hệ thống|
:Tạm dừng dự báo, lấy gốc\nchỉnh sửa và tải giới hạn;
|Người dùng|
repeat
|Người dùng|
:Chạm chỉ số để chỉnh tham\nsố;
|Người dùng|
if (Chọn thao tác với bản\nnháp?) then (Hủy)
|Hệ thống|
:Dừng theo dõi và bỏ chế\nđộ mô phỏng trên app;
stop
endif
|Người dùng|
repeat
|Hệ thống|
if (Có điều chỉnh và mô hình\nsẵn sàng?) then (Có)
|Hệ thống|
:Tạo kịch bản tỉnh trong\n24 giờ từ giờ hiện tại,\nyêu cầu chạy;
|Hệ thống|
if (Yêu cầu được tiếp nhận?) then (Có)
|Hệ thống|
repeat
|Hệ thống|
:Hiển thị tiến độ và định\nkỳ lấy trạng thái;
|Hệ thống|
if (Trạng thái phiên?) then (Hoàn tất)
|Hệ thống|
:Tải kết quả, mở chế độ\nxem trên bản đồ;
stop
elseif (Trạng thái phiên\nPhương án: Thất bại?) then (Thất bại)
|Hệ thống|
:Hiển thị lỗi;
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Đang chờ / đang chạy /\nlỗi mạng tạm thời)
|Người dùng|
if (Thao tác khi đang chờ?) then (Dừng mô phỏng)
|Hệ thống|
:Dừng theo dõi và bỏ chế\nđộ mô phỏng trên app;
stop
endif
endif
|Hệ thống|
repeat while (Phiên đang chờ, đang chạy\nhoặc gặp lỗi mạng tạm thời?) is (Có) not (Không)
|Người dùng|
else (Không)
|Hệ thống|
:Hiển thị lỗi;
endif
' U6: Thử lại quay về kiểm tra mô hình, chỉnh tham số quay về U3.
else (Không)
|Hệ thống|
:Giữ bản nháp, hiển thị lý\ndo chưa chạy được;
|Người dùng|
if (Xử lý bản nháp chưa chạy\nđược?) then (Hủy)
|Hệ thống|
:Dừng theo dõi và bỏ chế\nđộ mô phỏng trên app;
stop
endif
endif
|Người dùng|
repeat while (Sau lỗi, người dùng\nchọn Thử lại?) is (Thử lại) not (Chỉnh tham số)
|Người dùng|
repeat while (Sau lỗi, người dùng\nchọn Chỉnh tham số?) is (Chỉnh tham số) not (Không)
else (Không)
|Hệ thống|
:Không cung cấp thao tác\nmô phỏng khả dụng;
endif
|Người dùng|
stop
@enduml
```

**Hình 12b: Biểu đồ hoạt động tạo và chạy kịch bản mô phỏng thời tiết trên ứng dụng di động**

Người dùng có vai trò nghiên cứu hoặc quản trị chỉnh tham số trên bản đồ; app tạo kịch bản cho toàn tỉnh trong 24 giờ từ giờ hiện tại. Bản nháp chưa chạy được vẫn cho chỉnh hoặc thử lại. Dừng mô phỏng trên app chỉ dừng theo dõi và thoát chế độ hiển thị, không hủy tác vụ backend.

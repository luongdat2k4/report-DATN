### 3.7. Module xem kết quả và đánh giá sai số của mô phỏng

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Luồng xem lại phiên và yêu cầu đánh giá trên web được mô tả tại Hình 2.15; luồng xem kết quả ngay trên bản đồ app được mô tả tại Hình 2.16.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở danh sách phiên và chọn phiên<br/>mô phỏng"]
      N6["Chọn giờ hoặc tỉnh để xem chi tiết"]
      N7{"Yêu cầu đánh giá sai số?"}
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Kiểm tra quyền truy cập và trạng<br/>thái phiên"]
      N4{"Được phép xem kết quả hoàn tất?"}
      N5["Hiển thị bản đồ, bảng và dữ liệu<br/>nền"]
      N8{"Có quan trắc phù hợp?"}
      N9["Hiển thị độ đo sai số và mức độ<br/>phủ dữ liệu"]
      N10["Thông báo chưa thể đánh giá"]
      N12["Thông báo không thể xem hoặc trạng<br/>thái phiên"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 -- Có --> N5
    N5 --> N6
    N6 --> N7
    N7 -- Có --> N8
    N8 -- Có --> N9
    N8 -- Không --> N10
    N7 -- Không --> N1
    N4 -- Không --> N12
    N9 --> N1
    N10 --> N1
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
:Mở danh sách phiên và chọn phiên\nmô phỏng;
|Hệ thống|
:Kiểm tra quyền truy cập và trạng\nthái phiên;
|Hệ thống|
if (Được phép xem kết quả hoàn tất?) then (Có)
|Hệ thống|
:Hiển thị bản đồ, bảng và dữ liệu\nnền;
|Người dùng|
:Chọn giờ hoặc tỉnh để xem chi tiết;
|Người dùng|
if (Yêu cầu đánh giá sai số?) then (Có)
|Hệ thống|
if (Có quan trắc phù hợp?) then (Có)
|Hệ thống|
:Hiển thị độ đo sai số và mức độ\nphủ dữ liệu;
else (Không)
|Hệ thống|
:Thông báo chưa thể đánh giá;
endif
endif
else (Không)
|Hệ thống|
:Thông báo không thể xem hoặc trạng\nthái phiên;
endif
|Người dùng|
stop
@enduml
```

**Hình 2.15: Biểu đồ hoạt động module xem kết quả và đánh giá sai số của mô phỏng trên web**

Biểu đồ mô tả quy trình xem kết quả và đánh giá sai số mô phỏng trên website. Người dùng có vai trò nghiên cứu hoặc quản trị mở danh sách phiên và chọn phiên cần xem; hệ thống kiểm tra quyền truy cập cùng trạng thái phiên. Nếu được phép xem và phiên đã hoàn tất, website hiển thị bản đồ, bảng kết quả và dữ liệu nền để người dùng chọn giờ hoặc tỉnh xem chi tiết. Nếu không đáp ứng điều kiện, hệ thống thông báo không thể xem hoặc hiển thị trạng thái hiện tại của phiên. Khi người dùng yêu cầu đánh giá sai số, hệ thống kiểm tra dữ liệu quan trắc: nếu phù hợp thì hiển thị các độ đo và mức độ phủ dữ liệu, nếu chưa có thì thông báo chưa thể đánh giá. Người dùng vẫn có thể xem kết quả, lưu ghi chú hoặc xem đánh giá đã lưu.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N7["Chọn giờ, phát/dừng hoặc đổi lớp<br/>dữ liệu"]
      N9{"Tiếp tục xem?"}
      N11["Dừng mô phỏng để trở lại bản đồ<br/>thời tiết"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N2["Nhận trạng thái phiên hoàn tất"]
      N3["Lấy kết quả cho tỉnh mô phỏng"]
      N4{"Có kết quả?"}
      N5["Hiển thị kết quả trên bản đồ và<br/>đối chiếu dữ liệu nền"]
      N8["Cập nhật kết quả theo lựa chọn"]
      N12["Thông báo chưa có kết quả hoặc lỗi<br/>tải"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 -- Có --> N5
    N5 --> N7
    N7 --> N8
    N8 --> N9
    N9 -- Có --> N7
    N9 -- Không --> N11
    N4 -- Không --> N12
    N11 --> N1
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
|Hệ thống|
:Nhận trạng thái phiên hoàn tất;
|Hệ thống|
:Lấy kết quả cho tỉnh mô phỏng;
|Hệ thống|
if (Có kết quả?) then (Có)
|Hệ thống|
:Hiển thị kết quả trên bản đồ và\nđối chiếu dữ liệu nền;
|Người dùng|
repeat
|Người dùng|
:Chọn giờ, phát/dừng hoặc đổi lớp\ndữ liệu;
|Hệ thống|
:Cập nhật kết quả theo lựa chọn;
|Người dùng|
repeat while (Tiếp tục xem?) is (Có) not (Không)
|Người dùng|
:Dừng mô phỏng để trở lại bản đồ\nthời tiết;
else (Không)
|Hệ thống|
:Thông báo chưa có kết quả hoặc lỗi\ntải;
endif
|Người dùng|
stop
@enduml
```

**Hình 2.16: Biểu đồ hoạt động xem kết quả mô phỏng trên bản đồ ứng dụng di động**

Biểu đồ mô tả quy trình xem kết quả mô phỏng trên bản đồ của ứng dụng di động. Khi phiên đang theo dõi hoàn tất, ứng dụng lấy chuỗi kết quả của tỉnh mô phỏng và kiểm tra dữ liệu trả về. Nếu có kết quả, ứng dụng chuyển sang chế độ hiển thị mô phỏng trên bản đồ, đồng thời trình bày các giá trị để đối chiếu với dữ liệu nền. Người dùng có thể chọn giờ, phát/dừng theo thời gian hoặc đổi lớp dữ liệu; ứng dụng cập nhật kết quả theo từng lựa chọn và ghi chú nếu chỉ số không có trong kết quả. Nếu chưa có kết quả hoặc xảy ra lỗi tải, ứng dụng hiển thị thông báo. Khi chọn Dừng mô phỏng, người dùng thoát chế độ kết quả và trở lại bản đồ thời tiết; việc tính đánh giá sai số không được thực hiện riêng trong luồng này.

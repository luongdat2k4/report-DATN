### 3.14. Module mô phỏng trên đợt thời tiết có thật

> **Phần trình bày rút gọn đề xuất:** Đưa biểu đồ hoạt động trên web vào báo cáo. Người dùng chọn đợt thời tiết và độ mạnh khối khí; hệ thống kiểm tra điều kiện, chạy mô phỏng trong nền và hiển thị kết quả so sánh.
>
> **Phần đầy đủ:** Biểu đồ và mô tả hiện có được giữ bên dưới để đối chiếu khi dàn trang.


Luồng mô phỏng trên web được mô tả tại Hình 2.29.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở trang Mô phỏng và chọn<br/>thẻ đợt thời tiết"]
      N4["Chọn đợt và độ mạnh khối khí"]
      N5["Bắt đầu mô phỏng"]
      N12["Xem bản đồ, đối chiếu thực tế<br/>và số tỉnh rét hại"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị danh sách đợt thời tiết"]
      N6{"Đủ điều kiện chạy?"}
      N7["Thông báo lỗi"]
      N8["Tạo phiên chờ và chạy nền"]
      N9{"Phiên hoàn tất?"}
      N10["Cập nhật trạng thái và tiến độ"]
      N11["Hiển thị kết quả mô phỏng"]
    end
    N0 --> N2 --> N3 --> N4 --> N5 --> N6
    N6 -- Không --> N7 --> N1
    N6 -- Có --> N8 --> N9
    N9 -- Đang chạy --> N10 --> N9
    N9 -- Thất bại --> N7
    N9 -- Thành công --> N11 --> N12 --> N1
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
:Mở trang Mô phỏng và chọn\nthẻ đợt thời tiết;
|Hệ thống|
:Hiển thị danh sách đợt thời tiết;
|Người dùng|
:Chọn đợt và độ mạnh khối khí;
:Bắt đầu mô phỏng;
|Hệ thống|
if (Đủ điều kiện chạy?) then (Có)
  :Tạo phiên chờ và chạy nền;
  repeat
    :Cập nhật trạng thái và tiến độ;
  repeat while (Phiên đang chạy?) is (Có) not (Không)
  if (Phiên thành công?) then (Có)
    :Hiển thị kết quả mô phỏng;
    |Người dùng|
    :Xem bản đồ, đối chiếu thực tế\nvà số tỉnh rét hại;
  else (Không)
    :Thông báo phiên thất bại;
  endif
else (Không)
  :Thông báo lỗi điều kiện chạy;
endif
|Người dùng|
stop
@enduml
```

**Hình 2.29: Biểu đồ hoạt động mô phỏng trên đợt thời tiết có thật**

Biểu đồ mô tả quy trình mô phỏng một đợt thời tiết có thật trên web. Người dùng chọn đợt và độ mạnh khối không khí lạnh, sau đó bắt đầu mô phỏng. Hệ thống kiểm tra điều kiện, tạo phiên chạy nền và cập nhật tiến độ; nếu không đủ điều kiện hoặc phiên thất bại thì thông báo lỗi. Khi phiên hoàn tất, người dùng xem bản đồ kết quả, đối chiếu với dữ liệu thực tế và theo dõi số tỉnh rét hại theo ngày.

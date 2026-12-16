### 3.13. Module trao đổi với trợ lý thời tiết

> **Phần trình bày rút gọn đề xuất:** Chọn một biểu đồ hoạt động đại diện trên web. Người dùng gửi câu hỏi; trợ lý xác định thông tin cần thiết, truy xuất dữ liệu và trả lời. Khi đề xuất mô phỏng, hệ thống chờ người dùng xác nhận trước khi chạy.
>
> **Phần đầy đủ:** Các biểu đồ và mô tả hiện có được giữ bên dưới để đối chiếu và lựa chọn khi dàn trang.


Luồng khung chat trên web được mô tả tại Hình 2.27; luồng màn hình trợ lý riêng trên app được mô tả tại Hình 2.28.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Trợ lý thời tiết"]
      N4["Chọn hoặc tạo hội thoại"]
      N6["Nhập câu hỏi và gửi"]
      N10{"Xác nhận chạy?"}
      N15{"Tiếp tục trao đổi?"}
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị lịch sử hội thoại"]
      N7["Xử lý câu hỏi và hiển thị phản hồi"]
      N8{"Có đề xuất mô phỏng?"}
      N9["Hiển thị thông số đề xuất"]
      N11["Kiểm tra điều kiện, thực hiện mô<br/>phỏng và trả kết quả hoặc lỗi"]
      N12["Giữ đề xuất chờ hoặc hủy theo lựa<br/>chọn"]
      N14["Lưu và cập nhật hội thoại"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N6
    N6 --> N7
    N7 --> N8
    N8 -- Có --> N9
    N9 --> N10
    N10 -- Có --> N11
    N10 -- Không --> N12
    N8 -- Không --> N14
    N11 --> N14
    N12 --> N14
    N14 --> N15
    N15 -- Có --> N6
    N15 -- Không --> N1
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
:Mở Trợ lý thời tiết;
|Hệ thống|
:Hiển thị lịch sử hội thoại;
|Người dùng|
:Chọn hoặc tạo hội thoại;
|Người dùng|
repeat
|Người dùng|
:Nhập câu hỏi và gửi;
|Hệ thống|
:Xử lý câu hỏi và hiển thị phản hồi;
|Hệ thống|
if (Có đề xuất mô phỏng?) then (Có)
|Hệ thống|
:Hiển thị thông số đề xuất;
|Người dùng|
if (Xác nhận chạy?) then (Có)
|Hệ thống|
:Kiểm tra điều kiện, thực hiện mô\nphỏng và trả kết quả hoặc lỗi;
else (Không)
|Hệ thống|
:Giữ đề xuất chờ hoặc hủy theo lựa\nchọn;
endif
endif
|Hệ thống|
:Lưu và cập nhật hội thoại;
|Người dùng|
repeat while (Tiếp tục trao đổi?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 2.27: Biểu đồ hoạt động module trao đổi với trợ lý thời tiết trên web**

Biểu đồ mô tả quy trình trao đổi với trợ lý thời tiết trên website. Người dùng đã đăng nhập mở khung Trợ lý thời tiết, hệ thống hiển thị lịch sử để người dùng chọn hoặc tạo hội thoại. Sau khi người dùng gửi câu hỏi, hệ thống xử lý, tra cứu dữ liệu và hiển thị phản hồi; nếu thiếu thông tin thì yêu cầu bổ sung, còn nếu thiếu số liệu thì thông báo rõ. Khi có đề xuất mô phỏng dành cho tài khoản nghiên cứu hoặc quản trị, hệ thống hiển thị thông số để người dùng xác nhận, hủy hoặc giữ chờ. Chỉ khi được xác nhận và đủ điều kiện, hệ thống mới thực hiện mô phỏng rồi trả trạng thái, kết quả hoặc lỗi. Nội dung hội thoại được lưu và cập nhật để người dùng hỏi tiếp hoặc kết thúc; người dùng cũng có thể quản lý các hội thoại được phép truy cập từ lịch sử.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Trợ lý thời tiết"]
      N4["Chọn hoặc tạo hội thoại"]
      N6["Nhập câu hỏi và gửi"]
      N10{"Xác nhận chạy?"}
      N15{"Tiếp tục trao đổi?"}
    end
    subgraph S["Hệ thống"]
      direction TB
      N3["Hiển thị lịch sử hội thoại"]
      N7["Xử lý câu hỏi và hiển thị phản hồi"]
      N8{"Có đề xuất mô phỏng?"}
      N9["Hiển thị thông số đề xuất"]
      N11["Kiểm tra điều kiện, thực hiện mô<br/>phỏng và trả kết quả hoặc lỗi"]
      N12["Giữ đề xuất chờ hoặc hủy theo lựa<br/>chọn"]
      N14["Lưu và cập nhật hội thoại"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N6
    N6 --> N7
    N7 --> N8
    N8 -- Có --> N9
    N9 --> N10
    N10 -- Có --> N11
    N10 -- Không --> N12
    N8 -- Không --> N14
    N11 --> N14
    N12 --> N14
    N14 --> N15
    N15 -- Có --> N6
    N15 -- Không --> N1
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
:Mở Trợ lý thời tiết;
|Hệ thống|
:Hiển thị lịch sử hội thoại;
|Người dùng|
:Chọn hoặc tạo hội thoại;
|Người dùng|
repeat
|Người dùng|
:Nhập câu hỏi và gửi;
|Hệ thống|
:Xử lý câu hỏi và hiển thị phản hồi;
|Hệ thống|
if (Có đề xuất mô phỏng?) then (Có)
|Hệ thống|
:Hiển thị thông số đề xuất;
|Người dùng|
if (Xác nhận chạy?) then (Có)
|Hệ thống|
:Kiểm tra điều kiện, thực hiện mô\nphỏng và trả kết quả hoặc lỗi;
else (Không)
|Hệ thống|
:Giữ đề xuất chờ hoặc hủy theo lựa\nchọn;
endif
endif
|Hệ thống|
:Lưu và cập nhật hội thoại;
|Người dùng|
repeat while (Tiếp tục trao đổi?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 2.28: Biểu đồ hoạt động trao đổi với trợ lý thời tiết trên ứng dụng di động**

Biểu đồ mô tả quy trình sử dụng trợ lý thời tiết trên ứng dụng di động. Người dùng mở Tài khoản, chọn Trợ lý thời tiết và xem lịch sử hội thoại do ứng dụng tải về. Người dùng chọn hội thoại đã có hoặc tạo hội thoại mới, nhập câu hỏi và gửi; hệ thống xử lý để trả lời, yêu cầu bổ sung thông tin hoặc thông báo khi chưa có số liệu. Nếu phản hồi kèm đề xuất mô phỏng, ứng dụng hiển thị thông số và cho phép người dùng xác nhận, hủy hoặc giữ chờ. Khi người dùng có quyền nghiên cứu hoặc quản trị xác nhận, hệ thống kiểm tra điều kiện trước khi thực hiện mô phỏng và cập nhật kết quả hoặc lỗi. Hội thoại được lưu để người dùng tiếp tục trao đổi hoặc kết thúc; đề xuất đã xác nhận hoặc hủy không được thực hiện lại, còn lỗi gửi được thông báo để thử lại.

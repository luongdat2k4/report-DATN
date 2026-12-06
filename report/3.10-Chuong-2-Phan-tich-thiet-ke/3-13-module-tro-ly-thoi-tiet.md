### 3.13. Module trao đổi với trợ lý thời tiết

Luồng khung chat trên web được mô tả tại Hình 19a; luồng màn hình trợ lý riêng trên app được mô tả tại Hình 19b.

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

**Hình 19a: Biểu đồ hoạt động module trao đổi với trợ lý thời tiết trên web**

Điều kiện: đã đăng nhập và chỉ truy cập hội thoại được phép. Có thể chọn, tạo hoặc xóa hội thoại từ lịch sử. Khi xử lý câu hỏi, trợ lý tra cứu dữ liệu để trả lời hoặc yêu cầu bổ sung; thiếu số liệu thì thông báo rõ. Đề xuất mô phỏng chỉ dành cho tài khoản nghiên cứu/quản trị và chỉ thực thi sau xác nhận, khi đủ điều kiện chạy; thẻ đã xác nhận hoặc hủy không được thực hiện lại. Lỗi gửi hoặc xử lý được thông báo để thử lại.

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

**Hình 19b: Biểu đồ hoạt động trao đổi với trợ lý thời tiết trên ứng dụng di động**

Điều kiện: đã đăng nhập và chỉ truy cập hội thoại được phép. Có thể chọn, tạo hoặc xóa hội thoại từ lịch sử. Khi xử lý câu hỏi, trợ lý tra cứu dữ liệu để trả lời hoặc yêu cầu bổ sung; thiếu số liệu thì thông báo rõ. Đề xuất mô phỏng chỉ dành cho tài khoản nghiên cứu/quản trị và chỉ thực thi sau xác nhận, khi đủ điều kiện chạy; thẻ đã xác nhận hoặc hủy không được thực hiện lại. Lỗi gửi hoặc xử lý được thông báo để thử lại.

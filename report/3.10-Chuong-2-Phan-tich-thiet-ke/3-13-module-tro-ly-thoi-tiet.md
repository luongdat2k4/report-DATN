### 3.13. Module trao đổi với trợ lý thời tiết

Luồng khung chat trên web được mô tả tại Hình 19a; luồng màn hình trợ lý riêng trên app được mô tả tại Hình 19b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở khung trợ lý trên website"]
      U2{"Chọn thao tác hội thoại?"}
      U3["Chọn hoặc tạo hội thoại"]
      U4["Nhập câu hỏi hoặc bổ sung thông tin"]
      U5{"Xử lý đề xuất mô phỏng?"}
      U6["Xác nhận xóa hội thoại"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S0{"Phiên đăng nhập hợp lệ?"}
      S1["Yêu cầu đăng nhập lại"]
      S2["Tải danh sách hội thoại của tài khoản"]
      S3{"Hội thoại thuộc tài khoản và còn hiệu lực?"}
      S4["Thông báo không tìm thấy hội thoại"]
      S5{"Nội dung hợp lệ và đủ thông tin?"}
      S6["Báo lỗi nội dung hoặc hỏi bổ sung"]
      S7{"Yêu cầu đề xuất mô phỏng?"}
      S8["Lấy dữ liệu, trả lời và lưu hội thoại; báo nếu thiếu số liệu"]
      S9{"Đủ quyền và tham số hợp lệ?"}
      S10["Thông báo thiếu quyền hoặc tham số cần sửa"]
      S11["Lưu đề xuất; hiển thị thẻ thông số"]
      S12["Đánh dấu đề xuất đã hủy"]
      S13["Kiểm tra lại quyền, trạng thái thẻ và mô hình; yêu cầu chạy"]
      S14["Hiển thị kết quả, mã phiên đang chạy hoặc lý do lỗi"]
      S15["Xóa hội thoại được phép; cập nhật danh sách"]
    end
    U0 --> U1 --> S0
    S0 -- Không --> S1 --> UZ
    S0 -- Có --> S2 --> U2
    U2 -- Chọn / tạo hội thoại --> U3 --> S3
    S3 -- Không --> S4 --> U2
    S3 -- Có --> U4 --> S5
    S5 -- Không --> S6 --> U4
    S5 -- Có --> S7
    S7 -- Không --> S8 --> U2
    S7 -- Có --> S9
    S9 -- Không --> S10 --> U4
    S9 -- Có --> S11 --> U5
    U5 -- Hủy --> S12 --> U2
    U5 -- Xác nhận --> S13 --> S14 --> U2
    U5 -- Chưa xử lý --> U2
    U2 -- Hỏi tiếp trong hội thoại hiện tại --> U4
    U2 -- Xóa hội thoại --> U6 --> S15 --> U2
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
:Mở khung trợ lý trên\nwebsite;
|Hệ thống|
if (Phiên đăng nhập hợp lệ?) then (Không)
|Hệ thống|
:Yêu cầu đăng nhập lại;
stop
endif
|Hệ thống|
:Tải danh sách hội thoại\ncủa tài khoản;
|Người dùng|
repeat
|Người dùng|
repeat
|Người dùng|
if (Chọn thao tác hội thoại?) then (Chọn / tạo hội thoại)
|Người dùng|
:Chọn hoặc tạo hội thoại;
|Hệ thống|
if (Hội thoại thuộc tài khoản\nvà còn hiệu lực?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Thông báo không tìm thấy\nhội thoại;
endif
elseif (Chọn thao tác hội thoại\nPhương án: Hỏi tiếp trong hội thoại\nhiện tại?) then (Hỏi tiếp trong hội\nthoại hiện tại)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
elseif (Chọn thao tác hội thoại\nPhương án: Xóa hội thoại?) then (Xóa hội thoại)
|Người dùng|
:Xác nhận xóa hội thoại;
|Hệ thống|
:Xóa hội thoại được phép,\ncập nhật danh sách;
else (Kết thúc)
stop
endif
|Người dùng|
repeat while (Chưa chọn được hội thoại hợp lệ\nhoặc vừa xóa hội thoại?) is (Có) not (Không)
|Người dùng|
:Nhập câu hỏi hoặc bổ sung\nthông tin;
|Hệ thống|
repeat
|Hệ thống|
if (Nội dung hợp lệ và đủ\nthông tin?) then (Có)
|Hệ thống|
if (Yêu cầu đề xuất mô phỏng?) then (Có)
|Hệ thống|
if (Đủ quyền và tham số hợp\nlệ?) then (Có)
|Hệ thống|
:Lưu đề xuất, hiển thị thẻ\nthông số;
|Người dùng|
if (Người dùng chọn Xác nhận\nđề xuất mô phỏng?) then (Xác nhận)
|Hệ thống|
:Kiểm tra lại quyền, trạng\nthái thẻ và mô hình, yêu\ncầu chạy;
|Hệ thống|
:Hiển thị kết quả, mã\nphiên đang chạy hoặc lý\ndo lỗi;
else (Không xác nhận)
|Người dùng|
if (Người dùng chọn Hủy\nđề xuất mô phỏng?) then (Hủy)
|Hệ thống|
:Đánh dấu đề xuất đã hủy;
endif
endif
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Thông báo thiếu quyền\nhoặc tham số cần sửa;
|Người dùng|
:Nhập câu hỏi hoặc bổ sung\nthông tin;
endif
else (Không)
|Hệ thống|
:Lấy dữ liệu, trả lời và\nlưu hội thoại, báo nếu\nthiếu số liệu;
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
endif
else (Không)
|Hệ thống|
:Báo lỗi nội dung hoặc hỏi\nbổ sung;
|Người dùng|
:Nhập câu hỏi hoặc bổ sung\nthông tin;
endif
|Hệ thống|
repeat while (Nội dung hoặc thông tin chưa hợp lệ\nhoặc (yêu cầu mô phỏng và\n(thiếu quyền hoặc tham số không hợp lệ))?) is (Có) not (Không)
|Người dùng|
repeat while (Chưa chọn Kết thúc?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 19a: Biểu đồ hoạt động module trao đổi với trợ lý thời tiết trên web**

Người dùng có thể chọn, tạo, xóa hội thoại hoặc hỏi tiếp sau mỗi phản hồi. Trợ lý trả lời từ dữ liệu nghiệp vụ và yêu cầu bổ sung khi thiếu thông tin. Đề xuất mô phỏng chỉ được thực thi sau xác nhận và kiểm tra lại quyền, trạng thái thẻ cùng khả năng phục vụ của mô hình.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Tài khoản → Trợ lý thời tiết"]
      U2{"Chọn thao tác hội thoại?"}
      U7["Chọn hội thoại hoặc tạo hội thoại mới"]
      U8["Xác nhận xóa hội thoại"]
      U3["Nhập câu hỏi / chọn gợi ý và gửi"]
      U4{"Chọn xử lý đề xuất mô phỏng?"}
      U5{"Tiếp tục hội thoại?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Tải danh sách; mở hội thoại đầu nếu có"]
      S2{"Tải hội thoại thành công?"}
      S3["Hiển thị lỗi và cho tải lại"]
      S4["Hiển thị tin nhắn hoặc lời chào"]
      S5["Hiển thị tin tạm; tạo hội thoại nếu chưa có; gửi câu hỏi"]
      S6{"Gửi thành công?"}
      S7["Bỏ tin tạm; báo lỗi và khôi phục ô nhập khi phù hợp"]
      S8["Hiển thị câu hỏi / phản hồi đã lưu; cập nhật lịch sử"]
      S9{"Có thẻ đề xuất đang chờ?"}
      S10["Gửi xác nhận; backend kiểm tra quyền, tạo và chạy mô phỏng"]
      S11["Gửi hủy đề xuất; không chạy mô phỏng"]
      S12{"Thao tác thành công?"}
      S13["Thay thẻ bằng phản hồi cập nhật từ backend"]
      S14["Hiển thị lỗi thao tác"]
      S15["Gửi yêu cầu xóa hội thoại"]
      S16{"Xóa thành công?"}
      S17["Cập nhật lịch sử; mở hội thoại còn lại hoặc trạng thái mới"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> S2
    S2 -- Không --> S3
    S3 -- Thử lại --> S1
    S2 -- Có --> S4
    S4 --> U2
    U2 -- Chọn / tạo --> U7
    U7 --> U3
    U2 -- Hỏi tiếp --> U3
    U2 -- Xóa --> U8
    U8 --> S15 --> S16
    S16 -- Có --> S17 --> U2
    S16 -- Không --> S14
    U2 -- Đóng trợ lý --> UZ
    U3 --> S5
    S5 --> S6
    S6 -- Không --> S7
    S7 --> U3
    S6 -- Có --> S8
    S8 --> S9
    S9 -- Không --> U5
    S9 -- Có --> U4
    U4 -- Xác nhận --> S10
    U4 -- Hủy --> S11
    U4 -- Chưa xử lý thẻ --> U5
    S10 --> S12
    S11 --> S12
    S12 -- Có --> S13
    S12 -- Không --> S14
    S14 --> U5
    S13 --> U5
    U5 -- Có --> U2
    U5 -- Không --> UZ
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
:Mở Tài khoản → Trợ lý\nthời tiết;
|Hệ thống|
repeat
|Hệ thống|
:Tải danh sách, mở hội\nthoại đầu nếu có;
|Hệ thống|
if (Tải hội thoại thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Hiển thị lỗi và cho tải\nlại;
endif
|Hệ thống|
repeat while (Tải hội thoại chưa thành công?) is (Thử lại) not (Không)
|Hệ thống|
:Hiển thị tin nhắn hoặc\nlời chào;
|Người dùng|
repeat
|Người dùng|
repeat
|Người dùng|
if (Chọn thao tác hội thoại?) then (Chọn / tạo)
|Người dùng|
:Chọn hội thoại hoặc tạo\nhội thoại mới;
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
elseif (Chọn thao tác hội thoại\nPhương án: Hỏi tiếp?) then (Hỏi tiếp)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
elseif (Chọn thao tác hội thoại\nPhương án: Xóa?) then (Xóa)
|Người dùng|
:Xác nhận xóa hội thoại;
|Hệ thống|
:Gửi yêu cầu xóa hội thoại;
|Hệ thống|
if (Xóa thành công?) then (Có)
|Hệ thống|
:Cập nhật lịch sử, mở hội\nthoại còn lại hoặc trạng\nthái mới;
else (Không)
|Hệ thống|
:Hiển thị lỗi thao tác;
|Người dùng|
if (Người dùng không tiếp tục\nhội thoại?) then (Không tiếp tục)
stop
endif
endif
else (Đóng trợ lý)
stop
endif
|Người dùng|
repeat while (Người dùng vừa chọn\nxóa hội thoại?) is (Có) not (Không)
|Hệ thống|
repeat
|Người dùng|
:Nhập câu hỏi / chọn gợi ý\nvà gửi;
|Hệ thống|
:Hiển thị tin tạm, tạo hội\nthoại nếu chưa có, gửi\ncâu hỏi;
|Hệ thống|
if (Gửi thành công?) then (Có)
' Nhánh này đi tới điều kiện kết thúc vòng lặp.
else (Không)
|Hệ thống|
:Bỏ tin tạm, báo lỗi và\nkhôi phục ô nhập khi phù\nhợp;
endif
|Hệ thống|
repeat while (Gửi câu hỏi chưa thành công?) is (Có) not (Không)
|Hệ thống|
:Hiển thị câu hỏi / phản\nhồi đã lưu, cập nhật lịch\nsử;
|Hệ thống|
if (Có thẻ đề xuất đang chờ?) then (Có)
|Người dùng|
if (Người dùng chọn Xác nhận\nđề xuất mô phỏng?) then (Xác nhận)
|Hệ thống|
:Gửi xác nhận, backend\nkiểm tra quyền, tạo và\nchạy mô phỏng;
|Hệ thống|
if (Thao tác thành công?) then (Có)
|Hệ thống|
:Thay thẻ bằng phản hồi\ncập nhật từ backend;
else (Không)
|Hệ thống|
:Hiển thị lỗi thao tác;
endif
else (Không xác nhận)
|Người dùng|
if (Người dùng chọn Hủy\nđề xuất mô phỏng?) then (Hủy)
|Hệ thống|
:Gửi hủy đề xuất, không\nchạy mô phỏng;
|Hệ thống|
if (Thao tác thành công?) then (Có)
|Hệ thống|
:Thay thẻ bằng phản hồi\ncập nhật từ backend;
else (Không)
|Hệ thống|
:Hiển thị lỗi thao tác;
endif
endif
endif
endif
|Người dùng|
if (Người dùng không tiếp tục\nhội thoại?) then (Không tiếp tục)
stop
endif
|Người dùng|
repeat while (Chưa đóng trợ lý\nvà chưa chọn dừng hội thoại?) is (Có) not (Không)
|Người dùng|
stop
@enduml
```

**Hình 19b: Biểu đồ hoạt động trao đổi với trợ lý thời tiết trên ứng dụng di động**

Người dùng chọn, tạo, xóa hội thoại hoặc gửi câu hỏi trên màn hình trợ lý. App hiển thị tin tạm trong khi gửi và khôi phục nội dung khi gửi lỗi; thẻ mô phỏng chỉ được xử lý sau xác nhận hoặc hủy.

### 3.10. Module quản lý người dùng và nhật ký thao tác

> **Gợi ý trình bày rút gọn:** Không đưa biểu đồ của module này vào phần nội dung chính; giới thiệu ngắn luồng nghiệp vụ và khác biệt giữa web, app theo kịch bản ở mục 2. Các sơ đồ bên dưới được giữ nguyên để đối chiếu hoặc đưa vào phụ lục khi cần.


Luồng quản trị người dùng trên web được mô tả tại Hình 2.21. Trên app, phần tương ứng được triển khai là lịch sử hoạt động cá nhân, được mô tả tại Hình 2.22.

**Luồng trên web**

```mermaid
flowchart TB
    subgraph U["Người dùng trên web"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Quản trị"]
      N3{"Quản lý tài khoản?"}
      N5["Tìm tài khoản và chỉnh quyền hoặc<br/>trạng thái"]
      N11["Chọn Nhật ký và đặt bộ lọc"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N4["Hiển thị danh sách người dùng"]
      N6["Kiểm tra quyền và ràng buộc quản<br/>trị"]
      N7{"Thay đổi hợp lệ?"}
      N8["Cập nhật tài khoản và ghi nhật ký"]
      N9["Thông báo kết quả cập nhật"]
      N10["Từ chối thay đổi và nêu lý do"]
      N12["Hiển thị nhật ký và chi tiết thay<br/>đổi"]
    end
    N0 --> N2
    N2 --> N3
    N3 -- Có --> N4
    N4 --> N5
    N5 --> N6
    N6 --> N7
    N7 -- Có --> N8
    N8 --> N9
    N7 -- Không --> N10
    N3 -- Không --> N11
    N11 --> N12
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
:Mở Quản trị;
|Người dùng|
if (Quản lý tài khoản?) then (Có)
|Hệ thống|
:Hiển thị danh sách người dùng;
|Người dùng|
:Tìm tài khoản và chỉnh quyền hoặc\ntrạng thái;
|Hệ thống|
:Kiểm tra quyền và ràng buộc quản\ntrị;
|Hệ thống|
if (Thay đổi hợp lệ?) then (Có)
|Hệ thống|
:Cập nhật tài khoản và ghi nhật ký;
|Hệ thống|
:Thông báo kết quả cập nhật;
else (Không)
|Hệ thống|
:Từ chối thay đổi và nêu lý do;
endif
else (Không)
|Người dùng|
:Chọn Nhật ký và đặt bộ lọc;
|Hệ thống|
:Hiển thị nhật ký và chi tiết thay\nđổi;
endif
|Người dùng|
stop
@enduml
```

**Hình 2.21: Biểu đồ hoạt động module quản lý người dùng và nhật ký thao tác trên web**

Biểu đồ mô tả quy trình quản lý người dùng và xem nhật ký trên website dành cho quản trị viên. Khi mở mục Quản trị, người dùng lựa chọn quản lý tài khoản hoặc tra cứu nhật ký. Với quản lý tài khoản, hệ thống hiển thị danh sách để người dùng tìm tài khoản cần chỉnh quyền hoặc trạng thái; trước khi cập nhật, hệ thống kiểm tra quyền và các ràng buộc quản trị. Nếu thay đổi hợp lệ, hệ thống cập nhật tài khoản, ghi nhật ký và thông báo kết quả; nếu không hợp lệ, hệ thống từ chối và nêu lý do, bao gồm trường hợp tự khóa, tự gỡ quyền hoặc làm mất quản trị viên hoạt động cuối cùng. Với tra cứu nhật ký, người dùng chọn bộ lọc để xem danh sách và chi tiết thay đổi mà không cần chỉnh sửa tài khoản trước đó.

**Luồng trên ứng dụng di động**

```mermaid
flowchart TB
    subgraph U["Người dùng trên app"]
      direction TB
      N0((Bắt đầu))
      N1(((Kết thúc)))
      N2["Mở Tài khoản → Lịch sử hoạt động"]
      N3["Chọn bộ lọc hành động và thời gian"]
      N7["Chọn một hoạt động"]
    end
    subgraph S["Hệ thống"]
      direction TB
      N4["Lấy lịch sử của tài khoản hiện tại"]
      N5{"Tải thành công?"}
      N6["Hiển thị danh sách hoặc trạng thái<br/>trống"]
      N8["Hiển thị chi tiết hoạt động"]
      N9["Thông báo lỗi và cho thử lại"]
    end
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 -- Có --> N6
    N6 --> N7
    N7 --> N8
    N5 -- Không --> N9
    N8 --> N1
    N9 --> N1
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
:Mở Tài khoản → Lịch sử hoạt động;
|Người dùng|
:Chọn bộ lọc hành động và thời gian;
|Hệ thống|
:Lấy lịch sử của tài khoản hiện tại;
|Hệ thống|
if (Tải thành công?) then (Có)
|Hệ thống|
:Hiển thị danh sách hoặc trạng thái\ntrống;
|Người dùng|
:Chọn một hoạt động;
|Hệ thống|
:Hiển thị chi tiết hoạt động;
else (Không)
|Hệ thống|
:Thông báo lỗi và cho thử lại;
endif
|Người dùng|
stop
@enduml
```

**Hình 2.22: Biểu đồ hoạt động xem lịch sử hoạt động cá nhân trên ứng dụng di động**

Biểu đồ mô tả quy trình xem lịch sử hoạt động cá nhân trên ứng dụng di động. Người dùng mở mục Tài khoản, chọn Lịch sử hoạt động và thiết lập bộ lọc hành động cùng khoảng thời gian. Hệ thống lấy lịch sử của tài khoản đang đăng nhập; nếu tải thành công, ứng dụng hiển thị danh sách hoạt động phù hợp hoặc trạng thái trống khi không có bản ghi. Người dùng chọn một hoạt động để xem nội dung chi tiết, kết quả và thông tin thay đổi được cung cấp. Nếu tải thất bại, ứng dụng thông báo lỗi và cho phép thử lại. Người dùng có thể đổi bộ lọc hoặc tải thêm để tiếp tục xem; luồng này chỉ cung cấp lịch sử của chính tài khoản, không bao gồm quản trị tài khoản khác hay nhật ký toàn hệ thống.

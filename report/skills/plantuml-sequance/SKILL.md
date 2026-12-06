---
name: plantuml-sequence
description: Convert Mermaid sequence diagrams, use cases, or verified source-code flows into readable Vietnamese PlantUML sequence diagrams for software engineering reports. Use when asked to draw, convert, revise, or validate sequence diagrams.
---

# PlantUML Sequence Diagram

## 1. Mục tiêu
Tạo biểu đồ tuần tự UML rõ ràng, đúng nghiệp vụ, đồng nhất phong cách báo cáo. Ưu tiên nội dung lớn, dễ đọc khi chèn vào Word A4; chiều rộng mục tiêu 700–750 px, chiều cao tự do. Không đánh đổi tính đúng đắn hoặc khả năng đọc để ép kích thước.

## 2. Quy trình
1. Đọc toàn bộ Mermaid, yêu cầu nghiệp vụ hoặc source code được cung cấp. Nếu làm từ source, xác định controller, service, repository, API, quyền truy cập, nhánh lỗi và giao dịch thực tế. Không tự suy diễn endpoint, DB, vai trò hoặc cơ chế xử lý chưa có bằng chứng.
2. Liệt kê actor, boundary, control, repository và external service; giữ đúng tên, thứ tự và số lượng lifeline. Chỉ gộp lifeline khi nguồn đã gộp hoặc người dùng yêu cầu.
3. Chuyển từng thông điệp, giữ thứ tự, hướng, loại đồng bộ/bất đồng bộ và điều kiện. Không bỏ nhánh lỗi, thao tác lưu dữ liệu hoặc trạng thái.
4. Áp dụng mẫu style bên dưới. Ngắt dòng có chủ đích ở tên đối tượng và thông điệp dài bằng `\n`.
5. Nếu có PlantUML, kiểm tra cú pháp và render SVG/PNG; xem ảnh thực tế và chỉnh bố cục. Nếu không có công cụ render, nói rõ chưa kiểm chứng, không khẳng định kích thước hoặc đường nối đã đạt chuẩn.
6. Trả toàn bộ code PlantUML hoàn chỉnh, không chỉ phần thay đổi. Nếu được yêu cầu tạo file, lưu `.puml` UTF-8 và xuất SVG/PNG khi công cụ hỗ trợ.

## 3. Quy tắc nghiệp vụ và ký pháp

| Mermaid | PlantUML |
|---|---|
| `actor U as Người dùng` | `actor "Người dùng" as U` |
| `participant UI as ...` | `participant "..." as UI` |
| `A->>B: Yêu cầu` | `A -> B : Yêu cầu` (quy ước gọi đồng bộ của sơ đồ nguồn) |
| `B-->>A: Phản hồi` | `B --> A : Phản hồi` |
| `A-)B: Giao tác vụ nền` | `A ->> B : Giao tác vụ nền` |
| `alt / else / end` | `alt / else / end` |
| `opt / end` | `opt / end` |
| `loop / end` | `loop / end` |
| `par / and / end` | `par / else / end` |
| `autonumber` | `autonumber` |

- Phân loại đối tượng bằng nhãn `«boundary»`, `«control»`, `«service»` như nguồn; giữ kiểu hộp participant thống nhất. Không chuyển repository thành biểu tượng database nếu nguồn yêu cầu lifeline gộp.
- Dùng nét liền cho yêu cầu, nét đứt cho phản hồi, self-message cho xử lý nội bộ. Không tự thêm phản hồi DB nếu nguồn không mô tả.
- Activation bar bắt đầu khi đối tượng nhận và xử lý yêu cầu; kết thúc khi trả kết quả hoặc hoàn thành xử lý. Cân bằng `activate/deactivate` trên từng luồng; không để activation kéo dài qua các thao tác độc lập của người dùng hoặc xuyên qua thời gian chờ polling một cách vô lý. Nếu activation phức tạp gây sai sơ đồ, ưu tiên tính đúng đắn, đơn giản hóa và ghi rõ.
- `alt` là các nhánh loại trừ nhau; `opt` là hành vi tùy điều kiện; `loop` ghi rõ điều kiện tiếp tục; `par` dùng cho xử lý song song thực sự, không dùng chỉ để trang trí.
- Không tách một khối điều kiện khỏi nhánh cha nếu làm thay đổi phạm vi thực thi. Khi cần tách để dễ đọc, giữ đầy đủ điều kiện cha, xác nhận tương đương về logic và nói rõ thay đổi.
- Với JWT, quyền sở hữu, trạng thái phiên, lỗi hàng đợi, token hết hạn, giữ đúng điều kiện và trạng thái nguồn (PENDING, QUEUED, RUNNING, COMPLETED, FAILED, CANCELLED, CONFIRMED, DEPLOYED, RETIRED nếu có).
- Không tự thêm nhánh nghiệp vụ như logout, retry, timeout, trả lỗi, xác thực hoặc transaction nếu nguồn không có; có thể đề xuất riêng.

## 4. Điều kiện phải ghi đầy đủ
Không dùng các nhãn chung chung như `Hợp lệ?`, `Lỗi?`, `Có?` mà không nêu đối tượng kiểm tra. Viết rõ chủ thể, thuộc tính và điều kiện đối lập. Ví dụ:
- `alt Người dùng không có quyền truy cập hoặc phiên mô phỏng chưa hoàn tất`
- `else Người dùng có quyền truy cập và phiên mô phỏng đã hoàn tất`
- `opt Access token hết hạn khi tiếp tục sử dụng`
- `loop Phiên chưa kết thúc và vẫn còn thời gian chờ`
Nếu nguồn không mô tả chi tiết quy tắc, không bịa ngưỡng, thời hạn hoặc lý do cụ thể.

## 5. Style và kích thước
- Nền trắng, không bóng đổ, Arial; chữ participant 14, message/điều kiện 13; viền #407B91, nền participant #87CEEB, đường nối đen.
- Ẩn footbox, đánh số thông điệp tự động.
- Mục tiêu rộng khoảng 700–750 px (ảnh tham chiếu khoảng 700 px); không giới hạn chiều cao. Với 6–7 lifeline trở lên, chấp nhận rộng hơn nếu cần để chữ rõ.
- Không dùng `scale`, `scale max ...`, ép chiều cao hoặc giảm font hàng loạt. PlantUML không có responsive CSS; chiều rộng là mục tiêu bố trí, không phải cam kết kích thước tuyệt đối.
- `MaxMessageSize 150` hỗ trợ ngắt dòng; chủ động ngắt dòng bằng `\n` tại ranh giới cụm nghĩa. Không cắt tên class giữa từ. Nếu tên class dài, giữ nguyên tên và rút gọn mô tả xung quanh.
- Không dùng `skinparam ParticipantPadding` theo yêu cầu của người dùng. Các skinparam khác phải được kiểm tra nếu phiên bản render báo cảnh báo; không tuyên bố mọi phiên bản đều hỗ trợ.
- Kiểm tra mũi tên chạm đúng lifeline/activation bar, không có khoảng hở bất thường, chữ không đè mũi tên, khung alt không cắt nội dung.

## 6. Mẫu PlantUML hoàn chỉnh

```plantuml
@startuml
skinparam dpi 100
skinparam backgroundColor White
skinparam shadowing false
skinparam defaultFontName Arial
skinparam defaultFontSize 14
skinparam BoxPadding 5
skinparam MaxMessageSize 150
skinparam RoundCorner 12
skinparam responseMessageBelowArrow true

skinparam sequence {
    ArrowColor Black
    ArrowThickness 1
    ArrowFontSize 13
    ArrowFontColor Black
    ActorBackgroundColor #87CEEB
    ActorBorderColor #407B91
    ActorFontSize 14
    ParticipantBackgroundColor #87CEEB
    ParticipantBorderColor #407B91
    ParticipantFontColor Black
    ParticipantFontSize 14
    ParticipantBorderThickness 1
    LifeLineBorderColor Black
    LifeLineBackgroundColor #E8F5FC
    LifeLineBorderThickness 1
    GroupBackgroundColor White
    GroupBorderColor Black
    GroupBorderThickness 1
    GroupHeaderFontSize 13
    GroupFontSize 13
    GroupFontColor Black
    GroupHeaderFontColor Black
    DividerBackgroundColor White
    DividerBorderColor Black
    MessageAlign center
}

hide footbox
autonumber
actor "Người dùng" as U
participant "«boundary»\nGiao diện đăng ký\ntài khoản" as UI
participant "«control»\nAuthController" as C
participant "«control»\nAuthService /\nTokenService" as S
participant "Repository /\nweather_auth_db\n(Lifeline gộp)" as D

U -> UI : Nhập thông tin và\nchọn Đăng ký
activate UI
UI -> C : Gửi thông tin đăng ký
activate C
C -> S : Kiểm tra và\nxử lý đăng ký
activate S
S -> D : Tra cứu email và\nsố điện thoại nếu có
activate D
D --> S : Kết quả kiểm tra\nđịnh danh
deactivate D

alt Dữ liệu không hợp lệ hoặc trùng định danh
    S --> C : Lỗi đăng ký
    C --> UI : Mã lỗi và nội dung cần sửa
    UI --> U : Hiển thị lỗi, giữ biểu mẫu
else Thông tin đăng ký hợp lệ
    S -> S : Băm mật khẩu,\ngán vai trò USER
    S -> D : Tạo User và\nUserCredential
    activate D
    D --> S : Tài khoản đã tạo
    deactivate D
    S -> S : Sinh access token\nvà refresh token
    S -> D : Lưu băm refresh token\nvà nhật ký đăng ký
    activate D
    D --> S : Kết quả lưu
    deactivate D
    S --> C : Thông tin tài khoản\nvà cặp token
    C --> UI : Đăng ký thành công
    UI --> U : Mở màn hình chính
end

deactivate S
deactivate C
deactivate UI
@enduml
```

Mẫu chỉ minh họa phong cách; thay nội dung bằng nghiệp vụ nguồn, không sao chép logic đăng ký vào sơ đồ khác.

## 7. Kiểm tra trước khi bàn giao
- [ ] Có đủ `@startuml`, `@enduml`, alias duy nhất và tất cả đối tượng được khai báo.
- [ ] Đủ thông điệp, nhánh và trạng thái so với nguồn; đúng thứ tự/hướng.
- [ ] Mọi khối `alt/opt/loop/par` đóng đúng; `par` dùng `else` cho nhánh song song.
- [ ] Điều kiện rõ nghĩa, activation cân bằng, không tự thêm nghiệp vụ.
- [ ] Không có ParticipantPadding, không ép scale hoặc chiều cao.
- [ ] Chữ và đường nối rõ ràng, không chồng lấn; ưu tiên SVG.
- [ ] Nếu có CLI: thử `plantuml -checkonly diagram.puml`, `plantuml -tsvg diagram.puml` (hoặc `java -jar plantuml.jar ...`); kiểm tra lỗi và ảnh thực tế. Nếu CLI không có hoặc phiên bản khác cú pháp, báo giới hạn kiểm chứng.
- [ ] Báo ngắn gọn các thay đổi ngoài chuyển cú pháp, giới hạn kích thước và tình trạng render.

## 8. Đầu ra mặc định
Trả code PlantUML đầy đủ, bằng tiếng Việt cho nhãn nghiệp vụ, giữ nguyên định danh kỹ thuật tiếng Anh. Không thêm bảng diễn giải dài nếu người dùng chỉ muốn code. Khi được yêu cầu sửa sơ đồ, giữ nguyên style và phần nghiệp vụ không liên quan.

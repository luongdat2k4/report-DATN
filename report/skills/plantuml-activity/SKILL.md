---
name: plantuml-activity
description: Convert Mermaid flowcharts, use cases, or verified source-code workflows into readable Vietnamese PlantUML activity diagrams with swimlanes. Use when asked to draw, convert, revise, or validate activity diagrams for software engineering reports.
---

# PlantUML Activity Diagram

## 1. Mục tiêu
Tạo biểu đồ hoạt động UML dạng swimlane, dễ đọc, đúng nghiệp vụ, đồng nhất với báo cáo phần mềm. Bố cục ưu tiên chiều dọc, chiều rộng mục tiêu khoảng 700 px như ảnh mẫu, chiều cao tự do. Nội dung bên trong phải đủ lớn, không thu nhỏ toàn bộ sơ đồ chỉ để vừa khung.

## 2. Quy trình
1. Đọc toàn bộ Mermaid, use case hoặc source code được cung cấp. Xác định điểm bắt đầu/kết thúc, chủ thể thực hiện, hoạt động, điều kiện, các đường quay lại và nhánh lỗi.
2. Chuyển thành activity diagram PlantUML hiện đại, ưu tiên hai swimlane `Người dùng` và `Hệ thống` nếu đúng với nguồn. Không tạo thêm swimlane nếu không cần.
3. Giữ nguyên nghiệp vụ, điều kiện và điểm đích của từng nhánh; chọn cấu trúc `if/else`, `repeat`, `while` phù hợp. Không tự thêm điều kiện hoặc đường thoát.
4. Áp dụng style chuẩn, ngắt dòng nội dung dài, ưu tiên mở rộng chiều cao thay vì chiều ngang.
5. Render và kiểm tra trực quan nếu có PlantUML; sửa đường nối bị hở, chồng lên activity hoặc chạy sai lane. Nếu không render được, báo rõ giới hạn.
6. Trả toàn bộ code hoàn chỉnh; khi được yêu cầu tạo file, lưu `.puml` UTF-8 và xuất SVG/PNG nếu hỗ trợ.

## 3. Ký pháp và ánh xạ

| Mermaid | PlantUML |
|---|---|
| `flowchart LR` với hai subgraph | Hai swimlane dọc bằng `\|Tên làn\|` |
| Node bắt đầu | `start` |
| Node kết thúc | `stop` |
| Node hoạt động | `:Nội dung hoạt động;` |
| Node hình thoi | `if (Điều kiện?) then (Có) ... else (Không) ... endif` |
| Quay lại nhập dữ liệu | `repeat ... repeat while` hoặc `while ... endwhile` với điều kiện nghiệp vụ tương đương |
| Các luồng thật sự song song | `fork ... fork again ... end fork` |

- Hoạt động người dùng: mở màn hình, nhập dữ liệu, chọn tùy chọn, xác nhận/hủy, xem kết quả.
- Hoạt động hệ thống: kiểm tra quyền, xác thực dữ liệu, xử lý nghiệp vụ, truy vấn/lưu dữ liệu, trả kết quả.
- Quyết định đặt tại lane của chủ thể ra quyết định: hệ thống kiểm tra tính hợp lệ; người dùng quyết định xác nhận/hủy.
- Dùng hình tròn đen bắt đầu, hình tròn kép kết thúc, activity chữ nhật bo góc, hình thoi cho quyết định/hợp nhất.
- Không dùng biểu tượng trang trí, không trộn sequence diagram vào activity diagram.
- Ưu tiên luồng chính chạy từ trên xuống dưới; đường chuyển lane rõ ràng.

## 4. Điều kiện và logic vòng lặp
- Ghi đầy đủ đối tượng và tiêu chí kiểm tra trong hình thoi. Ví dụ: `Phiên đăng nhập hợp lệ\nvà người dùng có quyền\nsở hữu hội thoại?` thay vì `Phiên hợp lệ?`.
- Nhãn nhánh rõ ràng: Có/Không, Hợp lệ/Không hợp lệ, Xác nhận/Hủy, tùy đúng nghĩa.
- Với điều kiện kết hợp, giữ đúng AND/OR, không đổi `hoặc` thành `và` ở nhánh lỗi. Ví dụ: lỗi khi thiếu quyền HOẶC tham số không hợp lệ; thành công khi đủ quyền VÀ tham số hợp lệ.
- Khi lỗi yêu cầu quay lại nhập liệu, nối về đúng activity nhập liệu; không tự chuyển đến kết thúc hoặc bước lưu/chạy.
- Không để luồng chưa hợp lệ rơi vào bước xác nhận mô phỏng. Không thêm điều kiện kiểu `Cần bổ sung?` nếu nguồn bắt buộc quay lại.
- Ưu tiên vòng lặp có cấu trúc. Có thể dùng `repeat while (Điều kiện lỗi...) is (Có) not (Không)` khi điều kiện chính xác tương đương; sử dụng `break` nếu cần thoát vòng lặp khi đã đạt điều kiện. Không tạo thêm điểm thoát có thể bỏ qua validation.
- Tránh `goto`/`label` vì là tính năng thử nghiệm và dễ làm bố cục rối; chỉ dùng khi không có cách tương đương rõ ràng và phải kiểm tra render. Không dùng `detach`, `kill`, nhánh rỗng hoặc mũi tên vô hình để che lỗi đường nối hoặc luồng sai.
- Giữ số điểm kết thúc phù hợp nguồn. Nếu nhiều nhánh cùng kết thúc và có thể hợp nhất đúng logic, ưu tiên một nút kết thúc chung.

## 5. Style và bố cục
- Nền trắng, Arial, không bóng đổ; activity 16, diamond 15, tiêu đề swimlane 17; màu activity #87CEEB, viền #407B91; đường nối đen 1.2.
- Hai swimlane có đường phân cách đen rõ ràng, lane hệ thống có thể rộng hơn lane người dùng tùy nội dung.
- Chiều rộng mục tiêu ~700 px, không giới hạn chiều cao. PlantUML không hỗ trợ responsive CSS: không cam kết chiều rộng chính xác khi chưa render.
- Không dùng `scale 0.8`, `scale 700 width`, `scale max ...` hoặc ép chiều cao làm chữ và activity nhỏ đi.
- Ngắt dòng nội dung dài bằng `\n` ở ranh giới cụm nghĩa, thường 2–4 dòng. Không rút gọn đến mức mất điều kiện nghiệp vụ.
- Giữ khoảng cách giữa khối đủ rộng; ưu tiên phát triển chiều dọc. `nodesep`, `ranksep`, `Padding` có thể phụ thuộc engine/phiên bản; không dựa vào chúng như bảo đảm vị trí tuyệt đối.
- Dùng nút merge mặc định/hình thoi; tránh đường hợp nhất chồng lên activity. Không ép `linetype ortho` nếu renderer activity không hỗ trợ hoặc làm đường nối lỗi.
- Mũi tên phải chạm viền activity, hình thoi, điểm bắt đầu/kết thúc. Không được đè lên ô khác, chữ hoặc tạo khoảng trắng bất thường. Đường quay lại nên đi ngoài cụm khối chính nếu renderer cho phép.
- Ưu tiên SVG khi đưa vào Word; nếu xuất PNG, kiểm tra ảnh ở kích thước sử dụng thật.

## 6. Mẫu PlantUML hoàn chỉnh
Mẫu dưới minh họa luồng hội thoại và mô phỏng với hai lane; vòng lặp chỉ thoát khi đề xuất hợp lệ, còn câu hỏi nghiệp vụ thông thường kết thúc sau khi trả lời. Điều kiện tổng hợp ở cuối vòng lặp bao gồm cả trường hợp thiếu thông tin và trường hợp thiếu quyền hoặc tham số không hợp lệ. Mẫu dùng một điều kiện tổng hợp rõ nghĩa để tránh `goto`.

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
:Mở hoặc tạo\nhội thoại;

|Hệ thống|
if (Phiên đăng nhập hợp lệ\nvà người dùng có quyền\nsở hữu hội thoại?) then (Có)
    repeat
        |Người dùng|
        :Nhập câu hỏi hoặc\nbổ sung thông tin;
        |Hệ thống|
        :Nhận diện ý định, địa điểm\nvà thời gian theo ngữ cảnh;
        if (Thông tin đã đủ\nđể xử lý yêu cầu?) then (Có)
            if (Người dùng yêu cầu\nđề xuất mô phỏng?) then (Có)
                if (Người dùng có đủ quyền\nvà tham số mô phỏng\nđều hợp lệ?) then (Có)
                    break
                else (Không)
                    :Thông báo thiếu quyền\nhoặc tham số cần sửa;
                endif
            else (Không)
                :Lấy dữ liệu nghiệp vụ,\ntrả lời và lưu hội thoại;
                |Người dùng|
                stop
            endif
        else (Không)
            :Hỏi lại hoặc hướng dẫn\nphạm vi hỗ trợ;
        endif
        |Hệ thống|
    repeat while (Thông tin chưa đủ hoặc\nquyền/tham số mô phỏng\nchưa hợp lệ?) is (Có) not (Không)

    :Lưu đề xuất và\nhiển thị thẻ thông số;
    |Người dùng|
    if (Người dùng xác nhận\nthực hiện mô phỏng?) then (Xác nhận)
        |Hệ thống|
        :Kiểm tra lại quyền và\ntrạng thái thẻ, tạo kịch bản\nvà yêu cầu chạy;
        :Cập nhật kết quả, mã phiên\nđang chạy hoặc lý do lỗi;
    else (Hủy)
        |Hệ thống|
        :Đánh dấu đề xuất\nđã bị hủy;
    endif
else (Không)
    :Thông báo cần đăng nhập\nhoặc không tìm thấy hội thoại;
endif

|Người dùng|
stop
@enduml
```

Điều kiện tổng hợp ở cuối vòng lặp là cách biểu diễn lại các nhánh lỗi đã có, không phải một lựa chọn mới của người dùng. Nhánh Không chỉ tương ứng trạng thái hợp lệ; trong mẫu, `break` cũng dẫn ra cùng điểm này. Khi vẽ nghiệp vụ khác, không sao chép điều kiện hoặc vòng lặp một cách máy móc. Nếu có cách biểu diễn đơn giản hơn mà vẫn bảo toàn luồng, ưu tiên cách đó.

## 7. Kiểm tra trước khi bàn giao
- [ ] Code có `@startuml`, `@enduml`, start/stop và swimlane đúng chủ thể.
- [ ] Mọi activity kết thúc bằng `;`, mọi khối điều kiện/vòng lặp đóng đúng.
- [ ] Mỗi nhánh điều kiện có nhãn rõ, điều kiện đầy đủ; đúng AND/OR.
- [ ] Tất cả đường đi, kể cả lỗi và vòng lặp, đúng điểm đích trong nguồn; không có đường thoát mới hoặc đường cụt vô tình.
- [ ] Không có activity mồ côi, mũi tên đè khối, đầu nối hở, chữ tràn hoặc cắt nội dung.
- [ ] Chữ đủ lớn, chiều rộng gần mục tiêu, không giới hạn chiều cao, không ép scale.
- [ ] Nếu có CLI: chạy `plantuml -checkonly diagram.puml`, `plantuml -tsvg diagram.puml` (hoặc `java -jar plantuml.jar ...`); xem ảnh render, kiểm tra cả đường nối và nhánh quay lại. Cú pháp hợp lệ không đồng nghĩa bố cục đã đúng.
- [ ] Nếu không có renderer, nói rõ chưa kiểm chứng trực quan và không cam kết kích thước chính xác.

## 8. Đầu ra mặc định
Trả code PlantUML hoàn chỉnh, nhãn tiếng Việt, giữ đúng tên kỹ thuật. Không thêm bảng dài nếu chỉ được yêu cầu code. Nếu sửa kích thước, đường nối hoặc chữ, giữ nguyên nghiệp vụ; nêu rõ bất kỳ thay đổi cấu trúc nào và lý do. Không tuyên bố sửa hết lỗi hiển thị khi chưa xem ảnh render.

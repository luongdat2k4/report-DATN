# Hình 56: Luồng tích hợp mô hình và xử lý phiên mô phỏng

```plantuml
@startuml hinh-56-luong-xu-ly-mo-phong
left to right direction
skinparam shadowing false
skinparam defaultFontName Arial
skinparam componentStyle rectangle
skinparam packageStyle rectangle
skinparam monochrome true
skinparam ArrowThickness 1.2
skinparam roundcorner 8
skinparam packageFontStyle bold

[Web / Trợ lý] as UI

package "simulation-service" as Backend {
  [Kiểm tra quyền, kịch bản\nvà mô hình / engine] as Check
  [Tác vụ nền\nĐang chạy, chuẩn bị dữ liệu] as Worker
  [Kiểm tra, lưu kết quả\nHoàn thành / Thất bại] as Result
}

[AI engine] as AI

UI --> Check : Yêu cầu
Check --> Worker : Hợp lệ, tạo phiên chờ
Check --> UI : Từ chối kèm lý do
Worker --> AI : Suy luận
AI --> Result : Kết quả / lỗi
Worker --> Result : Lỗi tác vụ
UI ..> Result : Hỏi trạng thái / lấy kết quả
@enduml
```

Backend kiểm tra điều kiện, tạo phiên chờ và xử lý ở nền. AI engine trả kết quả để backend kiểm tra, lưu và cập nhật phiên; lỗi được ghi kèm lý do. Giao diện truy vấn trạng thái và lấy kết quả qua backend.

*Hình 56: Luồng tích hợp mô hình và xử lý phiên mô phỏng*.

[Mã PlantUML](hinh-anh/hinh-56-luong-xu-ly-mo-phong.puml). Chưa kiểm tra bố cục bằng ảnh render.

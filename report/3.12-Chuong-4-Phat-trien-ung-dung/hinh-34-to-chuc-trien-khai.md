# Hình 34: Sơ đồ tổ chức triển khai WeatherTwin AI

```plantuml
@startuml hinh-34-to-chuc-trien-khai
left to right direction
skinparam shadowing false
skinparam defaultFontName Arial
skinparam componentStyle rectangle
skinparam packageStyle rectangle
skinparam monochrome true
skinparam ArrowThickness 1.2
skinparam roundcorner 8
skinparam packageFontStyle bold

[Web] as Web
[App Android] as App
[API Gateway] as Gateway

package "Dịch vụ nghiệp vụ" as Services {
  [Tài khoản / Thời tiết / Trợ lý] as Business
  [simulation-service\nMô phỏng] as Simulation
}

database "MongoDB" as DB
[Hazelcast] as Cache
[AI engine] as AI

package "Hạ tầng" as Infrastructure {
  [service-registry] as Registry
  [config-service] as Config
}

Web --> Gateway
App --> Gateway
Gateway --> Services
Services --> DB : Lưu dữ liệu
Business --> Cache : Bộ đệm thời tiết
Simulation --> AI : Suy luận
Gateway ..> Infrastructure
Services ..> Infrastructure : Đăng ký / cấu hình
@enduml
```

Web và app gửi yêu cầu qua API Gateway đến các dịch vụ nghiệp vụ. MongoDB lưu dữ liệu, Hazelcast hỗ trợ bộ đệm thời tiết; dịch vụ mô phỏng gọi AI engine. Nhóm hạ tầng cung cấp đăng ký dịch vụ và cấu hình tập trung qua các liên kết nét đứt.

*Hình 34: Sơ đồ tổ chức triển khai WeatherTwin AI trên web và app*.

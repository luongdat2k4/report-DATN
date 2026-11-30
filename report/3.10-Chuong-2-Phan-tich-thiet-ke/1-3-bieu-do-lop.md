### 1.3. Biểu đồ lớp

Cấu trúc dữ liệu của hệ thống được mô tả bằng biểu đồ lớp, chia thành bốn phần theo miền nghiệp vụ để bảo đảm khả năng đọc: phần tài khoản và thông báo, phần khí tượng và dữ liệu thu thập, phần mô phỏng và mô hình AI, phần hội thoại trợ lý thời tiết. Mỗi lớp chỉ trình bày các trường tiêu biểu trong model của backend, không liệt kê toàn bộ schema. Các quan hệ giữa các collection được xác lập qua mã định danh và trường tham chiếu; MongoDB không áp đặt khóa ngoại cho các quan hệ này.

Phần thứ nhất mô tả miền tài khoản, gồm tài khoản, thông tin đăng nhập, tài khoản mạng xã hội liên kết, mã làm mới phiên, nhật ký thao tác, tùy chọn cá nhân và các lớp phục vụ thông báo. Quan hệ giữa các lớp được thể hiện tại Hình 3.

```mermaid
classDiagram
    class User {
        +String id
        +String fullName
        +String email
        +String phone
        +String organization
        +String avatarUrl
        +String status
        +Boolean emailVerified
        +Boolean phoneVerified
        +List roles
        +Date lastLoginAt
        +Date createdAt
        +String lockReason
    }
    class UserCredential {
        +String userId
        +String passwordHash
        +Date updatedAt
    }
    class SocialAccount {
        +String id
        +String userId
        +String provider
        +String providerUserId
        +String email
    }
    class RefreshToken {
        +String id
        +String userId
        +String tokenHash
        +Date expiresAt
        +Boolean revoked
    }
    class AuditLog {
        +String id
        +String userId
        +String userName
        +String action
        +String targetEntity
        +String targetId
        +String result
        +String errorCode
        +Object before
        +Object after
        +String ipAddress
        +Date createdAt
    }
    class UserPreference {
        +String id
        +List watchedRegionCodes
        +List commuteWindows
        +String defaultRegionCode
        +String language
        +String tempUnit
        +String windUnit
        +String themeMode
        +Object notifications
        +Date updatedAt
    }
    class NotificationSetting {
        +String id
        +String userId
        +String notificationType
        +String channel
        +Boolean enabled
        +String regionCode
    }
    class NotificationEvent {
        +String id
        +String dedupeKey
        +String messageKey
        +Object params
        +String audience
        +String link
        +String createdBy
        +Date expiresAt
    }
    class UserNotification {
        +String id
        +String userId
        +String eventId
        +Boolean isRead
        +Date readAt
        +Boolean deleted
        +String type
    }
    class UserDevice {
        +String id
        +String token
        +String userId
        +String platform
        +String locale
        +String appVersion
        +Date createdAt
        +Date lastSeenAt
    }

    User "1" --> "0..1" UserCredential
    User "1" --> "0..*" SocialAccount
    User "1" --> "0..*" RefreshToken
    User "1" --> "0..*" AuditLog
    User "1" --> "0..1" UserPreference
    User "1" --> "0..*" NotificationSetting
    User "1" --> "0..*" UserNotification
    User "1" --> "0..*" UserDevice
    NotificationEvent "1" --> "0..*" UserNotification
```

**Hình 3: Biểu đồ lớp miền tài khoản và thông báo**

`UserDevice` lưu thiết bị nhận thông báo đẩy qua Firebase Cloud Messaging (FCM), gồm token duy nhất, tài khoản nhận, nền tảng và ngôn ngữ. Một tài khoản có thể đăng ký nhiều thiết bị; mỗi token chỉ gắn với một tài khoản tại một thời điểm. Ứng dụng cập nhật đăng ký khi mở hoặc đăng nhập và hủy đăng ký trước khi đăng xuất. Thiết bị không hoạt động được dọn theo thời hạn lưu trữ cấu hình.

Trong Hình 3, lớp `User` là trung tâm và giữ vai trò xác định danh tính cho các nghiệp vụ khác. Mật khẩu không lưu trong `User` mà tách sang `UserCredential`; tài khoản tạo qua phương thức bên ngoài có thể chưa có bản ghi mật khẩu. `UserPreference` chứa đối tượng cài đặt thông báo tổng quát trong trường `notifications`, còn `NotificationSetting` lưu trạng thái bật hoặc tắt theo từng loại thông báo. Quan hệ giữa `NotificationEvent` và `UserNotification` thể hiện việc một sự kiện có thể được phân phối cho nhiều người dùng; mỗi bản ghi người nhận có trạng thái đọc và ẩn riêng. Trường `isRead` trên biểu đồ là tên được lưu trong MongoDB, ánh xạ từ thuộc tính `read` của model Java. Lớp `AuditLog` lưu ảnh chụp trạng thái trước và sau của đối tượng bị tác động để phục vụ truy vết.

Phần thứ hai mô tả miền khí tượng và dữ liệu thu thập, gồm ranh giới hành chính, cấu hình lớp dữ liệu, các bản ghi thời tiết hiện tại và dự báo theo lưới, dữ liệu biển, bão, sông, cùng các lớp ghi nhận nguồn dữ liệu và lượt thu thập. Quan hệ giữa các lớp được thể hiện tại Hình 4.

```mermaid
classDiagram
    class AdministrativeBoundary {
        +String id
        +String name
        +String level
        +String parentCode
        +Object centroid
        +Object geometry
    }
    class WeatherLayerConfig {
        +String id
        +String unit
        +Integer sortOrder
        +Boolean active
    }
    class RegionWeatherCurrent {
        +String id
        +Date observedAt
        +Object metrics
        +String sourceCode
    }
    class WeatherGridForecast {
        +String id
        +String pointId
        +String kind
        +Date time
        +Object metrics
        +Date issuedAt
    }
    class MarineForecast {
        +String id
        +String provinceCode
        +Date issuedAt
        +List hourly
        +List daily
    }
    class TropicalCyclone {
        +String id
        +String name
        +String category
        +Double maxWindKmh
        +Boolean affectsVietnam
        +List track
        +Object cone
    }
    class RiverStation {
        +String id
        +String name
        +String river
        +String provinceCode
        +Object thresholds
    }
    class RiverDischarge {
        +String id
        +String provinceCode
        +Date issuedAt
        +List daily
    }
    class HourlyForecast {
        +ObjectId id
        +String regionCode
        +Date issuedAt
        +String sourceType
        +Date forecastTime
        +Object metrics
    }
    class ObservedWeatherHistory {
        +ObjectId id
        +Date observedAt
        +Object meta
        +Object metrics
    }
    class ForecastArchive {
        +ObjectId id
        +String regionCode
        +Date issuedAt
        +Date startTime
        +Integer leadHours
        +Object series
    }
    class WeatherDataSource {
        +String id
        +String name
        +String type
        +String connectionMethod
        +String status
        +Date lastSyncAt
    }
    class RawWeatherIngestion {
        +String id
        +String sourceCode
        +String status
        +Date collectedAt
        +String regionCode
        +Date processedAt
    }

    AdministrativeBoundary "1" --> "0..*" RegionWeatherCurrent
    AdministrativeBoundary "1" --> "0..*" HourlyForecast
    AdministrativeBoundary "1" --> "0..*" RiverStation
    RiverStation "1" --> "0..1" RiverDischarge
    WeatherDataSource "1" --> "0..*" RawWeatherIngestion
    ObservedWeatherHistory "0..*" --> "1" AdministrativeBoundary
```

**Hình 4: Biểu đồ lớp miền khí tượng và dữ liệu thu thập**

Hình 4 cho thấy các nhóm dữ liệu được tách theo mục đích sử dụng. `AdministrativeBoundary`, `WeatherLayerConfig`, `RiverStation` và `WeatherDataSource` lưu dữ liệu tham chiếu, cấu hình và danh mục nguồn. `RegionWeatherCurrent`, `WeatherGridForecast`, `MarineForecast`, `TropicalCyclone` và `RiverDischarge` lưu dữ liệu thời tiết được cập nhật theo chu kỳ; cấu trúc khóa và cách ghi của từng loại khác nhau. Bản ghi `RiverDischarge` dùng `id` làm mã trạm, trùng với `RiverStation.id`, đồng thời lưu `provinceCode` để tra cứu theo tỉnh. `HourlyForecast`, `ObservedWeatherHistory` và `ForecastArchive` phục vụ dự báo, tra cứu và đối chiếu. Trong bản ghi quan trắc, mã tỉnh và mã nguồn nằm trong đối tượng `meta`, thời điểm quan trắc là `observedAt`. Bản ghi lưu trữ dự báo giữ thời điểm phát hành, thời điểm bắt đầu và chuỗi giá trị để so sánh về sau với số liệu quan trắc tương ứng.

Phần thứ ba mô tả miền mô phỏng và mô hình AI, gồm vùng khí hậu, kịch bản, phiên chạy, kết quả theo giờ, kết quả đánh giá, phiên bản mô hình và yêu cầu xuất dữ liệu. Quan hệ giữa các lớp được thể hiện tại Hình 5.

```mermaid
classDiagram
    class MeteorologicalZone {
        +String id
        +String name
        +String description
        +List regionCodes
    }
    class SimulationScenario {
        +String id
        +String name
        +String description
        +String createdBy
        +String areaType
        +Object period
        +Object adjustedParams
        +List regionCodes
    }
    class SimulationSession {
        +String id
        +String scenarioId
        +String runBy
        +String status
        +Integer progress
        +String modelVersionId
        +String note
        +Date startedAt
        +Date finishedAt
        +String errorCode
    }
    class SimulationResult {
        +String id
        +String sessionId
        +String regionCode
        +Date forecastHour
        +Object baselineMetrics
        +Object predictedMetrics
        +String baselineSource
    }
    class SimulationEvaluation {
        +String id
        +String sessionId
        +String regionCode
        +Date evalTime
        +String metricType
        +Double predictedValue
        +Double actualValue
        +Double error
    }
    class AiModelVersion {
        +String id
        +String name
        +String version
        +String purpose
        +String status
        +String artifactPath
        +Object metrics
        +Date deployedAt
    }
    class ExportJob {
        +String id
        +String dataset
        +String status
        +Object filterCriteria
        +String requestedBy
        +Long rowCount
        +String fileName
        +Date expiresAt
    }

    MeteorologicalZone "0..1" --> "0..*" SimulationScenario
    SimulationScenario "1" --> "0..*" SimulationSession
    SimulationSession "1" --> "0..*" SimulationResult
    SimulationSession "1" --> "0..*" SimulationEvaluation
    AiModelVersion "1" --> "0..*" SimulationSession
```

**Hình 5: Biểu đồ lớp miền mô phỏng và mô hình AI**

Trong Hình 5, kịch bản và phiên chạy được tách thành hai lớp vì cùng một kịch bản có thể được chạy nhiều lần ở các thời điểm khác nhau. `SimulationScenario` giữ vùng tác động, khoảng thời gian và bộ tham số điều chỉnh; `SimulationSession` giữ trạng thái của từng lần chạy gồm tiến độ, mã mô hình đã dùng, thời điểm bắt đầu và kết thúc, mã lỗi nếu thất bại. Mã mô hình trong phiên cho phép xác định phiên bản đã tạo ra kết quả. `SimulationResult` lưu đường nền và đường dự đoán tại từng giờ, từng tỉnh. `SimulationEvaluation` lưu các cặp giá trị dự đoán và thực tế cùng sai số theo phiên, tỉnh, thời điểm và chỉ số; phần tổng hợp đánh giá được lưu trong phiên để phục vụ việc xem lại.

Phần thứ tư mô tả dữ liệu hội thoại của trợ lý thời tiết và đề xuất mô phỏng chờ xác nhận. Quan hệ giữa các lớp được thể hiện tại Hình 6.

```mermaid
classDiagram
    class User {
        +String id
    }
    class ChatConversation {
        +String id
        +String userId
        +String title
        +String lastIntent
        +String lastTimeScope
        +String lastRegionCode
        +String lastProvinceCode
        +String lastRegionName
        +Map lastAdjustments
        +Integer lastHours
        +Date createdAt
        +Date updatedAt
    }
    class ChatMessage {
        +String id
        +String conversationId
        +String role
        +String content
        +String intent
        +Map metadata
        +Date createdAt
    }
    class PendingSimulationAction {
        +String actionType
        +String status
        +String scenarioName
        +String targetType
        +String regionCode
        +String regionName
        +Integer horizonHours
        +Map modifications
        +String scenarioId
        +String sessionId
        +String errorMessage
        +Date resolvedAt
    }
    User "1" --> "0..*" ChatConversation
    ChatConversation "1" --> "0..*" ChatMessage
    ChatMessage "1" *-- "0..1" PendingSimulationAction
```

**Hình 6: Biểu đồ lớp miền hội thoại trợ lý thời tiết**

`ChatConversation` lưu chủ sở hữu, tiêu đề và ngữ cảnh cho lượt trao đổi tiếp theo. `ChatMessage` lưu nội dung của người dùng hoặc trợ lý, ý định nhận diện và thông tin tham chiếu của phản hồi. Hai lớp được lưu trong các collection `chat_conversations` và `chat_messages`. `PendingSimulationAction` là đối tượng nhúng trong tin nhắn đề xuất, không phải collection riêng; đối tượng này lưu thông số chờ xác nhận, trạng thái xử lý và mã kịch bản, mã phiên nếu đã tạo.

Đề xuất mới có trạng thái `PENDING`; sau xử lý có thể là `CANCELLED`, `CONFIRMED` hoặc `FAILED`. `CONFIRMED` ghi nhận yêu cầu đã được thực thi, không đồng nghĩa phiên mô phỏng đã hoàn tất; trạng thái thực tế của phiên được theo dõi tại nghiệp vụ mô phỏng. Hội thoại liên kết với `User` qua `userId`; mọi thao tác đọc, gửi tin, xác nhận và xóa đều kiểm tra chủ sở hữu. Lịch sử áp dụng thời hạn bảy ngày: tin nhắn tính từ `createdAt`, hội thoại tính từ `updatedAt`. TTL của MongoDB dọn dữ liệu nền, không bảo đảm xóa đúng tức thời tại mốc hết hạn. Người dùng có thể chủ động xóa hội thoại và các tin nhắn thuộc hội thoại đó.

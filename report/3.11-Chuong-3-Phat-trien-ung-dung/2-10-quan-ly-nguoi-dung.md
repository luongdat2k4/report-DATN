### 3.11. Phát triển chức năng quản lý người dùng và nhật ký thao tác

#### 1. Mục đích

Chức năng này cho phép quản trị viên quản lý tài khoản của toàn hệ thống và tra cứu nhật ký thao tác. Quản trị viên có thể tìm kiếm, lọc, tạo tài khoản, gán lại vai trò, khóa hoặc mở khóa tài khoản kèm lý do, và xem ảnh chụp trạng thái trước và sau của mỗi thao tác. Chức năng phục vụ quản trị viên; người dùng thường chỉ xem được nhật ký do chính mình thực hiện.

#### 2. Công nghệ và kiến trúc áp dụng

Phía giao diện, trang `AdminPage` có bốn thẻ: người dùng, vai trò, nhật ký và thông báo hệ thống. Thẻ người dùng dùng `UsersTab`, `UserCreateDialog`, `UserRolesDialog`, `UserStatusDialog`, `UserDetailDialog`; thẻ nhật ký dùng `AuditTab`, `AuditDetail`; thẻ vai trò dùng `RolesTab`. Dữ liệu lấy qua `adminApi`, riêng nhật ký cá nhân lấy qua `authApi.myAuditLogs`. Phía máy chủ, `AdminController` tiếp nhận yêu cầu; `AdminUserServiceImpl` thực hiện tìm kiếm, tạo, đổi vai trò và đổi trạng thái; `AuditLogServiceImpl` ghi và tra cứu `audit_logs`; `TokenServiceImpl.revokeAll` thu hồi mọi phiên khi khóa tài khoản.

#### 3. Quy trình hoạt động

Giao diện gọi `GET /api/v1/auth/admin/users` với từ khóa, vai trò, trạng thái, tham số sắp xếp và phân trang; dịch vụ đối chiếu lại vai trò và trạng thái của người gọi trong cơ sở dữ liệu trước khi tìm kiếm, sau đó trả về danh sách kèm các tài khoản mạng xã hội đã liên kết. Khi đổi vai trò, giao diện gọi `PUT /api/v1/auth/admin/users/{id}/roles`; dịch vụ kiểm tra quy tắc tự gỡ quyền, cập nhật vai trò, kiểm tra lại số quản trị viên hoạt động và hoàn tác nếu vi phạm. Khi khóa hoặc mở khóa, giao diện gọi `PUT /api/v1/auth/admin/users/{id}/status`; dịch vụ kiểm tra quy tắc tự khóa, kiểm tra còn ít nhất một quản trị viên hoạt động cả trước và sau khi ghi, thu hồi toàn bộ mã làm mới nếu chuyển sang khóa, rồi ghi nhật ký. Thẻ nhật ký gọi `GET /api/v1/auth/admin/audit-logs` với bộ lọc hành động, kết quả, người thực hiện và khoảng thời gian; người dùng thường gọi `GET /api/v1/auth/me/audit-logs` và dịch vụ cố định điều kiện người thực hiện là chính người gọi.

#### 4. Giao diện

![Giao diện quản lý người dùng](hinh-anh/hinh-34-quan-ly-nguoi-dung.png)

**Hình 52: Giao diện quản lý người dùng**

![Giao diện nhật ký thao tác](hinh-anh/hinh-35-nhat-ky-thao-tac.png)

**Hình 53: Giao diện nhật ký thao tác**

Thẻ người dùng có hàng thẻ thống kê phía trên gồm tổng số tài khoản, số tài khoản theo vai trò, số tài khoản theo trạng thái và số tài khoản mới trong khoảng thời gian cấu hình. Bên dưới là ô tìm kiếm, hai bộ lọc vai trò và trạng thái, nút tạo người dùng và bảng phân trang. Mỗi dòng hiển thị ảnh đại diện, họ tên, thư điện tử, số điện thoại, huy hiệu vai trò, trạng thái và thời điểm đăng nhập gần nhất; menu thao tác gồm xem chi tiết, đổi vai trò, khóa hoặc mở khóa và xem nhật ký của người đó. Hộp thoại khóa tài khoản có ô nhập lý do kèm giới hạn độ dài và cảnh báo rằng mọi phiên đăng nhập sẽ bị thu hồi. Thẻ nhật ký có bộ lọc khoảng ngày, người thực hiện, hành động và kết quả; mỗi dòng mở rộng để hiện bảng so sánh giá trị trước và sau, cùng địa chỉ mạng và trình duyệt.

#### 5. Mã nguồn chính

Lớp `adminApi` gom các thao tác quản trị, trong đó hàm đổi trạng thái nhận thêm lý do và hàm lấy nhật ký dùng chung tham số lọc với trang nhật ký cá nhân.

```javascript
listUsers: (params, { signal } = {}) => axiosClient.get(`${ADMIN}/users`, { params, signal }).then(unwrap),

createUser: (payload) => axiosClient.post(`${ADMIN}/users`, payload).then(unwrap),

updateRoles: (id, roles) => axiosClient.put(`${userPath(id)}/roles`, { roles }).then(unwrap),

updateStatus: (id, status, reason) => axiosClient.put(`${userPath(id)}/status`, { status, reason }).then(unwrap),

auditLogs: (params, { signal } = {}) => axiosClient.get(`${ADMIN}/audit-logs`, { params, signal }).then(unwrap),
```

Bộ điều khiển `AdminController` khai báo các điểm cuối quản trị dưới cùng một đường dẫn gốc, cho thấy toàn bộ nhóm chức năng này dùng chung một cơ chế kiểm tra quyền ở cấp lớp.

```java
@GetMapping("/users")
public ApiResponse<PageResponse<AdminUserResponse>> users(@RequestParam(required = false) String q,
                                                          @RequestParam(required = false) Role role,
                                                          @RequestParam(required = false) UserStatus status,
                                                          @RequestParam(defaultValue = "0") int page,
                                                          @RequestParam(required = false) Integer size,
                                                          @RequestParam(required = false) String sort) {
    return ApiResponse.ok(adminUserService.listUsers(q, role, status, page, size, sort));
}

@PutMapping("/users/{id}/roles")
public ApiResponse<AdminUserResponse> updateRoles(@AuthenticationPrincipal JwtUserPrincipal principal,
                                                  @PathVariable String id,
                                                  @Valid @RequestBody UpdateUserRolesRequest request) {
    return ok("admin.user.rolesUpdated", adminUserService.updateRoles(principal.userId(), id, request));
}

@PutMapping("/users/{id}/status")
public ApiResponse<AdminUserResponse> updateStatus(@AuthenticationPrincipal JwtUserPrincipal principal,
                                                   @PathVariable String id,
                                                   @Valid @RequestBody UpdateUserStatusRequest request) {
    String code = request.status() == UserStatus.LOCKED ? "admin.user.locked" : "admin.user.unlocked";
    return ok(code, adminUserService.updateStatus(principal.userId(), id, request));
}
```

Lớp `AdminUserServiceImpl.updateStatus` kiểm tra lý do, kiểm tra tự khóa, kiểm tra còn quản trị viên hoạt động, cập nhật trạng thái, kiểm tra lại sau khi ghi và thu hồi phiên nếu khóa.

```java
String reason = StringUtils.hasText(req.reason()) ? req.reason().trim() : null;
if (reason != null && reason.length() > cfg.getMaxLockReasonLength()) {
    throw AppException.badRequest("admin.reason.size", cfg.getMaxLockReasonLength());
}
User target = findUser(userId);
UserStatus newStatus = req.status();
if (target.getStatus() == newStatus) {
    return toResponse(target);
}
boolean locking = newStatus == UserStatus.LOCKED;

if (locking && target.getId().equals(adminId)) {
    throw rejected(audit, AppException.badRequest("admin.self.lock"));
}
boolean locksActiveAdmin = locking && target.getStatus() == UserStatus.ACTIVE && target.hasRole(Role.ADMIN);
if (locksActiveAdmin && userRepository.countActiveWithRole(Role.ADMIN) <= 1) {
    throw rejected(audit, AppException.conflict(LAST_ADMIN));
}

Instant now = Instant.now();
User updated = userRepository.updateStatus(userId, newStatus, reason, adminId, now)
        .orElseThrow(() -> AppException.notFound(USER_NOT_FOUND));
if (locksActiveAdmin && userRepository.countActiveWithRole(Role.ADMIN) == 0) {
    // Thao tác đồng thời đã khóa ADMIN cuối cùng: mở lại tài khoản vừa khóa.
    userRepository.updateStatus(userId, UserStatus.ACTIVE, null, adminId, Instant.now());
    throw rejected(audit, AppException.conflict(LAST_ADMIN));
}
if (locking) {
    // Chặn làm mới token ngay: mọi phiên của tài khoản bị khóa phải đăng nhập lại (và sẽ bị từ chối).
    tokenService.revokeAll(userId);
}

auditLogService.record(audit.success().build());
return toResponse(updated);
```

Việc kiểm tra lại sau khi ghi là cần thiết vì cơ sở dữ liệu chạy một máy chủ không có giao dịch; nếu hai quản trị viên đồng thời khóa hai tài khoản quản trị cuối cùng, một trong hai thao tác sẽ bị hoàn tác.

Hàm tra cứu nhật ký cá nhân cố định điều kiện người thực hiện, không nhận tham số lọc theo người khác, nhờ đó không thể dùng đường dẫn này để đọc nhật ký của người khác.

```java
public PageResponse<AuditLogResponse> searchOwn(String userId, AuditAction action, String from, String to, int page,
                                                Integer size) {
    if (!StringUtils.hasText(userId)) {
        throw AppException.unauthorized("error.unauthorized");
    }
    // Cố định người thực hiện = chính người gọi; không nhận q / result để không lộ nhật ký của người khác.
    return search(action, null, userId.trim(), null, from, to, page, size);
}
```

Giao diện nhật ký của quản trị viên dùng cùng bộ tham số với nhật ký cá nhân nhưng có thêm điều kiện người thực hiện và từ khóa tìm kiếm.

```javascript
const logs = useAdminQuery(adminApi.auditLogs, {
  ...dateRangeParams(range),
  q: search || undefined,
  userId: user?.id || undefined,
  action: action === FILTER_ALL ? undefined : action,
  result: result === FILTER_ALL ? undefined : result,
  page: Math.floor(page.first / page.rows),
  size: page.rows,
});
```

#### 6. Kết quả và đánh giá

Chức năng quản lý người dùng và nhật ký đã chạy được với tìm kiếm không phân biệt dấu, lọc theo vai trò và trạng thái, tạo tài khoản, đổi vai trò, khóa và mở khóa kèm lý do, cùng tra cứu nhật ký theo bốn tiêu chí. Các trường hợp đã kiểm thử gồm: tự gỡ quyền quản trị, khóa quản trị viên cuối cùng, tự khóa tài khoản, lý do vượt độ dài, khoảng thời gian sai, từ khóa quá dài, mã thông báo hết hạn và tài khoản đã bị gỡ quyền nhưng mã thông báo còn hạn. Hạn chế là nhật ký chỉ lưu ảnh chụp trước và sau của một số trường được chọn chứ không lưu toàn bộ tài liệu, nên với thay đổi lớn thì khó dựng lại đầy đủ trạng thái cũ; ngoài ra chưa có chức năng xuất nhật ký ra tệp để lưu trữ dài hạn.

### 3.2. Phát triển chức năng đăng ký tài khoản

#### 1. Mục đích

Chức năng đăng ký cho phép khách tạo tài khoản mới bằng thư điện tử, kèm số điện thoại tùy chọn, để sử dụng các tính năng cần danh tính như lưu địa điểm yêu thích, nhận thông báo và tham gia mô phỏng. Chức năng do dịch vụ tài khoản đảm nhận, không yêu cầu xác thực trước và luôn gán vai trò người dùng cho tài khoản mới.

#### 2. Công nghệ và kiến trúc áp dụng

Phía giao diện dùng thành phần `RegisterForm` trong `pages/auth/components`, được `RegisterPage` bọc trong khung `auth-card` dùng chung với trang đăng nhập. Biểu mẫu được kiểm tra bằng hàm `validateRegister` trong `utils/validators` trước khi gọi dịch vụ; lời gọi đi qua `authApi.register` và `axiosClient`. Phía máy chủ, yêu cầu đi qua `api-gateway` tới `AuthController`, xuống `AuthServiceImpl`, rồi tới `UserRepository` và `UserCredentialRepository` trên cơ sở dữ liệu `weather_auth_db`. Mật khẩu được băm bằng `PasswordEncoder` của Spring Security, cặp mã thông báo do `TokenServiceImpl` cấp, nhật ký do `AuditLogServiceImpl` ghi.

#### 3. Quy trình hoạt động

Giao diện gửi `POST /api/v1/auth/register` với nội dung gồm họ tên, thư điện tử, số điện thoại, tổ chức, mật khẩu và xác nhận mật khẩu. Cổng vào chung nhận diện đường dẫn công khai theo cấu hình `public-paths`, không kiểm tra mã thông báo và chuyển tiếp yêu cầu tới `AUTHEN-SERVICE` thông qua máy chủ định danh. Dịch vụ kiểm tra hai lần mật khẩu trùng nhau, chuẩn hóa thư điện tử về chữ thường và số điện thoại về dạng có mã quốc gia, kiểm tra trùng lặp trên hai trường định danh, băm mật khẩu, ghi tài khoản vào bộ sưu tập `users`, ghi thông tin đăng nhập vào `user_credentials`, cấp cặp mã thông báo, ghi nhật ký `REGISTER` và trả về mã `201` kèm thông tin tài khoản. Nếu bước ghi thông tin đăng nhập thất bại, dịch vụ xóa tài khoản vừa tạo để không để lại bản ghi thiếu mật khẩu.

#### 4. Giao diện

![Giao diện đăng ký tài khoản](hinh-anh/hinh-18-dang-ky-tai-khoan.png)

**Hình 36: Giao diện đăng ký tài khoản**

Màn hình đăng ký gồm một thẻ trung tâm với tiêu đề, dòng liên kết chuyển sang trang đăng nhập và biểu mẫu một cột. Các trường lần lượt là họ tên, thư điện tử, số điện thoại, tổ chức công tác, mật khẩu và xác nhận mật khẩu. Dưới trường mật khẩu là danh sách ba quy tắc gợi ý về độ dài, chữ cái và chữ số; cuối biểu mẫu là ô đánh dấu đồng ý điều khoản và nút gửi. Khi người dùng bấm gửi, các trường sai được đánh dấu viền đỏ kèm thông điệp ngay dưới trường tương ứng; khi máy chủ trả về lỗi trùng định danh, thông điệp được gắn vào đúng trường thư điện tử hoặc số điện thoại thay vì hiển thị chung một dòng.

#### 5. Mã nguồn chính

Đoạn mã dưới đây là hàm xử lý gửi biểu mẫu trong thành phần `RegisterForm`, nơi giao diện kiểm tra dữ liệu, loại bỏ trường đánh dấu điều khoản khỏi nội dung gửi đi và chuẩn hóa các trường văn bản trước khi gọi lớp xác thực.

```javascript
const handleSubmit = async (e) => {
  e.preventDefault();
  const v = validateRegister(form);
  setErrors(v);
  if (Object.keys(v).length) return;

  setLoading(true);
  try {
    const { acceptTerms, ...payload } = form;
    const user = await register({
      ...payload,
      fullName: payload.fullName.trim(),
      email: payload.email.trim(),
      phone: payload.phone.trim() || null,
      organization: payload.organization.trim() || null,
    });
    toast.success(t('register.success', { name: user.fullName }));
    onSuccess?.(user);
  } catch (err) {
    setErrors(getFieldErrors(err));
    toast.error(getErrorMessage(err, t('register.failed')));
  } finally {
    setLoading(false);
  }
};
```

Hàm trên cho thấy giao diện không gửi yêu cầu khi còn lỗi cục bộ, và các trường để trống có thể chọn như số điện thoại hay tổ chức được chuyển thành `null` để máy chủ phân biệt với chuỗi rỗng. Hàm `getFieldErrors` đọc danh sách lỗi theo trường từ phản hồi `400` và gắn lại vào biểu mẫu.

Tiếp theo là điểm tiếp nhận yêu cầu trong `AuthController`; phương thức này chỉ chuyển tiếp dữ liệu đã được kiểm tra bằng ràng buộc khai báo xuống lớp nghiệp vụ và trả về mã `201`.

```java
@PostMapping("/register")
@ResponseStatus(HttpStatus.CREATED)
public ApiResponse<AuthResponse> register(@Valid @RequestBody RegisterRequest request) {
    return ok("auth.register.success", authService.register(request));
}
```

Lớp `AuthServiceImpl` thực hiện toàn bộ nghiệp vụ đăng ký. Đoạn mã dưới đây là phần kiểm tra trùng lặp, ghi tài khoản, ghi thông tin đăng nhập và bù trừ khi bước thứ hai thất bại.

```java
String email = req.email().trim().toLowerCase();
String phone = PhoneUtils.normalize(req.phone());

if (userRepository.existsByEmail(email)) {
    throw AppException.conflict(MongoErrorUtils.EMAIL_IN_USE);
}
if (phone != null && userRepository.existsByPhone(phone)) {
    throw AppException.conflict(MongoErrorUtils.PHONE_IN_USE);
}

String passwordHash = passwordEncoder.encode(req.password());
Instant now = Instant.now();
User user = userMapper.toNewUser(req, email, phone, now);
try {
    // Hai request đăng ký đồng thời cùng email: unique index chặn request thứ hai.
    user = userRepository.insert(user);
} catch (DuplicateKeyException e) {
    throw MongoErrorUtils.userConflict(e);
}

try {
    credentialRepository.insert(UserCredential.builder()
            .userId(user.getId())
            .passwordHash(passwordHash)
            .updatedAt(now)
            .build());
} catch (RuntimeException e) {
    // Bù trừ thủ công thay cho rollback: không để lại user không có mật khẩu.
    userRepository.deleteById(user.getId());
    throw e;
}

AuthResponse auth = tokenService.issueTokens(user);
```

Hai điểm đáng chú ý trong đoạn mã trên là việc dựa vào chỉ mục duy nhất để chặn trường hợp hai yêu cầu đồng thời cùng định danh, và việc bù trừ thủ công thay cho giao dịch vì MongoDB chạy ở chế độ một máy chủ không hỗ trợ giao dịch nhiều bộ sưu tập trong cấu hình của hệ thống.

#### 6. Kết quả và đánh giá

Chức năng đăng ký đã chạy được với thư điện tử là định danh bắt buộc, số điện thoại là tùy chọn, tự động đăng nhập sau khi tạo tài khoản và ghi nhật ký đầy đủ. Các trường hợp đã kiểm thử gồm: đăng ký hợp lệ chỉ với thư điện tử, đăng ký hợp lệ kèm số điện thoại, hai lần nhập mật khẩu khác nhau, thư điện tử sai định dạng, thư điện tử đã tồn tại, số điện thoại đã tồn tại và hai yêu cầu đồng thời cùng thư điện tử. Hạn chế còn lại là hệ thống chưa gửi thư xác thực sau khi đăng ký, nên trạng thái xác thực thư điện tử chỉ được đặt khi người dùng đăng nhập bằng Google hoặc Microsoft; ngoài ra chưa có giới hạn tần suất gửi yêu cầu đăng ký từ cùng một địa chỉ mạng.

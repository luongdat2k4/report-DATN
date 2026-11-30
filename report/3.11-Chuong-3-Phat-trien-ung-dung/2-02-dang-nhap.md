### 3.3. Phát triển chức năng đăng nhập và cấp lại phiên

#### 1. Mục đích

Chức năng đăng nhập xác thực danh tính và cấp cặp mã thông báo cho người dùng, đồng thời duy trì phiên làm việc khi mã truy cập hết hạn mà không buộc người dùng nhập lại mật khẩu. Chức năng phục vụ cả bốn nhóm tác nhân, trong đó khách chỉ dùng để chuyển sang trạng thái đã đăng nhập, còn ba vai trò còn lại dùng để mở các chức năng theo quyền.

#### 2. Công nghệ và kiến trúc áp dụng

Trang đăng nhập dùng `LoginPage` với hai thẻ `TabView`: thẻ mật khẩu dùng `PasswordLoginForm`, thẻ mã xác thực dùng `PhoneOtpForm`; phía trên hai thẻ là `SocialLoginButtons` và `AuthDivider`. Trạng thái đăng nhập được giữ trong `AuthContext`, mã thông báo lưu qua `tokenStorage`, mọi lời gọi API đi qua `axiosClient`. Phía máy chủ, `AuthController` tiếp nhận yêu cầu, `AuthServiceImpl` kiểm tra thông tin, `TokenServiceImpl` cấp và làm mới mã thông báo, `RefreshTokenRepository` lưu bản băm của mã làm mới, `AuditLogServiceImpl` ghi nhật ký cho cả lần thành công và thất bại.

#### 3. Quy trình hoạt động

Giao diện gọi `GET /api/v1/auth/providers` để biết nhà cung cấp đăng nhập bên thứ ba nào đang bật, sau đó gửi `POST /api/v1/auth/login` với định danh và mật khẩu. Dịch vụ phân biệt định danh là thư điện tử hay số điện thoại, tra tài khoản, so khớp mật khẩu đã băm, kiểm tra trạng thái tài khoản, cập nhật thời điểm đăng nhập gần nhất, cấp mã truy cập và mã làm mới, rồi ghi nhật ký. Khi mã truy cập hết hạn, bộ chặn phản hồi của `axiosClient` tự gửi `POST /api/v1/auth/refresh`; dịch vụ băm mã làm mới, chuyển trạng thái thu hồi theo cơ chế quay vòng, cấp cặp mã mới và trả về. Nếu mã làm mới đã bị dùng lại ngoài thời gian ân hạn, hệ thống thu hồi toàn bộ phiên của người dùng và yêu cầu đăng nhập lại. Hai phương thức còn lại là mã xác thực qua `POST /api/v1/auth/otp/send` và `POST /api/v1/auth/otp/verify`, cùng đăng nhập bên thứ ba qua đường dẫn chuyển hướng `/api/v1/auth/oauth2/authorization/{provider}`.

#### 4. Giao diện

![Giao diện đăng nhập bằng mật khẩu](hinh-anh/hinh-19-dang-nhap-mat-khau.png)

**Hình 37: Giao diện đăng nhập bằng mật khẩu**

![Giao diện đăng nhập bằng mã xác thực](hinh-anh/hinh-20-dang-nhap-ma-xac-thuc.png)

**Hình 38: Giao diện đăng nhập bằng mã xác thực**

Màn hình đăng nhập gồm tiêu đề, dòng liên kết sang trang đăng ký, hai nút đăng nhập bằng Google và Microsoft, đường phân cách có chữ "hoặc đăng nhập bằng", và hai thẻ chuyển đổi giữa mật khẩu và mã xác thực. Thẻ mật khẩu có trường định danh nhận cả thư điện tử và số điện thoại, trường mật khẩu có nút hiện hoặc ẩn nội dung, liên kết quên mật khẩu và nút đăng nhập. Thẻ mã xác thực gồm trường số điện thoại, nút gửi mã, ô nhập sáu chữ số và nút xác nhận; sau khi gửi mã, nút gửi chuyển sang trạng thái đếm ngược để tránh gửi lặp. Khi đăng nhập thành công, giao diện hiển thị thông báo chào mừng kèm tên người dùng và chuyển tới trang trước đó nếu có, hoặc về trang bản đồ nếu không.

#### 5. Mã nguồn chính

Hàm gửi biểu mẫu trong `PasswordLoginForm` cho thấy giao diện chỉ chuyển sang trạng thái đang tải sau khi dữ liệu hợp lệ và hiển thị lỗi từ máy chủ qua thông báo dùng chung.

```javascript
const handleSubmit = async (e) => {
  e.preventDefault();
  const v = validateLogin(form);
  setErrors(v);
  if (Object.keys(v).length) return;

  setLoading(true);
  try {
    const user = await login(form.identifier.trim(), form.password);
    toast.success(t('passwordLogin.welcomeBack', { name: user.fullName }));
    onSuccess?.(user);
  } catch (err) {
    toast.error(getErrorMessage(err));
  } finally {
    setLoading(false);
  }
};
```

Đoạn mã tiếp theo nằm trong `axiosClient`, xử lý trường hợp mã truy cập hết hạn. Bộ chặn chỉ thử làm mới một lần cho mỗi yêu cầu, gộp nhiều yêu cầu đồng thời vào một lời gọi làm mới duy nhất và phân biệt lỗi hết hạn với lỗi không đủ quyền.

```javascript
let refreshPromise = null;

function refreshTokens() {
  if (!refreshPromise) {
    refreshPromise = axios
      .post(`${ENV.API_BASE_URL}/auth/refresh`, { refreshToken: tokenStorage.getRefreshToken() })
      .then((res) => {
        const data = res.data.data;
        tokenStorage.save(data);
        return data;
      })
      .finally(() => {
        refreshPromise = null;
      });
  }
  return refreshPromise;
}
```

Việc dùng một lời hứa dùng chung là điểm then chốt: khi trang bản đồ tải đồng thời cấu hình, ranh giới và dữ liệu lớp, một mã truy cập hết hạn sẽ không tạo ra ba lời gọi làm mới song song, tránh trường hợp mã làm mới bị quay vòng hai lần và bị coi là dùng lại.

Phía máy chủ, `AuthServiceImpl` kiểm tra mật khẩu trước rồi mới kiểm tra trạng thái tài khoản, nhờ đó không tiết lộ tài khoản đang bị khóa cho người không biết mật khẩu.

```java
private AuthResponse authenticate(User user, String password) {
    if (user == null) {
        throw AppException.unauthorized(INVALID_CREDENTIALS);
    }
    UserCredential credential = credentialRepository.findById(user.getId())
            .orElseThrow(() -> AppException.unauthorized(INVALID_CREDENTIALS));

    if (!passwordEncoder.matches(password, credential.getPasswordHash())) {
        throw AppException.unauthorized(INVALID_CREDENTIALS);
    }
    // Chỉ báo "bị khóa" khi đã đúng mật khẩu: không để lộ trạng thái tài khoản cho người không biết mật khẩu.
    if (user.getStatus() != UserStatus.ACTIVE) {
        throw AppException.unauthorized("auth.account.locked");
    }
    Instant now = Instant.now();
    userRepository.updateLastLoginAt(user.getId(), now);
    user.setLastLoginAt(now);
    return tokenService.issueTokens(user);
}
```

Cuối cùng, `TokenServiceImpl.refresh` dùng thao tác chuyển trạng thái nguyên tử để chỉ một yêu cầu thắng được việc quay vòng mã làm mới; các yêu cầu song song trong khoảng ân hạn được cấp mã mới thay vì bị coi là tấn công.

```java
public AuthResponse refresh(String rawRefreshToken) {
    String hash = HashUtils.sha256(rawRefreshToken);
    Instant now = Instant.now();

    // Chỉ một request thắng được việc chuyển revoked false -> true, request đồng thời còn lại bị coi là reuse.
    RefreshToken token = refreshTokenRepository.rotate(hash, now).orElse(null);

    if (token == null) {
        RefreshToken existing = refreshTokenRepository.findByTokenHash(hash)
                .orElseThrow(() -> AppException.unauthorized("auth.refreshToken.invalid"));
        if (isLocked(existing.getUserId())) {
            throw AppException.unauthorized(ACCOUNT_LOCKED);
        }
        if (existing.isRevoked() && existing.getRotatedAt() != null
                && existing.getRotatedAt().plus(appProperties.getAuth().getRefreshRotationGrace()).isAfter(now)
                && existing.getExpiresAt().isAfter(now)) {
            return issueTokensForActiveUser(existing.getUserId());
        }
        if (existing.isRevoked()) {
            log.warn("Phát hiện refresh token đã thu hồi được dùng lại, userId={}", existing.getUserId());
            revokeAll(existing.getUserId());
            throw AppException.unauthorized("auth.session.invalid");
        }
        throw AppException.unauthorized("auth.session.expired");
    }

    return issueTokensForActiveUser(token.getUserId());
}
```

#### 6. Kết quả và đánh giá

Chức năng đăng nhập đã chạy được với ba phương thức, tự động làm mới phiên khi mã truy cập hết hạn và điều hướng theo vai trò sau khi đăng nhập. Các trường hợp đã kiểm thử gồm: đăng nhập đúng bằng thư điện tử, đăng nhập đúng bằng số điện thoại, sai mật khẩu, tài khoản bị khóa, mã xác thực hết hiệu lực, làm mới phiên thành công, làm mới bằng mã đã thu hồi và nhiều yêu cầu đồng thời cùng hết hạn. Hạn chế là chức năng quên mật khẩu hiện chỉ hiển thị thông báo sẽ bổ sung, chưa có luồng đặt lại mật khẩu qua thư; ngoài ra hệ thống chưa giới hạn số lần nhập sai theo tài khoản hoặc theo địa chỉ mạng, nên chỉ có thể phát hiện dấu hiệu dò mật khẩu qua nhật ký đăng nhập thất bại.

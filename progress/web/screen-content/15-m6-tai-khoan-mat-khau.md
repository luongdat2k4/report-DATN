# 15 - M6 Thông tin tài khoản và đổi mật khẩu

## Quy chuẩn visual

Tone sáng, sạch, hiện đại, dạng dashboard nghiệp vụ khí tượng. Font chính **Be Vietnam Pro**, fallback **Inter** hoặc `system-ui`. Nền app `#F7FAFC`, panel/card/form `#FFFFFF`, nền phụ `#EEF6F8`, viền `#DCE7EF`, chữ chính `#102A43`, chữ phụ `#627D98`, muted `#9FB3C8`, primary `#0EA5A4`, secondary `#2563EB`, success `#16A34A`, warning `#F59E0B`, danger `#DC2626`, info `#0284C7`. Radius tối đa 8px, spacing chính 16px/24px. Không đổi palette giữa các màn.

## Mục tiêu

Cho người dùng cập nhật thông tin cá nhân và đổi mật khẩu tài khoản.

## Frame

| Frame | Kích thước |
| --- | --- |
| `M6 / Desktop / Thông tin tài khoản` | 1440 x 1024 |
| `M6 / Desktop / Đổi mật khẩu` | 1440 x 1024 |

## App shell áp dụng

Màn này phải nằm trong `App Shell / Desktop / Default`.

| Thành phần shell | Thiết lập |
| --- | --- |
| Active sidebar item | Tài khoản |
| Topbar title | Tài khoản |
| Topbar search | Tìm cài đặt hoặc thông báo |
| Content subnav | Tabs: Thông tin active ở frame thông tin, Đổi mật khẩu active ở frame đổi mật khẩu, Tùy chọn, Thông báo |
| Liên kết chính | Tab Tùy chọn và Thông báo mở các frame trong `16-m6-tuy-chon-thong-bao.md`; sidebar Quản trị mở `M6 / Desktop / Quản lý người dùng` nếu có quyền |

## Layout

| Khu vực | Nội dung |
| --- | --- |
| App shell | Giữ nguyên topbar 64px và sidebar 248px của `01-app-shell.md` |
| Page header | Tài khoản |
| Tabs trong content | Thông tin, Đổi mật khẩu, Tùy chọn, Thông báo |
| Form panel | Nội dung của tab active |
| Feedback | Error text dưới field, toast thành công trong App Shell hiện tại |

## Thông tin tài khoản

| Field | UI |
| --- | --- |
| Họ tên | Text input |
| Email | Text input + trạng thái xác thực |
| Số điện thoại | Text input |
| Đơn vị công tác | Text input |
| Vai trò hiện tại | Readonly badge |
| Lưu | Button primary |

Copy:

```text
Thông tin tài khoản
Lưu thay đổi
Email này đã tồn tại trong hệ thống
Đã lưu thay đổi
```

## Đổi mật khẩu

Fields:

```text
Mật khẩu hiện tại
Mật khẩu mới
Xác nhận mật khẩu mới
Cập nhật mật khẩu
```

Checklist:

```text
Tối thiểu 8 ký tự
Có chữ hoa và chữ thường
Có số hoặc ký tự đặc biệt
Không trùng mật khẩu hiện tại
```

## States

| State | Copy |
| --- | --- |
| Sai mật khẩu | Mật khẩu hiện tại không đúng |
| Mật khẩu yếu | Mật khẩu mới chưa đạt yêu cầu bảo mật |
| Không khớp | Xác nhận mật khẩu không khớp |
| Thành công | Mật khẩu đã được cập nhật |

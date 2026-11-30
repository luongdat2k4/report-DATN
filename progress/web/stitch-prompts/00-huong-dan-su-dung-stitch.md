# 00 - Hướng dẫn dùng bộ prompt Stitch

## Cách dùng

Không đưa toàn bộ file master `thiet-ke-web-digital-twin-weather.md` vào Stitch một lần. Hãy dùng từng file trong thư mục này để gen từng màn hoặc từng nhóm màn hình.

Thứ tự khuyến nghị:

1. `01-app-shell-layout.md`
2. `02-m1-ban-do-thoi-tiet.md`
3. `03-m2-du-bao-theo-vi-tri.md`
4. `04-m3-mo-phong-what-if.md`
5. `05-m5-du-lieu-va-ai.md`
6. `06-m6-nguoi-dung-cai-dat.md`
7. `07-mobile-responsive.md`

## Guardrails luôn dán kèm

```text
Bắt buộc không để bất kỳ text, card, bảng, popup, button, header, sidebar hoặc panel nào chồng lên nhau.
Dùng Auto Layout hoặc grid rõ ràng cho mọi container.
Mỗi section cách nhau tối thiểu 16px.
Mỗi card/panel có padding tối thiểu 16px.
Text tiếng Việt dài phải wrap tối đa 2 dòng hoặc truncate + tooltip.
Bảng dữ liệu phải có container cố định, pagination hoặc scroll nội bộ.
Không cố nhét nhiều màn hình vào một frame.
Nếu không đủ không gian, giảm số dòng dữ liệu mẫu và dùng empty state.
```

## Cách sửa khi Stitch vẫn bị chồng layout

Nếu màn hình bị đè nhau, hãy gen lại với prompt ngắn hơn:

```text
Chỉ thiết kế màn hình [tên màn hình] desktop 1440x1024.
Không thiết kế màn hình khác.
Chỉ hiển thị dữ liệu mẫu tối đa 5 dòng.
Dùng header 64px, sidebar 248px, content area nằm bên phải sidebar và dưới header.
Không để component nào overlap.
```


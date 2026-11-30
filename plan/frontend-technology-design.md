# Tài liệu thiết kế frontend web

## 1. Mục tiêu

Tài liệu này mô tả định hướng thiết kế và triển khai frontend cho ứng dụng web sử dụng các công nghệ chính:

- Vue 3
- TypeScript
- Tailwind CSS
- Iconify

Mục tiêu của frontend là tạo ra một ứng dụng dễ bảo trì, dễ mở rộng, có trải nghiệm người dùng nhất quán và có cấu trúc mã nguồn rõ ràng cho nhóm phát triển.

## 2. Vị trí cài đặt mã nguồn

Mã nguồn frontend sẽ được cài đặt và phát triển trong thư mục:

```txt
E:\DoAn\web
```

Tất cả file cấu hình, source code, package và tài nguyên frontend nên nằm trong thư mục này để tách biệt với tài liệu thiết kế, file Figma và các phần khác của dự án.

Ví dụ các file/thư mục chính sau khi khởi tạo dự án:

```txt
E:\DoAn\web
  package.json
  index.html
  vite.config.ts
  tsconfig.json
  tailwind.config.ts
  postcss.config.js
  src/
```

## 3. Công nghệ sử dụng

### 3.1. Vue 3

Vue 3 được sử dụng làm framework frontend chính.

Khuyến nghị sử dụng:

- Composition API cho logic component.
- Single File Component với định dạng `.vue`.
- `<script setup lang="ts">` để code ngắn gọn và type-safe.
- Component nhỏ, có trách nhiệm rõ ràng.

Ví dụ component:

```vue
<script setup lang="ts">
type Props = {
  title: string
  loading?: boolean
}

defineProps<Props>()
</script>

<template>
  <section class="rounded-md border border-slate-200 bg-white p-4">
    <h2 class="text-base font-semibold text-slate-900">
      {{ title }}
    </h2>
  </section>
</template>
```

### 3.2. TypeScript

TypeScript được dùng để tăng độ an toàn khi phát triển, giảm lỗi runtime và giúp code dễ đọc hơn.

Nguyên tắc sử dụng:

- Khai báo type cho props, emits, form data, mock data và store state.
- Hạn chế dùng `any`; chỉ dùng khi bắt buộc và cần có lý do rõ ràng.
- Tách các type dùng chung vào thư mục `types`.
- Sử dụng interface/type theo mục đích rõ ràng.

Ví dụ:

```ts
export type User = {
  id: string
  name: string
  email: string
  role: 'admin' | 'user'
}
```

### 3.3. Tailwind CSS

Tailwind CSS được dùng làm utility-first CSS framework để xây dựng giao diện nhanh, nhất quán và dễ tùy biến.

Nguyên tắc sử dụng:

- Ưu tiên utility class thay vì viết CSS riêng lẻ.
- Định nghĩa design token trong `tailwind.config.ts`.
- Dùng component class chỉ khi pattern lặp lại nhiều lần.
- Không viết class quá dài nếu có thể tách thành component.

Nên quản lý các giá trị chính:

- Màu sắc
- Font size
- Spacing
- Border radius
- Shadow
- Breakpoint

Ví dụ cấu hình:

```ts
import type { Config } from 'tailwindcss'

export default {
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#eff6ff',
          500: '#3b82f6',
          700: '#1d4ed8',
        },
      },
    },
  },
} satisfies Config
```

### 3.4. Iconify

Iconify được dùng để hiển thị icon trong ứng dụng.

Lý do chọn Iconify:

- Hỗ trợ nhiều bộ icon.
- Dễ tích hợp với Vue.
- Có thể sử dụng icon theo tên.
- Giảm nhu cầu tự quản lý file SVG thủ công.

Thư viện khuyến nghị:

```bash
npm install @iconify/vue
```

Ví dụ sử dụng:

```vue
<script setup lang="ts">
import { Icon } from '@iconify/vue'
</script>

<template>
  <button class="inline-flex items-center gap-2 rounded-md bg-primary-500 px-3 py-2 text-sm font-medium text-white">
    <Icon icon="mdi:plus" class="size-4" />
    Thêm mới
  </button>
</template>
```

## 4. Kiến trúc thư mục đề xuất

```txt
E:\DoAn\web/
  src/
    assets/
      images/
      styles/
    components/
      base/
      layout/
      feature/
    composables/
    constants/
    layouts/
    pages/
    router/
    stores/
    types/
    utils/
    App.vue
    main.ts
```

Ý nghĩa các thư mục:

- `assets`: chứa hình ảnh, font, style global.
- `components/base`: component UI dùng chung như Button, Input, Modal.
- `components/layout`: Header, Sidebar, Footer, AppShell.
- `components/feature`: component gắn với nghiệp vụ cụ thể.
- `composables`: logic tái sử dụng theo Composition API.
- `constants`: hằng số của ứng dụng.
- `layouts`: layout tổng cho từng nhóm màn hình.
- `pages`: các trang gắn với route.
- `router`: cấu hình Vue Router.
- `stores`: quản lý state.
- `types`: khai báo TypeScript type dùng chung.
- `utils`: hàm tiện ích độc lập.

## 5. Nguyên tắc thiết kế component

Mỗi component nên có một trách nhiệm chính.

Phân loại component:

- Base component: không phụ thuộc nghiệp vụ, có thể tái sử dụng toàn hệ thống.
- Layout component: sắp xếp bố cục trang.
- Feature component: phục vụ một tính năng cụ thể.
- Page component: đại diện cho một route.

Quy ước đặt tên:

- Component: `PascalCase`, ví dụ `BaseButton.vue`.
- Composable: bắt đầu bằng `use`, ví dụ `useTheme.ts`.
- Type: tên rõ nghĩa, ví dụ `MenuItem`, `FormField`, `UserProfile`.
- Component theo tính năng: đặt theo domain giao diện, ví dụ `DashboardSummary.vue`, `ProfileCard.vue`.

## 6. Thiết kế UI system

### 6.1. Màu sắc

Nên có các nhóm màu chính:

- Primary: màu thương hiệu hoặc hành động chính.
- Neutral: màu chữ, nền, border.
- Success: trạng thái thành công.
- Warning: cảnh báo.
- Danger: lỗi hoặc hành động nguy hiểm.

### 6.2. Typography

Nên định nghĩa hệ thống kích thước chữ:

- `text-xs`: thông tin phụ.
- `text-sm`: text trong form, bảng, nút.
- `text-base`: nội dung chính.
- `text-lg` trở lên: tiêu đề.

Cần giữ độ tương phản tốt giữa text và background.

### 6.3. Spacing

Dùng spacing nhất quán theo scale của Tailwind:

- `2`, `3`, `4` cho component nhỏ.
- `6`, `8` cho section.
- `10`, `12` cho khoảng cách lớn.

### 6.4. Border radius

Khuyến nghị:

- `rounded-md` cho input, button, card.
- `rounded-lg` cho modal hoặc panel lớn.
- Không lạm dụng border radius quá lớn nếu giao diện cần tính nghiêm túc, chuyên nghiệp.

## 7. Routing

Dùng Vue Router để quản lý điều hướng.

Đề xuất cấu trúc:

```ts
import { createRouter, createWebHistory } from 'vue-router'

export const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'home',
      component: () => import('@/pages/HomePage.vue'),
    },
  ],
})
```

Nguyên tắc:

- Lazy load page component.
- Đặt name cho route để điều hướng an toàn hơn.
- Tách route theo module khi ứng dụng lớn.
- Sử dụng navigation guard cho trang cần đăng nhập.

## 8. Quản lý state

Nếu ứng dụng có state phức tạp, khuyến nghị dùng Pinia.

Phân loại state:

- Local state: nằm trong component.
- Shared state: nằm trong store.
- UI state: trạng thái giao diện như sidebar mở/đóng, theme, modal, tab đang chọn.
- Mock state: dữ liệu tạm dùng để dựng giao diện và kiểm tra các trạng thái hiển thị.

Ví dụ store:

```ts
import { defineStore } from 'pinia'

type UiState = {
  sidebarOpen: boolean
  theme: 'light' | 'dark'
}

export const useUiStore = defineStore('ui', {
  state: (): UiState => ({
    sidebarOpen: true,
    theme: 'light',
  }),
  actions: {
    toggleSidebar() {
      this.sidebarOpen = !this.sidebarOpen
    },
    setTheme(theme: UiState['theme']) {
      this.theme = theme
    },
  },
})
```

## 9. Dữ liệu mẫu cho UI/UX

Ở giai đoạn hiện tại, dự án chỉ tập trung vào UI/UX. Vì vậy, dữ liệu hiển thị trên giao diện nên được tạo bằng mock data trong source code.

Khuyến nghị:

- Đặt mock data trong thư mục `mocks` hoặc gần component nếu dữ liệu chỉ phục vụ một màn hình.
- Khai báo type rõ ràng cho dữ liệu mẫu.
- Không thêm logic ngoài phạm vi dựng giao diện nếu chưa cần cho trải nghiệm người dùng.
- Dữ liệu mẫu nên đủ thực tế để kiểm tra layout, empty state, long text và responsive.

Ví dụ:

```ts
export type SidebarItem = {
  label: string
  icon: string
  active?: boolean
}

export const sidebarItems: SidebarItem[] = [
  {
    label: 'Tổng quan',
    icon: 'mdi:view-dashboard-outline',
    active: true,
  },
  {
    label: 'Hồ sơ',
    icon: 'mdi:account-outline',
  },
]
```

## 10. Form và validation

Nguyên tắc thiết kế form:

- Label rõ ràng.
- Trạng thái error hiển thị gần input.
- Nút submit có loading state.
- Không cho submit khi dữ liệu không hợp lệ.
- Báo lỗi bằng ngôn ngữ dễ hiểu.

Nếu form phức tạp, có thể dùng:

- `vee-validate`
- `zod`

## 11. Trạng thái UI

Mỗi màn hình nên có các trạng thái:

- Loading
- Empty
- Error
- Success
- Disabled

Ví dụ:

```vue
<template>
  <div v-if="loading">Đang tải dữ liệu...</div>
  <div v-else-if="error">Không thể tải dữ liệu.</div>
  <div v-else-if="items.length === 0">Chưa có dữ liệu.</div>
  <DataTable v-else :items="items" />
</template>
```

## 12. Responsive design

Ứng dụng cần hỗ trợ các kích thước màn hình phổ biến:

- Mobile: dưới `640px`
- Tablet: từ `640px` đến `1024px`
- Desktop: trên `1024px`

Nguyên tắc:

- Thiết kế mobile trước nếu ứng dụng có nhiều người dùng mobile.
- Dùng breakpoint của Tailwind như `sm`, `md`, `lg`, `xl`.
- Không để text, button, table bị tràn trên màn hình nhỏ.
- Với bảng dữ liệu lớn, cần có horizontal scroll hoặc layout thay thế.

## 13. Accessibility

Cần đảm bảo các yêu cầu cơ bản:

- Button có text hoặc `aria-label`.
- Input có label.
- Màu sắc có độ tương phản đủ.
- Có focus state rõ ràng.
- Có thể thao tác bằng bàn phím với các thành phần quan trọng.

Ví dụ:

```vue
<button aria-label="Đóng hộp thoại" class="rounded-md p-2 hover:bg-slate-100">
  <Icon icon="mdi:close" class="size-5" />
</button>
```

## 14. Quy ước code

Khuyến nghị:

- Dùng ESLint để kiểm tra code.
- Dùng Prettier để format code.
- Bật strict mode trong TypeScript nếu có thể.
- Không để logic quá phức tạp trong template.
- Tách hàm xử lý phức tạp ra composable hoặc utils.

Thứ tự trong component Vue:

1. Import.
2. Type/interface.
3. Props/emits.
4. State.
5. Computed.
6. Methods.
7. Lifecycle.
8. Template.

## 15. Kiểm thử

Đề xuất các lớp kiểm thử:

- Unit test cho utils, composables, store.
- Component test cho component quan trọng.
- E2E test cho flow chính của người dùng.

Công cụ có thể dùng:

- Vitest
- Vue Test Utils
- Playwright

Nên ưu tiên test cho:

- Đăng nhập/đăng xuất.
- Form quan trọng.
- Phân quyền.
- Điều hướng.
- Các trạng thái lỗi hiển thị trên giao diện.

## 16. Hiệu năng

Nguyên tắc tối ưu:

- Lazy load route.
- Tách component lớn thành component nhỏ.
- Tránh watch sâu rộng nếu không cần thiết.
- Sử dụng computed cho giá trị phụ thuộc state.
- Tối ưu hình ảnh và asset.
- Chỉ import icon cần dùng khi có thể.

## 17. Bảo mật frontend

Cần lưu ý:

- Không hard-code secret hoặc thông tin nhạy cảm trong source code.
- Validate dữ liệu đầu vào ở các form phía frontend.
- Escape/nội dung hiển thị đúng cách để hạn chế XSS.
- Không render HTML động từ dữ liệu không đáng tin cậy nếu không có bước làm sạch nội dung.
- Ẩn hoặc vô hiệu hóa các thao tác chưa được hỗ trợ trong phạm vi UI hiện tại.

## 18. Checklist khi phát triển màn hình mới

- Đã có route cho màn hình.
- Đã chia component hợp lý.
- Đã có loading, empty và error state.
- Đã dùng type cho dữ liệu chính.
- Đã xử lý responsive.
- Đã kiểm tra accessibility cơ bản.
- Đã dùng icon từ Iconify nếu cần.
- Đã chuẩn bị mock data nếu màn hình cần dữ liệu mẫu.
- Đã viết test cho logic quan trọng.

## 19. Checklist trước khi release

- Chạy lint thành công.
- Chạy type check thành công.
- Chạy test thành công.
- Kiểm tra giao diện trên mobile và desktop.
- Kiểm tra các flow chính.
- Kiểm tra console không có lỗi nghiêm trọng.
- Kiểm tra build production thành công.

## 20. Kết luận

Với Vue 3, TypeScript, Tailwind CSS và Iconify, frontend có thể được xây dựng theo hướng hiện đại, rõ ràng và dễ mở rộng. Điểm quan trọng là giữ cấu trúc thư mục nhất quán, khai báo type đầy đủ, thiết kế UI system có quy ước và tách logic đúng mức để ứng dụng dễ phát triển lâu dài.

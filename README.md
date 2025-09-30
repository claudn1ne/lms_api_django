# LMS & IoT Shop - Django REST API (Backend only)

## Tính năng
- ✅ Admin thêm/sửa/xoá **Khoá học** và **Sản phẩm IoT/Kit** (Django Admin)
- ✅ Người dùng đăng ký tài khoản, đăng nhập JWT
- ✅ Người dùng đăng ký khoá học
- ✅ Người dùng tạo **đơn hàng** chứa nhiều sản phẩm IoT
- ✅ Tài liệu API: **/api/docs** (Swagger UI), **/api/schema** (OpenAPI JSON)
- ✅ CORS bật sẵn để gọi từ frontend bất kỳ

## Cài đặt (Windows / macOS / Linux)
1. Cài Python 3.11+ và pip.
2. Mở terminal tại thư mục dự án và tạo môi trường ảo:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```
3. Cài thư viện:
   ```bash
   pip install -r requirements.txt
   ```
4. Tạo DB và tài khoản admin:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
5. Chạy server:
   ```bash
   python manage.py runserver
   ```

## Đường dẫn quan trọng
- Admin: `http://127.0.0.1:8000/admin/`
- API Docs: `http://127.0.0.1:8000/api/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/api/schema`

## luồng sử dụng API
### 1) Đăng ký và đăng nhập
- Đăng ký: `POST /api/auth/register/`
  ```json
  { "username": "alice", "email": "a@a.com", "password": "Pass12345" }
  ```
- Đăng nhập JWT: `POST /api/token/`
  ```json
  { "username": "alice", "password": "Pass12345" }
  ```
  → Nhận `access` và `refresh` token. Gắn `Authorization: Bearer <access>` khi gọi API.

### 2) Khoá học
- Admin quản lý qua trang **/admin**.
- Người dùng xem danh sách: `GET /api/courses/`
- Đăng ký khoá học: `POST /api/courses/{id}/enroll/` (yêu cầu đăng nhập)

### 3) Sản phẩm IoT/Kit
- Admin quản lý qua **/admin**.
- Người dùng xem danh sách: `GET /api/products/`

### 4) Đơn hàng
- Tạo đơn: `POST /api/orders/`
  ```json
  { "items": [
      {{ "product_id": 1, "quantity": 2, "price": 150000 }},
      {{ "product_id": 3, "quantity": 1, "price": 99000 }}
    ]
  }
  ```
- Xem đơn của tôi: `GET /api/orders/`

### Ghi chú
- Đây là bản tối giản để khởi động nhanh. Bạn có thể mở rộng:
  - Trạng thái thanh toán, vận chuyển.
  - Bộ lọc, phân trang, tìm kiếm.
  - Phân quyền chi tiết (giảng viên, học viên).
  - Upload ảnh cho khoá học/sản phẩm.


## Bảng AdminProfile (mới thêm)
- Mục đích: lưu thông tin bổ sung cho tài khoản admin (user is_staff).
- Trường: `user (OneToOne)`, `full_name`, `phone`, `is_active`, `created_at`.
- API (superuser):
  - `GET /api/admins/` – danh sách admin profiles
  - `POST /api/admins/` – tạo mới (user phải là staff; nếu chưa, hệ thống tự bật is_staff)
  - `GET /api/admins/{id}/`, `PUT/PATCH/DELETE /api/admins/{id}/`

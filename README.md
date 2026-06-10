# Django Basic Exercise 4 - Books API

Bài tập Django cơ bản 4: xây dựng API quản lý sách bằng Django REST Framework.

## Chức năng

Endpoint chính:

```txt
/api/books/
```

Các chức năng đã có:

- `GET /api/books/` : Lấy danh sách sách
- `POST /api/books/` : Thêm sách mới
- `GET /api/books/<id>/` : Xem chi tiết sách
- `PUT /api/books/<id>/` : Cập nhật toàn bộ sách
- `PATCH /api/books/<id>/` : Cập nhật một phần sách
- `DELETE /api/books/<id>/` : Xóa sách

## Yêu cầu đã làm

- Có CRUD API cho sách.
- Có pagination.
- Mỗi trang mặc định 20 record.
- Có thể lấy tối đa 100 record/trang bằng `page_size=100`.
- Có filter theo `title`, `author`, `price`, `quantity`.
- Filter được xử lý bằng hàm custom trong file `books/filters.py`.
- Không dùng filter mặc định đơn giản hoàn toàn.

## Cách chạy project

### Bước 1: Mở thư mục bằng VS Code

Mở VS Code, chọn:

```txt
File > Open Folder > django_books_api_basic4
```

### Bước 2: Tạo môi trường ảo

Trên Windows CMD:

```bash
python -m venv venv
venv\Scripts\activate
```

Nếu dùng PowerShell:

```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

Nếu PowerShell bị chặn, dùng CMD cho dễ.

### Bước 3: Cài thư viện

```bash
pip install -r requirements.txt
```

### Bước 4: Tạo database

```bash
python manage.py makemigrations
python manage.py migrate
```

### Bước 5: Tạo dữ liệu mẫu

```bash
python manage.py seed_books
```

### Bước 6: Chạy server

```bash
python manage.py runserver
```

Mở trình duyệt:

```txt
http://127.0.0.1:8000/api/books/
```

## Link test API

### 1. Danh sách có pagination

```txt
http://127.0.0.1:8000/api/books/?page=1&page_size=20
```

### 2. Pagination 100 record

```txt
http://127.0.0.1:8000/api/books/?page=1&page_size=100
```

### 3. Filter theo title

```txt
http://127.0.0.1:8000/api/books/?title=django
```

### 4. Filter theo author

```txt
http://127.0.0.1:8000/api/books/?author=nguyen
```

### 5. Filter theo price

```txt
http://127.0.0.1:8000/api/books/?price=120000
```

### 6. Filter theo quantity

```txt
http://127.0.0.1:8000/api/books/?quantity=10
```

### 7. Kết hợp filter và pagination

```txt
http://127.0.0.1:8000/api/books/?title=django&page=1&page_size=20
```

## Test POST bằng Postman

URL:

```txt
POST http://127.0.0.1:8000/api/books/
```

Body chọn `raw` > `JSON`:

```json
{
    "title": "Django REST Framework Cơ Bản",
    "author": "Nguyễn Văn A",
    "price": 150000,
    "quantity": 20,
    "description": "Sách học Django REST Framework cho người mới bắt đầu"
}
```

## Test PUT

```txt
PUT http://127.0.0.1:8000/api/books/1/
```

```json
{
    "title": "Django REST Framework Nâng Cao",
    "author": "Nguyễn Văn B",
    "price": 200000,
    "quantity": 15,
    "description": "Nội dung đã cập nhật toàn bộ"
}
```

## Test PATCH

```txt
PATCH http://127.0.0.1:8000/api/books/1/
```

```json
{
    "quantity": 30
}
```

## Test DELETE

```txt
DELETE http://127.0.0.1:8000/api/books/1/
```

## Ảnh cần chụp để nộp bài

Bạn cần chụp các màn hình sau:

1. API danh sách có pagination: `/api/books/?page=1&page_size=20`
2. Filter theo title hoặc author: `/api/books/?title=django` hoặc `/api/books/?author=nguyen`
3. Filter theo price hoặc quantity: `/api/books/?price=120000` hoặc `/api/books/?quantity=10`
4. Test API bằng Postman hoặc trình duyệt: POST, PUT, PATCH hoặc DELETE
5. Link GitHub source code sau khi đẩy bài lên GitHub

## Cách đẩy lên GitHub

```bash
git init
git add .
git commit -m "Complete Django Books API basic 4"
git branch -M main
git remote add origin https://github.com/ten-cua-ban/django-books-api-basic4.git
git push -u origin main
```

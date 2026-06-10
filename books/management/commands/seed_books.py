from django.core.management.base import BaseCommand
from books.models import Book


class Command(BaseCommand):
    help = 'Tạo dữ liệu mẫu cho bảng Book để test pagination và filter'

    def handle(self, *args, **options):
        sample_books = [
            ('Django Cơ Bản', 'Nguyễn Văn A', 120000, 10),
            ('Django REST Framework', 'Trần Văn B', 150000, 20),
            ('Python Cho Người Mới', 'Lê Văn C', 100000, 30),
            ('Lập Trình Web Với Django', 'Nguyễn Văn A', 180000, 15),
            ('API Design Cơ Bản', 'Phạm Văn D', 130000, 25),
            ('React Cơ Bản', 'Hoàng Văn E', 160000, 12),
            ('PostgreSQL Thực Hành', 'Trần Văn B', 170000, 18),
            ('Git Và GitHub', 'Lê Văn C', 90000, 40),
            ('HTML CSS JavaScript', 'Nguyễn Văn A', 110000, 35),
            ('Django Nâng Cao', 'Phạm Văn D', 220000, 8),
        ]

        # Tạo thêm nhiều dữ liệu để test phân trang
        created_count = 0
        for i in range(1, 121):
            base = sample_books[i % len(sample_books)]
            title = f'{base[0]} - Tập {i}'
            author = base[1]
            price = base[2]
            quantity = base[3]

            _, created = Book.objects.get_or_create(
                title=title,
                defaults={
                    'author': author,
                    'price': price,
                    'quantity': quantity,
                    'description': f'Sách mẫu số {i} dùng để test API Books.'
                }
            )

            if created:
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Đã tạo thêm {created_count} sách mẫu.'))

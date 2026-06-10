from rest_framework import viewsets
from .models import Book
from .serializers import BookSerializer
from .filters import filter_books_custom


class BookViewSet(viewsets.ModelViewSet):
    """
    API CRUD cho Book:
    - GET /api/books/
    - POST /api/books/
    - GET /api/books/<id>/
    - PUT /api/books/<id>/
    - PATCH /api/books/<id>/
    - DELETE /api/books/<id>/
    """

    serializer_class = BookSerializer

    def get_queryset(self):
        queryset = Book.objects.all().order_by('-id')

        # Gọi hàm custom filter theo yêu cầu đề bài
        queryset = filter_books_custom(queryset, self.request)

        return queryset

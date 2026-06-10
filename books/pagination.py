from rest_framework.pagination import PageNumberPagination


class BookPagination(PageNumberPagination):
    # Mặc định mỗi trang 20 record
    page_size = 20

    # Cho phép truyền page_size trên URL, ví dụ: ?page_size=100
    page_size_query_param = 'page_size'

    # Tối đa 100 record/trang theo yêu cầu bài tập
    max_page_size = 100

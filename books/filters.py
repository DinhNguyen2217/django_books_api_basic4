def filter_books_custom(queryset, request):
    """
    Hàm custom filter sách.
    Không dùng django-filter mặc định.

    Hỗ trợ filter:
    - title: tìm gần đúng, không phân biệt hoa thường
    - author: tìm gần đúng, không phân biệt hoa thường
    - price: lọc chính xác theo giá
    - quantity: lọc chính xác theo số lượng
    """

    title = request.query_params.get('title')
    author = request.query_params.get('author')
    price = request.query_params.get('price')
    quantity = request.query_params.get('quantity')

    if title:
        queryset = queryset.filter(title__icontains=title)

    if author:
        queryset = queryset.filter(author__icontains=author)

    if price:
        try:
            queryset = queryset.filter(price=float(price))
        except ValueError:
            queryset = queryset.none()

    if quantity:
        try:
            queryset = queryset.filter(quantity=int(quantity))
        except ValueError:
            queryset = queryset.none()

    return queryset

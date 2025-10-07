import django.http


def item_list(request):
    return django.http.HttpResponse('<body>Список элементов</body>')


def item_detail(request, pk):
    return django.http.HttpResponse(f'<body>Подробно элемент {pk}</body>')


def item_re(request, number):
    return django.http.HttpResponse(f'<body>{int(number)}</body>')

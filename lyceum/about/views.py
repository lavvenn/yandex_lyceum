import django.http


def about(request):
    return django.http.HttpResponse('<body>О проекте</body>')

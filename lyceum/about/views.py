from django.http import HttpResponse


def about(request):
    return HttpResponse('<body>О проекте</body>')

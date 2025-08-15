from django.http.response import HttpResponse


def hello_world(request):
    return HttpResponse('Hello, world!')

def input_response(request):
    a = request.GET.get('a')
    b = request.GET.get('b')
    operator = request.GET.get('oper')
    result = int(a) + int(b)
    return HttpResponse(result)


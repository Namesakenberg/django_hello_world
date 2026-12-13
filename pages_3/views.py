from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def show_main_page(request):
    print(request.method)
    print(request.path)
    return HttpResponse("hello world on page 3")


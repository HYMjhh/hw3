from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return HttpResponse("Python 开发部署实训作业")
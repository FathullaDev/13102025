from django.http import HttpResponse
from django.shortcuts import render
from myapp.models import *


def index(request):
    news=News.objects.all()
    category=Category.objects.all()
    content={
        "news":news,
        "category":category
    }
    return render(request,'index.html',content)

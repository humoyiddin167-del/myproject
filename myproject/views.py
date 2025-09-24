from aiohttp import request
from django.db import models
from django.http import HttpResponse
from django.shortcuts import render

from .models import Yangiliklar

# Create your views here.
def all_news(request):
    news = Yangiliklar.objects.all()
    context = {
        'news':news
    }
    return render(request , 'all_news.html' , context )
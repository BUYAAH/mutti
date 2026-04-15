from django.shortcuts import render

from .models import Category, Item


def index(request):
    items = Item.objects.select_related('category').order_by('-created_at')
    categories = Category.objects.all()
    return render(request, 'core/index.html', {'items': items, 'categories': categories})


def galleri(request):
    items = Item.objects.select_related('category').order_by('-created_at')
    categories = Category.objects.all()
    return render(request, 'core/galleri.html', {'items': items, 'categories': categories})


def kontakt(request):
    return render(request, 'core/kontakt.html')

from django.shortcuts import render

from .models import Category, Item


def visible_items():
    return Item.objects.filter(is_hidden=False).select_related('category').order_by('-created_at')


def index(request):
    items = list(visible_items())
    # Forsidebilledet er det værk, Helle har valgt — ellers det nyeste
    featured = next((item for item in items if item.is_featured), items[0] if items else None)
    categories = Category.objects.filter(items__is_hidden=False).distinct()
    return render(request, 'core/index.html', {
        'items': items,
        'featured': featured,
        'categories': categories,
    })

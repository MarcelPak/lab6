
from django.http import JsonResponse
from django.shortcuts import render

def index(request):
    return render(request, "shop/index.html")

def products_api(request):
    products = [
        {"id": 1, "name": "Laptop", "price": 3500},
        {"id": 2, "name": "Telefon", "price": 2000},
        {"id": 3, "name": "Sluchawki", "price": 300},
    ]
    return JsonResponse(products, safe=False)

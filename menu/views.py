from django.shortcuts import render
from .models import FoodItem

def menu_list(request):
    foods = FoodItem.objects.all()
    return render(request, 'menu.html', {'foods': foods})
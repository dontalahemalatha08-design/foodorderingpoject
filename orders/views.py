from django.shortcuts import render, redirect
from .models import Order
from menu.models import FoodItem

def place_order(request, food_id):
    food = FoodItem.objects.get(id=food_id)

    if request.method == 'POST':
        quantity = int(request.POST['quantity'])
        total = food.price * quantity

        Order.objects.create(
            customer_name=request.POST['name'],
            address=request.POST['address'],
            food_item=food,
            quantity=quantity,
            total_price=total
        )

        return redirect('/')

    return render(request, 'order.html', {'food': food})
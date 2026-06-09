from django.db import models
from menu.models import FoodItem

class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    address = models.TextField()
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    total_price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return self.customer_name
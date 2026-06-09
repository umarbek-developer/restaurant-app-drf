from django.db import models
from apps.users.models import User
from apps.food.models import Food
# Create your models here.


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    food = models.ForeignKey(Food, on_delete=models.CASCADE)
    amount = models.PositiveIntegerField()

    def __str__(self):
         return f"{self.user}"



class Status(models.TextChoices):
        NEW = 'New', 'New'
        IN_PROGRESS = 'In_Progress', 'In Progress'
        COMPLETED = 'Completed', 'Completed'
        CANCELLED = 'Cancelled', 'Cancelled'


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_price = models.PositiveIntegerField()
    address = models.CharField(max_length=255)
    table_number = models.PositiveIntegerField()
    status = models.CharField(choices=Status, default='NEW')

    def __str__(self):
         return f"{self.user} | {self.address}"


class OrderItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    food = models.CharField(max_length=255)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    amount = models.PositiveIntegerField()
    total_price = models.PositiveIntegerField()

    def __str__(self):
         return f"{self.user} | {self.order}"


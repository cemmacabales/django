from django.db import models

class CarPartOrder(models.Model):
    part_name = models.CharField(max_length=150)
    part_number = models.CharField(max_length=50)
    quantity = models.IntegerField(default=1)
    customer_name = models.CharField(max_length=100)
    status = models.CharField(max_length=50, default="Pending")
    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.part_name} - {self.customer_name}"
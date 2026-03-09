from rest_framework import serializers
from .models import CarPartOrder

class CarPartOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarPartOrder
        fields = ["id", "part_name", "part_number", "quantity", "customer_name", "status", "order_date"]
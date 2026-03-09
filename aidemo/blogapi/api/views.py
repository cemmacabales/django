from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import CarPartOrder
from .serializers import CarPartOrderSerializer

class CarPartOrderListCreate(generics.ListCreateAPIView):
    queryset = CarPartOrder.objects.all()
    serializer_class = CarPartOrderSerializer

class CarPartOrderRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = CarPartOrder.objects.all()
    serializer_class = CarPartOrderSerializer
    lookup_field = "pk"

class CarPartOrderList(APIView):
    def get(self, request, format=None):
        customer = request.query_params.get("customer", "")

        if customer:
            orders = CarPartOrder.objects.filter(customer_name__icontains=customer)
        else:
            orders = CarPartOrder.objects.all()
        serializer = CarPartOrderSerializer(orders, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
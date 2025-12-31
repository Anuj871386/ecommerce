from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Product, Transaction
from .serializers import ProductSerializer, TransactionSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

# Create your views here.

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer



class PurchaseView(APIView):
    permission_classes = [IsAuthenticated]


    def post(self, request):
        product_id = request.data['product_id']
        quantity = int(request.data['quantity'])

        product = Product.objects.get(id=product_id)
        total_price = product.price * quantity


        Transaction.objects.create(

            user = request.user,
            product = product,
            quantity = quantity,
            total_price = total_price
 
        )

        return Response({"message": "Purchase Successfully"})
    

class TranscationView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        transaction = Transaction.objects.filter(user= request.user)
        serializer = TransactionSerializer(transaction, many=True)
        return Response(serializer.data)
    





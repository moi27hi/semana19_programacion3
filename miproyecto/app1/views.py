from django.shortcuts import render
from rest_framework import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework import Producto




# Create your views here.

class PruebaApi(APIView):
    def get(self, request):
        return Response(data, status=status.HTTP_200_OK)


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
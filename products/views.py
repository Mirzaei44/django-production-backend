from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .serializers import ProductSerializer
from .services.product_service import ProductService


class ProductListCreateView(generics.ListCreateAPIView):
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["is_active"]
    search_fields = ["name", "description"]
    ordering_fields = ["price", "created_at", "name"]
    ordering = ["-created_at"]

    def get_queryset(self):
        return ProductService.list_products()
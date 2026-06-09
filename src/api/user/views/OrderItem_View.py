from api.user.serializers.OrderItem_Serializer import OrderItemListSerializer, OrderItemCreateSerializer, OrderItemUpdateSerializer, OrderItemDestroySerializer
from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.permissions import IsAuthenticated
from apps.order.models import OrderItem 


class OrderItemListApiView(ListAPIView):
    serializer_class = OrderItemListSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return OrderItem.objects.filter(user=self.request.user)


class OrderItemCreateApiView(CreateAPIView):
    serializer_class = OrderItemCreateSerializer
    permission_classes = [IsAuthenticated]
    queryset = OrderItem.objects.all()
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class OrderItemUpdateApiView(UpdateAPIView):
    serializer_class = OrderItemUpdateSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return OrderItem.objects.filter(user=self.request.user)


class OrderItemDestroyApiView(DestroyAPIView):
    serializer_class = OrderItemDestroySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return OrderItem.objects.filter(user=self.request.user)

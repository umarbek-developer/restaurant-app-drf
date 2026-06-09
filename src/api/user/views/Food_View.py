from api.user.serializers.Food_Serializer import FoodListSerializer, FoodCreateSerializer, FoodUpdateSerializer, FoodDestroySerializer
from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.permissions import IsAuthenticated
from apps.order.models import Food 


class FoodListApiView(ListAPIView):
    serializer_class = FoodListSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Food.objects.filter(user=self.request.user)


class FoodCreateApiView(CreateAPIView):
    serializer_class = FoodCreateSerializer
    permission_classes = [IsAuthenticated]
    queryset = Food.objects.all()
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class FoodUpdateApiView(UpdateAPIView):
    serializer_class = FoodUpdateSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Food.objects.filter(user=self.request.user)


class FoodDestroyApiView(DestroyAPIView):
    serializer_class = FoodDestroySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Food.objects.filter(user=self.request.user)

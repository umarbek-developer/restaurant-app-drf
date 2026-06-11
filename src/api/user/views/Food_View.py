from api.user.serializers.Food_Serializer import FoodListSerializer, FoodCreateSerializer, FoodUpdateSerializer, FoodDestroySerializer
from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.permissions import IsAuthenticated
from apps.order.models import Food 


class FoodListApiView(ListAPIView):
    serializer_class = FoodListSerializer
    permission_classes = [IsAuthenticated]
    queryset = Food.objects.all()


class FoodCreateApiView(CreateAPIView):
    serializer_class = FoodCreateSerializer
    permission_classes = [IsAuthenticated]
    queryset = Food.objects.all()


class FoodUpdateApiView(UpdateAPIView):
    serializer_class = FoodUpdateSerializer
    permission_classes = [IsAuthenticated]
    queryset = Food.objects.all()



class FoodDestroyApiView(DestroyAPIView):
    serializer_class = FoodDestroySerializer
    permission_classes = [IsAuthenticated]
    queryset = Food.objects.all()


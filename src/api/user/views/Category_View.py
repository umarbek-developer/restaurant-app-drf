from api.user.serializers.Category_Serializer import CategoryListSerializer, CategoryCreateSerializer, CategoryUpdateSerializer, CategoryDestroySerializer
from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.permissions import IsAuthenticated
from apps.food.models import Category 


class CategoryListApiView(ListAPIView):
    serializer_class = CategoryListSerializer
    permission_classes = [IsAuthenticated]
    queryset = Category.objects.all()



class CategoryCreateApiView(CreateAPIView):
    serializer_class = CategoryCreateSerializer
    permission_classes = [IsAuthenticated]
    queryset = Category.objects.all()
    queryset = Category.objects.all()


class CategoryUpdateApiView(UpdateAPIView):
    serializer_class = CategoryUpdateSerializer
    permission_classes = [IsAuthenticated]
    queryset = Category.objects.all()



class CategoryDestroyApiView(DestroyAPIView):
    serializer_class = CategoryDestroySerializer
    permission_classes = [IsAuthenticated]
    queryset = Category.objects.all()


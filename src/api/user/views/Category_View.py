from api.user.serializers.Category_Serializer import CategoryListSerializer, CategoryCreateSerializer, CategoryUpdateSerializer, CategoryDestroySerializer
from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.permissions import IsAuthenticated
from apps.food.models import Category 


class CategoryListApiView(ListAPIView):
    serializer_class = CategoryListSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)


class CategoryCreateApiView(CreateAPIView):
    serializer_class = CategoryCreateSerializer
    permission_classes = [IsAuthenticated]
    queryset = Category.objects.all()
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CategoryUpdateApiView(UpdateAPIView):
    serializer_class = CategoryUpdateSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)


class CategoryDestroyApiView(DestroyAPIView):
    serializer_class = CategoryDestroySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)

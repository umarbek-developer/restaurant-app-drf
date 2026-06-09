from rest_framework.serializers import ModelSerializer
from apps.food.models import Category


class CategoryListSerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = ['name_uz', 'name_ru']
        read_only_fields = ['is_active']


class CategoryCreateSerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
        
    # def validate_amount(self, value):
    #     if value < 1:
    #         raise ValueError('Amount must be at least 1')
    #     return value


class CategoryUpdateSerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = ['name_uz', 'name_ru']
        
    # def validate_amount(self, value):
    #     if value < 1:
    #         raise ValueError('Amount must be at least 1')
    #     return value


class CategoryDestroySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = ['name_uz']
        read_only_fields = ['name_uz']


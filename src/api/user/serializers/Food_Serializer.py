from rest_framework.serializers import ModelSerializer
from apps.food.models import Food


class FoodListSerializer(ModelSerializer):
    class Meta:
        model = Food
        fields = '__all__'
        read_only_fields = ['category', 'is_spicy']


class FoodCreateSerializer(ModelSerializer):
    class Meta:
        model = Food
        fields = '__all__'
        
    # def validate_amount(self, value):
    #     if value < 1:
    #         raise ValueError('Amount must be at least 1')
    #     return value


class FoodUpdateSerializer(ModelSerializer):
    class Meta:
        model = Food
        fields = '__all__'
        
    # def validate_amount(self, value):
    #     if value < 1:
    #         raise ValueError('Amount must be at least 1')
    #     return value


class FoodDestroySerializer(ModelSerializer):
    class Meta:
        model = Food
        fields = '__all__'
        read_only_fields = ['category', 'is_active', 'is_spicy']




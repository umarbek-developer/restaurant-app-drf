from rest_framework.serializers import ModelSerializer
from apps.order.models import OrderItem


class OrderItemListSerializer(ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['food', 'amount', 'total_price']
        read_only_fields = ['user', 'order']


class OrderItemCreateSerializer(ModelSerializer):
    class Meta:
        model = OrderItem
        fields = '__all__'
        
    # def validate_amount(self, value):
    #     if value < 1:
    #         raise ValueError('Amount must be at least 1')
    #     return value


class OrderItemUpdateSerializer(ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['amount', 'food', 'total_price']
        
    # def validate_amount(self, value):
    #     if value < 1:
    #         raise ValueError('Amount must be at least 1')
    #     return value


class OrderItemDestroySerializer(ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['user']
        # read_only_fields = ['user']




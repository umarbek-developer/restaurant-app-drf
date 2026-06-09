from rest_framework.serializers import ModelSerializer
from apps.order.models import Order


class OrderListSerializer(ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ['status', 'address', 'user']


class OrderCreateSerializer(ModelSerializer):
    class Meta:
        model = Order
        fields = ['total_price', 'address', 'table_number']
        
    # def validate_amount(self, value):
    #     if value < 1:
    #         raise ValueError('Amount must be at least 1')
    #     return value


class OrderUpdateSerializer(ModelSerializer):
    class Meta:
        model = Order
        fields = ['adress', 'table_number']
        



class OrderDestroySerializer(ModelSerializer):
    class Meta:
        model = Order
        fields = ['id']
        read_only_fields = ['id']




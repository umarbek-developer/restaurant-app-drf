from rest_framework.serializers import ModelSerializer
from apps.order.models import Cart


class CartListSerializer(ModelSerializer):
    class Meta:
        model = Cart
        fields = ['food', 'amount']
        read_only_fields = ['user']


class CartCreateSerializer(ModelSerializer):
    class Meta:
        model = Cart
        fields = ['Food', 'amount']
        
    def validate_amount(self, value):
        if value < 1:
            raise ValueError('Amount must be at least 1')
        return value


class CartUpdateSerializer(ModelSerializer):
    class Meta:
        model = Cart
        fields = ['amount']
        
    def validate_amount(self, value):
        if value < 1:
            raise ValueError('Amount must be at least 1')
        return value


class CartDestroySerializer(ModelSerializer):
    class Meta:
        model = Cart
        fields = ['id']
        read_only_fields = ['id']




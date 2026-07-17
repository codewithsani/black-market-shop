from rest_framework import serializers
from .models import InventoryItem,Customer,Transaction,AuditLog

class InventorySerializer(serializers.ModelSerializer):
 margin_value=serializers.DecimalField(max_digits=12,decimal_places=2,read_only=True)
 margin_percent=serializers.FloatField(read_only=True)
 class Meta: model=InventoryItem;fields='__all__'
 def validate(self,data):
  if data.get('price',getattr(self.instance,'price',0))<0 or data.get('cost',getattr(self.instance,'cost',0))<0: raise serializers.ValidationError('Cost and price cannot be negative.')
  return data

class CustomerSerializer(serializers.ModelSerializer):
 class Meta: model=Customer;fields='__all__'

class TransactionSerializer(serializers.ModelSerializer):
 customer_name=serializers.CharField(source='customer.name',read_only=True)
 item_name=serializers.CharField(source='item.name',read_only=True)
 sku=serializers.CharField(source='item.sku',read_only=True)
 class Meta: model=Transaction;fields='__all__';read_only_fields=['receipt_no','total','created_at']

class AuditSerializer(serializers.ModelSerializer):
 class Meta: model=AuditLog;fields='__all__'

class CheckoutSerializer(serializers.Serializer):
 customer_id=serializers.IntegerField(min_value=1)
 item_id=serializers.IntegerField(min_value=1)
 quantity=serializers.IntegerField(min_value=1,default=1)
 unit_price=serializers.DecimalField(max_digits=12,decimal_places=2,min_value=0)
 payment_method=serializers.CharField(max_length=40,default='Card')
 negotiation_action=serializers.CharField(max_length=80,default='List price')

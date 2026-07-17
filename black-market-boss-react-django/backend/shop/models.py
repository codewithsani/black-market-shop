from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator

class InventoryItem(models.Model):
 sku=models.CharField(max_length=40,unique=True)
 name=models.CharField(max_length=160)
 category=models.CharField(max_length=80)
 rarity=models.CharField(max_length=30,default='common')
 condition=models.CharField(max_length=40,default='Good')
 cost=models.DecimalField(max_digits=12,decimal_places=2,validators=[MinValueValidator(0)])
 price=models.DecimalField(max_digits=12,decimal_places=2,validators=[MinValueValidator(0)])
 stock=models.PositiveIntegerField(default=0)
 reorder_level=models.PositiveIntegerField(default=2)
 location=models.CharField(max_length=100,default='Storage')
 updated_at=models.DateTimeField(auto_now=True)
 class Meta: ordering=['name']
 @property
 def margin_value(self): return self.price-self.cost
 @property
 def margin_percent(self): return round(float((self.price-self.cost)/self.price*100),1) if self.price else 0

class Customer(models.Model):
 TYPES=['Collector','Bargain Hunter','Rich Buyer','Regular','Mysterious Buyer']
 name=models.CharField(max_length=140)
 type=models.CharField(max_length=40)
 email=models.EmailField(blank=True,null=True)
 visits=models.PositiveIntegerField(default=0)
 total_spent=models.DecimalField(max_digits=14,decimal_places=2,default=0)
 loyalty=models.PositiveIntegerField(default=0,validators=[MaxValueValidator(100)])
 last_visit=models.DateTimeField(blank=True,null=True)
 notes=models.TextField(blank=True,default='')
 class Meta: ordering=['-last_visit','name']

class Transaction(models.Model):
 receipt_no=models.CharField(max_length=64,unique=True)
 customer=models.ForeignKey(Customer,on_delete=models.PROTECT,related_name='transactions')
 item=models.ForeignKey(InventoryItem,on_delete=models.PROTECT,related_name='transactions')
 quantity=models.PositiveIntegerField()
 unit_price=models.DecimalField(max_digits=12,decimal_places=2,validators=[MinValueValidator(0)])
 total=models.DecimalField(max_digits=14,decimal_places=2,validators=[MinValueValidator(0)])
 payment_method=models.CharField(max_length=40,default='Card')
 negotiation_action=models.CharField(max_length=80,default='List price')
 created_at=models.DateTimeField(auto_now_add=True)
 class Meta: ordering=['-created_at']

class AuditLog(models.Model):
 event_type=models.CharField(max_length=80)
 message=models.CharField(max_length=255)
 data=models.JSONField(default=dict,blank=True)
 created_at=models.DateTimeField(auto_now_add=True)
 class Meta: ordering=['-created_at']

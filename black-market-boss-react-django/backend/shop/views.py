from decimal import Decimal
from uuid import uuid4
from django.db import transaction
from django.db.models import Sum,Count,F,DecimalField,ExpressionWrapper
from django.db.models.functions import Coalesce
from django.utils import timezone
from rest_framework import status,viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import InventoryItem,Customer,Transaction,AuditLog
from .serializers import InventorySerializer,CustomerSerializer,TransactionSerializer,AuditSerializer,CheckoutSerializer

class InventoryViewSet(viewsets.ModelViewSet):
 queryset=InventoryItem.objects.all();serializer_class=InventorySerializer
 def perform_create(self,serializer):
  item=serializer.save();AuditLog.objects.create(event_type='inventory.create',message=f'Added {item.name}',data={'item_id':item.id,'stock':item.stock})
 def perform_update(self,serializer):
  item=serializer.save();AuditLog.objects.create(event_type='inventory.update',message=f'Updated {item.name}',data={'item_id':item.id,'stock':item.stock})

class CustomerViewSet(viewsets.ModelViewSet): queryset=Customer.objects.all();serializer_class=CustomerSerializer
class TransactionViewSet(viewsets.ReadOnlyModelViewSet): queryset=Transaction.objects.select_related('customer','item');serializer_class=TransactionSerializer

def dashboard_data():
 today=timezone.localdate();qs=Transaction.objects.filter(created_at__date=today)
 revenue=qs.aggregate(v=Coalesce(Sum('total'),Decimal('0.00')))['v']
 profit_expr=ExpressionWrapper(F('total')-F('quantity')*F('item__cost'),output_field=DecimalField(max_digits=14,decimal_places=2))
 profit=qs.aggregate(v=Coalesce(Sum(profit_expr),Decimal('0.00')))['v']
 return {'transactions':qs.count(),'revenue':revenue,'profit':profit,'inventory_items':InventoryItem.objects.count(),'units_in_stock':InventoryItem.objects.aggregate(v=Coalesce(Sum('stock'),0))['v'],'low_stock':InventoryItem.objects.filter(stock__lte=F('reorder_level')).count(),'customers':Customer.objects.count()}

@api_view(['GET'])
def dashboard(request): return Response(dashboard_data())

@api_view(['POST'])
def arrive(request):
 customer=Customer.objects.order_by(F('last_visit').asc(nulls_first=True),'?').first()
 if not customer:return Response({'error':'No customers available.'},status=404)
 interests={'Collector':['Antiques','Artifacts'],'Bargain Hunter':['Electronics','Mechanical Parts'],'Rich Buyer':['Luxury Goods','Electronics'],'Regular':['Electronics','Mechanical Parts','Antiques'],'Mysterious Buyer':['Artifacts','Antiques']}
 items=InventoryItem.objects.filter(stock__gt=0,category__in=interests.get(customer.type,[]))[:4]
 if not items:items=InventoryItem.objects.filter(stock__gt=0)[:4]
 AuditLog.objects.create(event_type='customer.arrival',message=f'{customer.name} entered the shop',data={'customer_id':customer.id})
 return Response({'customer':CustomerSerializer(customer).data,'recommended_items':InventorySerializer(items,many=True).data})

@api_view(['POST'])
def checkout(request):
 serializer=CheckoutSerializer(data=request.data);serializer.is_valid(raise_exception=True);d=serializer.validated_data
 with transaction.atomic():
  try:item=InventoryItem.objects.select_for_update().get(pk=d['item_id'])
  except InventoryItem.DoesNotExist:return Response({'error':'Item not found.'},status=404)
  try:customer=Customer.objects.select_for_update().get(pk=d['customer_id'])
  except Customer.DoesNotExist:return Response({'error':'Customer not found.'},status=404)
  if item.stock<d['quantity']:return Response({'error':f'Only {item.stock} unit(s) remain.'},status=409)
  total=d['unit_price']*d['quantity'];receipt=f"BMB-{timezone.now():%Y%m%d}-{uuid4().hex[:8].upper()}"
  sale=Transaction.objects.create(receipt_no=receipt,customer=customer,item=item,quantity=d['quantity'],unit_price=d['unit_price'],total=total,payment_method=d['payment_method'],negotiation_action=d['negotiation_action'])
  item.stock-=d['quantity'];item.save(update_fields=['stock','updated_at'])
  loyalty=max(-3,min(5,round(float((item.price-d['unit_price'])/max(Decimal('1'),item.price)*10))+2));customer.visits+=1;customer.total_spent+=total;customer.loyalty=max(0,min(100,customer.loyalty+loyalty));customer.last_visit=timezone.now();customer.save(update_fields=['visits','total_spent','loyalty','last_visit'])
  AuditLog.objects.create(event_type='transaction.complete',message=f'{customer.name} bought {d["quantity"]} × {item.name} for {total}',data={'transaction_id':sale.id,'receipt':receipt,'stock_after':item.stock})
 return Response({'id':sale.id,'receipt':receipt,'total':total,'stock_after':item.stock,'loyalty_change':loyalty},status=status.HTTP_201_CREATED)

@api_view(['GET'])
def office(request):
 return Response({'dashboard':dashboard_data(),'recent_transactions':TransactionSerializer(Transaction.objects.select_related('customer','item')[:12],many=True).data,'audit':AuditSerializer(AuditLog.objects.all()[:20],many=True).data,'top_customers':CustomerSerializer(Customer.objects.order_by('-total_spent')[:5],many=True).data})

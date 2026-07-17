from django.test import TestCase
from rest_framework.test import APIClient
from .models import InventoryItem,Customer,Transaction,AuditLog
class ShopApiTests(TestCase):
 def setUp(self):
  self.client=APIClient();self.item=InventoryItem.objects.create(sku='T-1',name='Test Radio',category='Electronics',cost=40,price=100,stock=2,reorder_level=1);self.customer=Customer.objects.create(name='Test Buyer',type='Regular',loyalty=50)
 def test_atomic_checkout_updates_all_records(self):
  r=self.client.post('/api/checkout/',{'customer_id':self.customer.id,'item_id':self.item.id,'quantity':1,'unit_price':'100.00','payment_method':'Card','negotiation_action':'List price'},format='json');self.assertEqual(r.status_code,201)
  self.item.refresh_from_db();self.customer.refresh_from_db();self.assertEqual(self.item.stock,1);self.assertEqual(self.customer.visits,1);self.assertEqual(self.customer.total_spent,100);self.assertEqual(Transaction.objects.count(),1);self.assertEqual(AuditLog.objects.filter(event_type='transaction.complete').count(),1)
 def test_oversell_rolls_back(self):
  r=self.client.post('/api/checkout/',{'customer_id':self.customer.id,'item_id':self.item.id,'quantity':9,'unit_price':'100.00'},format='json');self.assertEqual(r.status_code,409);self.item.refresh_from_db();self.assertEqual(self.item.stock,2);self.assertEqual(Transaction.objects.count(),0)
 def test_inventory_validation(self):
  r=self.client.post('/api/inventory/',{'sku':'BAD','name':'Bad','category':'Other','cost':'-1','price':'3','stock':1},format='json');self.assertEqual(r.status_code,400)
 def test_dashboard_and_office(self):
  self.assertEqual(self.client.get('/api/dashboard/').status_code,200);self.assertEqual(self.client.get('/api/office/').status_code,200)
 def test_customer_arrival_route_precedes_router_detail(self):
  r=self.client.post('/api/customers/arrive/',{},format='json');self.assertEqual(r.status_code,200);self.assertEqual(r.data['customer']['id'],self.customer.id);self.assertEqual(len(r.data['recommended_items']),1)

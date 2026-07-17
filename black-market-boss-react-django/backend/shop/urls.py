from django.urls import include,path
from rest_framework.routers import DefaultRouter
from .views import InventoryViewSet,CustomerViewSet,TransactionViewSet,dashboard,arrive,checkout,office
router=DefaultRouter();router.register('inventory',InventoryViewSet);router.register('customers',CustomerViewSet);router.register('transactions',TransactionViewSet)
urlpatterns=[path('customers/arrive/',arrive),path('dashboard/',dashboard),path('checkout/',checkout),path('office/',office),path('',include(router.urls))]

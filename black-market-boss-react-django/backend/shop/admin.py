from django.contrib import admin
from .models import InventoryItem,Customer,Transaction,AuditLog
admin.site.register([InventoryItem,Customer,Transaction,AuditLog])

from django.core.management.base import BaseCommand
from shop.models import InventoryItem,Customer
class Command(BaseCommand):
 help='Create repeatable demonstration shop records.'
 def handle(self,*args,**kwargs):
  products=[('EL-001','Restored Pocket Radio','Electronics','uncommon','Excellent',45,129,8,3,'Shelf A'),('EL-014','Modified Game Console','Electronics','rare','Good',160,349,4,2,'Display 1'),('AN-004','Silver Explorer Compass','Antiques','rare','Good',190,480,2,1,'Display 2'),('PT-022','Precision Gear Set','Mechanical Parts','common','Pristine',38,89,12,4,'Bin C'),('LU-009','Mechanical Fountain Pen','Luxury Goods','epic','Excellent',220,690,1,1,'VIP Case'),('AR-002','Sealed Cipher Cylinder','Artifacts','legendary','Unknown',400,1250,1,0,'Secure Storage')]
  for sku,name,category,rarity,condition,cost,price,stock,reorder,location in products:InventoryItem.objects.get_or_create(sku=sku,defaults=dict(name=name,category=category,rarity=rarity,condition=condition,cost=cost,price=price,stock=stock,reorder_level=reorder,location=location))
  people=[('Mina Vale','Collector','mina@example.test',68,'Interested in documented antiques.'),('Noor Beck','Bargain Hunter','noor@example.test',35,'Responds well to bundles.'),('Ada Rook','Rich Buyer','ada@example.test',82,'Prefers pristine or rare merchandise.'),('Juno Pike','Regular','juno@example.test',74,'Weekly visitor; values honest pricing.'),('Cato Vex','Mysterious Buyer',None,20,'Requests unusual one-of-a-kind objects.')]
  for name,type,email,loyalty,notes in people:Customer.objects.get_or_create(name=name,defaults=dict(type=type,email=email,loyalty=loyalty,notes=notes))
  self.stdout.write(self.style.SUCCESS('Demo shop data is ready.'))

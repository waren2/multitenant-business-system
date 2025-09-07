from django.db import models

# Create your models here.



from django.db import models
from accounts.models import Business, Branch
from stock.models import Product

class Order(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    delivery_fee = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    destination = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=20, default="pending")  # pending/partial/complete

    def update_status(self):
        total = sum([it.quantity for it in self.items.all()])
        delivered = sum([it.delivered for it in self.items.all()])
        if delivered == 0:
            self.status = "pending"
        elif delivered < total:
            self.status = "partial"
        else:
            self.status = "complete"
        self.save()

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    delivered = models.IntegerField(default=0)
    purchase_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)

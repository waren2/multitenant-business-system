from django.db import models

# Create your models here.


from django.db import models
from accounts.models import Business, Branch

class Product(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    code = models.CharField(max_length=120, blank=True)
    name = models.CharField(max_length=255)
    avg_selling_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    opening_stock = models.IntegerField(default=0)

    def current_stock(self):
        ins = sum([t.quantity for t in self.transactions.filter(tx_type__in=['in','transfer_in','purchase'])])
        outs = sum([t.quantity for t in self.transactions.filter(tx_type__in=['out','sale','transfer_out','damage'])])
        return self.opening_stock + ins - outs

    def __str__(self):
        return self.name

class StockTransaction(models.Model):
    TX_CHOICES = [
        ('in','In'),
        ('out','Out'),
        ('transfer_in','Transfer In'),
        ('transfer_out','Transfer Out'),
        ('sale','Sale'),
        ('damage','Damage'),
        ('purchase','Purchase'),
    ]
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='transactions')
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.IntegerField()
    tx_type = models.CharField(max_length=20, choices=TX_CHOICES)
    date = models.DateField(auto_now_add=True)
    notes = models.TextField(blank=True)

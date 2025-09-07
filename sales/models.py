from django.db import models

# Create your models here.




from django.db import models
from accounts.models import Business, Branch
from stock.models import Product

class Sale(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateField(auto_now_add=True)
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    notes = models.TextField(blank=True)

class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=2)

class Expense(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    item = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    source = models.CharField(max_length=100, default='general')  # sales or external
    mode = models.CharField(max_length=50, blank=True)

class Income(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    source = models.CharField(max_length=255)
    reason = models.TextField(blank=True)
    mode = models.CharField(max_length=50, blank=True)

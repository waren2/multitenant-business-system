from django.db import models

# Create your models here.




from django.db import models
from accounts.models import Business

class Vehicle(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    reg_number = models.CharField(max_length=100)
    driver_name = models.CharField(max_length=255)
    driver_phone = models.CharField(max_length=50)

class Journey(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name="journeys")
    date = models.DateField(auto_now_add=True)
    destination = models.CharField(max_length=255)
    freight_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    fuel_cost = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def balance(self):
        return self.freight_amount - self.fuel_cost

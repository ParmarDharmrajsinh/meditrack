from django.db import models
from django.contrib.auth.models import User


class Medicine(models.Model):
    name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=50, null=True, blank=True)   # ADD THIS
    frequency = models.CharField(max_length=50, null=True, blank=True) # ADD THIS
    quantity = models.IntegerField(default=0)
    expiry_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name
    

class Rating(models.Model):
    name = models.CharField(max_length=100)
    comment = models.TextField()
    stars = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



class Store(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200, null=True, blank=True)
    contact = models.CharField(max_length=20, null=True, blank=True)

    def __str__(self):
        return self.name


class MedicineStock(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=0)
    added_at = models.DateTimeField(auto_now_add=True)

    @property
    def is_low_stock(self):
        return self.quantity < 3

    def __str__(self):
        return f"{self.medicine.name} - {self.quantity}"

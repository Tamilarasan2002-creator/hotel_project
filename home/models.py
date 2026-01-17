from django.db import models

# Create your models here.
class Coupon(models.Model):
    code = models.CharField(max_length=20, unique=True)
    discount_percent = models.IntegerField()
    active = models.BooleanField(default=True)
    expiry_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.code

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('briyani', 'Briyani'),
        ('grill', 'Grill'),
        ('parotta', 'Parotta'),
        ('burger', 'Burger'),
        ('cake', 'Cake'),
        ('coffee', 'Coffee'),
        ('dosa', 'Dosa'),
        ('fish', 'Fish'),
        ('fried', 'Fried Items'),
        ('juice', 'Juice'),
        ('mocktails', 'Mocktails'),
        ('noodles', 'Noodles'),
        ('pastries', 'Pastries'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='briyani')
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='products/')

    def __str__(self):
        return self.name

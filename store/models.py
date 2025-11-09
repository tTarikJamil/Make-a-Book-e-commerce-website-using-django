from django.db import models
import datetime
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length = 50)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = 'categories'

class Customer(models.Model):
    first_name = models.CharField(max_length = 50)
    last_name = models.CharField(max_length = 50)
    phone = models.CharField(max_length = 11)
    email = models.EmailField(max_length = 100)
    password = models.CharField(max_length = 100)
    
    def __str__(self):
        return f'{self.first_name} {self.last_name}'

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)
    description = models.CharField(max_length=2000, default='', blank=True, null=True)
    image_front = models.ImageField(upload_to='uploads/book/')
    image_back = models.ImageField(upload_to='uploads/book/')

    is_sale = models.BooleanField(default=False)
    sale_price = models.DecimalField(default=0, max_digits=10, decimal_places=2)

    def __str__(self):
        return self.title

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    products = models.ManyToManyField('Book', blank=True)
    address = models.CharField(max_length=200)
    phone = models.CharField(max_length=11)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Order #{self.id} - {self.customer.first_name}"




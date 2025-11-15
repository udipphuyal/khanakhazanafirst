from django.db import models
# from khanakhazana.models import Product
# Create your models here.


class food(models.Model):
    foodname=models.CharField(max_length=100)
    price=models.IntegerField()
    images=models.ImageField(upload_to='static/core/images')
    description=models.CharField(max_length=100,null=True,blank=True)

class menus(models.Model):
    items_name=models.CharField(max_length=100)
    price=models.IntegerField()
    image=models.ImageField(upload_to='static/core/images')
    description=models.CharField(max_length=100)

    def __str__(self):
        return self.items_name


class cart(models.Model):
    cart_id=models.CharField(max_length=100,null=True, unique=True,blank=True)
    date_add=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.cart_id or f"Cart #{self.pk}"
    

class cartitems(models.Model):
    product=models.ForeignKey(menus,on_delete=models.CASCADE)
    cart=models.ForeignKey(cart,on_delete=models.CASCADE)
    quantity=models.IntegerField()
    is_active=models.BooleanField(default=True)

    def sub_total(self):
        return (self.product.price * self.quantity)

    def __str__(self):
        return f"{self.quantity} x {self.product} (Cart ID: {self.cart.pk})"
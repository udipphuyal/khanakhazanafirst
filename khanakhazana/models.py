# from django.db import models
# from django.urls import reverse

# class Product(models.Model):
#     product_name=models.CharField(max_length=100)
#     description=models.CharField(max_length=100)
#     price=models.IntegerField()
#     image=models.ImageField(upload_to='static/core/images')
#     created_date=models.DateField(auto_now_add=True)
#     modified_date=models.DateTimeField(auto_now=True)
#     slug=models.SlugField(max_length=100)


#     def __str__(self):
#         return self.product_name
    
#     def get_url(self):
#         return reverse('add_cart',args=[Product.id])

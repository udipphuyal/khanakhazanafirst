from django.contrib import admin
from core.models import food,menus,cart,cartitems

# Register your models here.
admin.site.register(food)
admin.site.register(menus)
admin.site.register(cart)
admin.site.register(cartitems)
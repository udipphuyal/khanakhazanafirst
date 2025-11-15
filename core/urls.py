from.import views
from django.urls import path
from core.views import home,menu,contact,reservation,login,register,cart,tracking,add_cart

urlpatterns = [
    path('', home,name='home'),
    path('menu/',menu,name='menu'),
    path('contact/',contact,name='contact'),
    path('reservation/',reservation,name='reservation'),
    path('register/',register,name='Register'),
    path('login/',login,name='Login'),
    path('cart/',cart,name='cart'),
    path('add_cart/<int:product_id>/',views.add_cart,name='add_cart'),
    path('tracking/',tracking,name='tracking'),
    path('remove_cart_items/<int:product_id>/',views.remove_cart_items,name='remove_cart_items'),
]

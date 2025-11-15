from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import login as auth_login, authenticate
from django.contrib.auth.models import User
from core.models import food
from .models import menus
from django.contrib import messages
from .models import cart as Cart,cartitems
from django.http import HttpResponse
from django.core.exceptions import ObjectDoesNotExist
from .models import cart



def home(req):
    foods = food.objects.all()
    context = {'foods': foods}
    return render(req, 'core/home.html', context)


def login(req):
    if req.method == 'POST':
        try:
            username = req.POST.get('username')
            password = req.POST.get('password')

            user_qs = User.objects.filter(username=username)
            if not user_qs.exists():
                messages.warning(req, "User not found.")
                return redirect('/login')

            user_obj = authenticate(username=username, password=password)
            if user_obj:
                auth_login(req, user_obj)
                return redirect('/')
            else:
                messages.error(req, "Wrong password.")
                return redirect('/login')
        except Exception as e:
            messages.error(req, f"Something went wrong: {str(e)}")
            return redirect('/login')

    return render(req, 'core/login.html')


def register(req):
    if req.method == 'POST':
        try:
            username = req.POST.get('username')
            password = req.POST.get('password')

            user_qs = User.objects.filter(username=username)
            if user_qs.exists():
                messages.error(req, "Username is taken.")
                return redirect('/register')

            user_obj = User.objects.create(username=username)
            user_obj.set_password(password)
            user_obj.save()

            messages.success(req, "Account created successfully.")
            return redirect('/login')

        except Exception as e:
            messages.error(req, f"Something went wrong: {str(e)}")
            return redirect('/register')

    return render(req, 'core/register.html')

def cart(req,total=0, quantity=0,cart_items=None):
    try:
        cart=Cart.objects.get(cart_id=_cart_id(req))
        cart_items=cartitems.objects.filter(cart=cart,is_active=True)
        for cart_item in cart_items:
            total+=(cart_item.product.price * cart_item.quantity)
            quantity+=(cart_item.quantity)

    except ObjectDoesNotExist:
        pass

    context ={
        'total':total,
        'quantity':quantity,
        'cart_items':cart_items,
    }
    return render(req,'core/cart.html',context)

def menu(req):
    m = menus.objects.all()
    return render(req, 'core/menu.html', {'menus': m})


def reservation(req):
    return render(req, 'core/reservation.html')


def contact(req):
    return render(req, 'core/contact.html')

def tracking(req):
    return render(req,'core/tracking.html')

def _cart_id(req):
    cart = req.session.session_key
    if not cart:
        cart = req.session.create()
    return cart

def add_cart(req, product_id):
    product = get_object_or_404(menus, id=product_id)
    cart_id = _cart_id(req)
    cart_from_db, created = Cart.objects.get_or_create(cart_id=cart_id)

    try:
        cart_item = cartitems.objects.get(product=product, cart=cart_from_db)
        cart_item.quantity += 1
        cart_item.save()
    except cartitems.DoesNotExist:
        cart_item = cartitems.objects.create(
            product=product,
            quantity=1,
            cart=cart_from_db  # <-- fixed here
        )
    return redirect('cart')

def remove_cart(request, product_id):
    cart=Cart.objects.get(cart_id=_cart_id(request))
    product = get_object_or_404(product, id=product_id)
    cart_item = cartitems.objects.get(product=product,cart=cart)
    if cart_item.quantity > 1:
        cart_item.quantity -=1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart')  # Redirect to cart page

def remove_cart_items(req, product_id):
    cart=Cart.objects.get(cart_id=_cart_id(req))
    product= get_object_or_404(menus, id=product_id)
    cart_item=cartitems.objects.get(product=product,cart=cart)
    cart_item.delete()

    return redirect('cart')
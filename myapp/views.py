from django.shortcuts import redirect, render
from myapp.models import Accesories, Bookings, Users
from django.db.models import Q
from django_daraja.mpesa.core import MpesaClient
from django.contrib import messages


def index(request):
    query = request.GET.get('q')
    sort = request.GET.get('sort')
    accesories = Accesories.objects.all()

    if query:
        accesories = accesories.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )

    if sort == "low":
        accesories = accesories.order_by('price')
    elif sort == "high":
        accesories = accesories.order_by('-price')

    return render(request, 'myapp/index.html', {'accesories': accesories})


def add_item(request):
    if request.method == 'POST':
        try:
            name = request.POST.get('name')
            price = request.POST.get('price')
            description = request.POST.get('description')
            image = request.FILES.get('image')
            quantity = request.POST.get('quantity')

            Accesories.objects.create(
                name=name,
                price=price,
                description=description,
                image=image,
                quantity=quantity
            )
            return redirect('index')
        except Exception as e:
            print(e)
    return render(request, 'add_item.html')


def bookings(request):
    if request.method == 'POST':
          name=request.POST.get('name')
          email=request.POST.get('email')
          phone=request.POST.get('phone')
          passNo=request.POST.get('passNo')
          date=request.POST.get('date')
          time=request.POST.get('time')
          Bookings.objects.create(
            name=name,
            email=email,
            phone=phone,
            passNo=passNo,
            date=date,
            time=time
          
        )
          return redirect('myapp/success.html' )
    return redirect("index.html")


def success(request):
    return render(request, 'myapp/success.html')


def add_to_cart(request, product_id):
    product = Accesories.objects.get(id=product_id)

    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
    else:
        cart[str(product_id)] = {
            'name': product.name,
            'price': product.price,
            'image': product.image.url if product.image else '',
            'quantity': 1,
        }

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('index')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]
        request.session['cart'] = cart
        request.session.modified = True

    return redirect('cart')


def cart(request):
    cart = request.session.get('cart', {})
    total_price = sum(item['quantity'] * item['price'] for item in cart.values())
    request.session['cart_total'] = int(total_price)

    return render(request, 'myapp/cart.html', {'cart': cart, 'total_price': total_price})


def payment(request):
    cart_total = request.session.get('cart_total', 0)

    if cart_total <= 0:
        messages.error(request, "Your cart is empty. Add items before paying.")
        return redirect('cart')

    amount = int(cart_total)

    if request.method == 'POST':
        phone = request.POST.get('phone').strip()

        client = MpesaClient()
        account_ref = 'BuddyRides'
        desc = 'Accesories Purchase'
        callback_url = 'https://sandbox.safaricom.co.ke/mpesa/callback?fake=1'

        try:
            client.stk_push(phone, amount, account_ref, desc, callback_url)
            messages.success(request, f"STK Push sent for KES {amount}. Check your phone.")
        except Exception as e:
            messages.error(request, f"Payment failed: {e}")

    return render(request, 'myapp/payment.html', {'amount': amount})


def login(request):
    msg = ""
    if request.method == "POST":
        name = request.POST.get('name')
        password = request.POST.get('password')

        try:
            rider = Users.objects.get(name=name, password=password)
            request.session['rider_id'] = rider.id
            return redirect('index')
        except Users.DoesNotExist:
            msg = "Incorrect name or password"

    return render(request, 'myapp/login.html', {'msg': msg})


def createAccount(request):
    msg = ""
    if request.method == "POST":
        name = request.POST.get('name')
        password = request.POST.get('password')

        if Users.objects.filter(name=name).exists():
            msg = "User already exists"
        else:
            Users.objects.create(name=name, password=password)
            return redirect('login')

    return render(request, 'myapp/createAccount.html', {'msg': msg})

# myapp/urls.py
from django.urls import path
from . import views 
from .views import bookings, success
# ← this is the only correct way

urlpatterns = [
    path('index/', views.index, name='index'),        # http://127.0.0.1:8000/        → index page
     # http://127.0.0.1:8000/root/
     path('success/', success, name='success'),
    path('payment/',views.payment,name='payment'),
     path('cart/', views.cart, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
   path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
   path('',views.login,name='login'),
   path('createAccount/',views.createAccount,name='createAccount'),
   path('bookings/', views.bookings, name='bookings'),

 

]
from django.contrib import admin

from myapp.models import Accesories
from myapp.models  import Bookings
from myapp.models import Users

# Register your models here.
admin.site.register(Accesories)
admin.site.register(Bookings)
admin.site.register(Users)
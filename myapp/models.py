from queue import Full
from django.db import models # type: ignore

class Accesories(models.Model):
    name=models.TextField(max_length=20)
    price=models.FloatField()
    description=models.TextField()
    
    image = models.ImageField(upload_to='Accesories_images/')
    quantity=models.FloatField()

    def __str__(self):
        return self.name
class Bookings(models.Model):
     name=models.TextField(max_length=20)
     email=models.TextField(max_length=20)
     phone =models.TextField(max_length=10)
     passNo=models.IntegerField()
     date=models.DateField()
     time=models.TimeField()

     def __str__(self):
          return self.name
class Users(models.Model):
    name=models.TextField(max_length=15)
    password=models.CharField(max_length=20)
    def __str__(self):
          return self.name
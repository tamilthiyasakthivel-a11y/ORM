# Ex02 Django ORM Web Application
## Date:04/12/2026

## AIM
To develop a Django application to manage an online food delivery platform like Zomato/Swiggy using Object Relational Mapping (ORM).


## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM

```

admin.py

from django.contrib import admin
from .models import Zomato,ZomatoAdmin
admin.site.register(Zomato,ZomatoAdmin)


models.py

from django.db import models
from django.contrib import admin
class Zomato(models.Model):
    Customer_ID=models.IntegerField()
    Customer_Name=models.CharField(max_length=100)
    Food_name=models.CharField(max_length=100)
    Quantity=models.IntegerField()
    Price=models.IntegerField()
    Date=models.DateField()
    Rating=models.FloatField()

class ZomatoAdmin(admin.ModelAdmin):
    list_display=('Customer_ID','Customer_Name','Food_name','Quantity','Price','Date','Rating')


```


## OUTPUT
![alt text](<Screenshot (8).png>)



## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully

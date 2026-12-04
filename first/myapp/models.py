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

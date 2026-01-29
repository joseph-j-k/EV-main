from django.db import models
from Admin.models import  *
from Guest.models import  *

# Create your models here.
class Vehicle(models.Model):
    vehicle_id = models.AutoField(primary_key=True)
    vehicle_name = models.CharField(max_length=255)
    vehicle_brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    vehicle_number = models.CharField(max_length=100, unique=True)
    vehicle_year = models.IntegerField()
    vehicle_user = models.ForeignKey(User, on_delete=models.CASCADE)
    vehicle_type = models.ForeignKey(Type, on_delete=models.CASCADE)

   

class BookingCharging(models.Model):
    bookingcharging_date = models.DateField(auto_now_add=True)
    bookingcharging_time = models.TimeField(auto_now_add=True)
    bookingcharging_for_date = models.DateField()
    bookingcharging_slot = models.ForeignKey(Slot, on_delete=models.CASCADE)
    bookingcharging_amount = models.DecimalField(max_digits=10, decimal_places=2)
    bookingcharging_status = models.CharField(max_length=255)
    bookingcharging_user = models.ForeignKey(User, on_delete=models.CASCADE)

class BookingParking(models.Model):
    bookingparking_date = models.DateField(auto_now_add=True)
    bookingparking_time = models.TimeField(auto_now_add=True)
    bookingparking_from_date = models.DateField()
    bookingparking_from_time = models.TimeField()
    bookingparking_to_date = models.DateField()
    bookingparking_to_time = models.TimeField()
    bookingparking_slot = models.ForeignKey(Slot, on_delete=models.CASCADE)
    bookingparking_user = models.ForeignKey(User, on_delete=models.CASCADE)


class BookingService(models.Model):
    bookingservice_date = models.DateField(auto_now_add=True)
    bookingservice_time = models.TimeField(auto_now_add=True)
    bookingservice_from_date = models.DateField()
    bookingservice_from_time = models.TimeField()
    bookingservice_slot = models.ForeignKey(Slot, on_delete=models.CASCADE)
    bookingservice_amount = models.DecimalField(max_digits=10, decimal_places=2)
    bookingservice_status = models.CharField(max_length=255)
    bookingservice_user = models.ForeignKey(User, on_delete=models.CASCADE)

class Complaint(models.Model):
    complaint_title = models.CharField(max_length=255)
    complaint_content = models.TextField()
    complaint_reply = models.TextField(null=True, blank=True)
    complaint_postdate = models.DateField(auto_now_add=True)
    complaint_user = models.ForeignKey(User, on_delete=models.CASCADE)

   
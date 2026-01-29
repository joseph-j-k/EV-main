from django.db import models
from Admin.models import *
# Create your models here.
class PowerStation(models.Model):
    powerstation_name = models.CharField(max_length=255)
    powerstation_email = models.EmailField(unique=True)
    powerstation_password = models.CharField(max_length=255)
    powerstation_address = models.TextField()
    powerstation_lat = models.DecimalField(max_digits=10, decimal_places=6)
    powerstation_log = models.DecimalField(max_digits=10, decimal_places=6) 
    powerstation_photo=models.FileField(upload_to="Assets/PowerStation/Photo/")
    powerstation_proof = models.FileField(upload_to="Assets/PowerStation/Proof/")
    powerstation_status = models.IntegerField(default=0)

    
class ServiceStation(models.Model):
    servicestation_name = models.CharField(max_length=255)
    servicestation_email = models.EmailField(unique=True)
    servicestation_password = models.CharField(max_length=255)
    servicestation_address = models.TextField()
    servicestation_lat = models.DecimalField(max_digits=10, decimal_places=6)
    servicestation_log = models.DecimalField(max_digits=10, decimal_places=6)
    servicestation_photo=models.FileField(upload_to="Assets/ServiceStation/Photo/")
    servicestation_proof = models.FileField(upload_to="Assets/ServiceStation/Proof/")
    servicestation_status = models.IntegerField(default=0)

class ParkingStation(models.Model):
    parkingstation_name = models.CharField(max_length=255)
    parkingstation_email = models.EmailField(unique=True)
    parkingstation_password = models.CharField(max_length=255)
    parkingstation_address = models.TextField()
    parkingstation_lat = models.DecimalField(max_digits=10, decimal_places=6)
    parkingstation_log = models.DecimalField(max_digits=10, decimal_places=6)
    parkingstation_photo=models.FileField(upload_to="Assets/ParkingStation/Photo/")
    parkingstation_proof = models.FileField(upload_to="Assets/ParkingStation/Proof/")
    parkingstation_status = models.IntegerField(default=0)

   

class User(models.Model):
    user_name = models.CharField(max_length=255)
    user_email = models.EmailField(unique=True)
    user_password = models.CharField(max_length=255)
    user_address = models.TextField()



class Slot(models.Model):
    slot_price = models.DecimalField(max_digits=10, decimal_places=2)
    slot_type = models.ForeignKey(Type, on_delete=models.CASCADE)
    slot_powerstation = models.ForeignKey(PowerStation, on_delete=models.CASCADE, null=True, blank=True)
    slot_details = models.CharField(max_length=500)
    slot_servicestation = models.ForeignKey(ServiceStation, on_delete=models.CASCADE, null=True, blank=True)
    slot_parkingstation = models.ForeignKey(ParkingStation, on_delete=models.CASCADE, null=True, blank=True)

    

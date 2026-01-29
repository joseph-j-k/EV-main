from django.db import models

class Admin(models.Model):
    admin_name = models.CharField(max_length=255)
    admin_email = models.EmailField(unique=True)
    admin_password = models.CharField(max_length=255)

    

class Brand(models.Model):
    brand_name = models.CharField(max_length=255, unique=True)

    
class Type(models.Model):
    type_name = models.CharField(max_length=255, unique=True)





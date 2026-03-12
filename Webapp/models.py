from django.db import models

# Create your models here.
class registerDb(models.Model):
    username=models.CharField(max_length=100,blank=True,null=True)
    password=models.CharField(max_length=100,blank=True,null=True)
    confirm_pass=models.CharField(max_length=100,blank=True,null=True)
    email=models.EmailField(max_length=100,blank=True,null=True)

class contactDb(models.Model):
    c_names=models.CharField(max_length=200,blank=True,null=True)
    c_emails=models.EmailField(max_length=200,blank=True,null=True)
    c_phones=models.CharField(max_length=200,blank=True,null=True)
    c_projects=models.CharField(max_length=200,blank=True,null=True)
    c_subjects=models.CharField(max_length=200,blank=True,null=True)
    c_messages=models.CharField(max_length=200,blank=True,null=True)

class CartDb(models.Model):
    cart_guantity=models.CharField(max_length=100,blank=True,null=True)
    cart_price=models.CharField(max_length=100,blank=True,null=True)
    cart_total=models.CharField(max_length=100,blank=True,null=True)
    cart_prodname=models.CharField(max_length=100,blank=True,null=True)
    cart_uname=models.CharField(max_length=100,blank=True,null=True)

class Checkout_submitDb(models.Model):
    Fullname=models.CharField(max_length=100,blank=True,null=True)
    email=models.EmailField(max_length=100,blank=True,null=True)
    mobile=models.IntegerField(blank=True,null=True)
    place=models.CharField(max_length=100,blank=True,null=True)
    address=models.CharField(max_length=100,blank=True,null=True)
    pincode=models.IntegerField(blank=True,null=True)
    messages=models.CharField(max_length=200,null=True,blank=True)
    tot_amount=models.CharField(max_length=100,blank=True,null=True)
    user_name=models.CharField(max_length=100,blank=True,null=True)

from django.db import models

# Create your models here.
class CategoryDB(models.Model):
    Category_Name = models.CharField(max_length=100,null=True,blank=True)
    Category_description=models.CharField(max_length=100,null=True,blank=True)
    category_phto=models.ImageField(upload_to="category_images",null=True,blank=True)

class ProductDB(models.Model):
    category_name=models.CharField(max_length=100,null=True,blank=True)
    product_name = models.CharField(max_length=100, null=True, blank=True)
    price = models.IntegerField( null=True, blank=True)
    short_desc = models.TextField(max_length=100, null=True, blank=True)
    detail_desc = models.TextField(max_length=100,null=True,blank=True)
    brand = models.CharField(max_length=100, null=True, blank=True)
    image1=models.ImageField(upload_to="images1",null=True,blank=True)
    image2 = models.ImageField(upload_to="images2", null=True, blank=True)
    image3 = models.ImageField(upload_to="images3", null=True, blank=True)

class Service(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(max_length=100,null=True)
    icons=models.CharField(max_length=100,null=True)
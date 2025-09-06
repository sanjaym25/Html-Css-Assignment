from django.db import models

# Create your models here.
class crud_datas(models.Model):
    Name = models.CharField(max_length=50,default="")
    Age = models.IntegerField(default="")
    Contact = models.CharField(default="")
    Address = models.CharField(max_length=50,default="")
    Email = models.CharField(max_length=50,default="")

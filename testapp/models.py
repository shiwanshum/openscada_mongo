from django.db import models

# Create your models here.
class ImageDB(models.Model):
    img = models.ImageField(upload_to = 'pic_folder')

class TestImageDB(models.Model):
    img = models.ImageField(upload_to = 'Test_Image_DB')

class EmployeeDB(models.Model):
    firstname = models.CharField(max_length=150)
    lastname = models.CharField(max_length=150)
    deptname = models.CharField(max_length=150)
    photo = models.ImageField(upload_to = 'employeedb')
    


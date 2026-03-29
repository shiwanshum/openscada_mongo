from django.db import models

# Create your models here.

class TagData(models.Model):
    ServerName = models.CharField(max_length=50)
    GroupName = models.CharField(max_length = 50)
    TagName = models.CharField(max_length = 50)

from django.db import models
from configuration.models import EquipTagsList
# Create your models here.

class Alert(models.Model):
    tag_address= models.ForeignKey(EquipTagsList,related_name='tag_add', on_delete=models.CASCADE, blank=True, null=True)
    tag_description = models.CharField(max_length=50, blank=True , null=True)
    min_value = models.CharField(max_length=50, blank=True , null=True)
    max_value = models.CharField(max_length=50, blank=True , null=True)
    sms = models.BooleanField(default=False,blank=True) 
    sms_level= models.CharField(max_length=50, blank=True , null=True)
    email = models.BooleanField(default=False,blank=True)
    email_level=models.CharField(max_length=50, blank=True , null=True)
    push = models.BooleanField(default=False,blank=True)
    checkbox = models.BooleanField(default=False,blank=True)

    
    # def __str__(self):
    #     return self.tag_address



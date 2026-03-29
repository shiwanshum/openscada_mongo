from django.db import models
from configuration.models import EquipmentList
from django.contrib.auth.models import User
import datetime
from django import forms


class EquipmentMaintenance(models.Model):
    CHOICES = (
    ('daily',("daily")),
    ('weekly',("weekly")),
    ('monthly',("monthly")),
    ('quaterly',("quaterly")),
    ('yearly',("yearly"))
      )
    equip_id = models.ForeignKey(EquipmentList,on_delete=models.CASCADE)
    user =  models.ForeignKey(User, related_name="created_user", on_delete=models.CASCADE, null=True)
    activity_name = models.CharField(max_length=100, help_text="Activity of plant equipment")
    assigned_to = models.ForeignKey(User, related_name="assigned_to", on_delete=models.CASCADE, blank=True, null=True)
    # created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    from_date = models.DateTimeField(blank=True, null=True)
    to_date = models.DateTimeField(blank=True, null=True)
    dead_line = models.CharField(max_length=10, choices=CHOICES,blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True,editable=True)
    activity_start_date = models.DateTimeField(blank=True, null=True)
    activity_end_date = models.DateTimeField(blank=True, null=True)
    comments = models.CharField(max_length=100,null=True, blank=True)
    
    # def save(self, *args, **kwargs):
    #     ''' On save, update cerated and mofied '''
    #     self.modified = datetime.datetime.now()
    #     if not self.id:
    #         self.created = datetime.datetime.now()
    #     return super(EquipmentMaintenanceSchedule, self).save(*args, **kwargs)

    def __str__(self):
        return self.activity_name


class EquipmentMaintenanceHistory(models.Model):
    
    maintained_by = models.CharField(max_length=100, help_text="Activity of plant equipment maintained by user")
    details = models.CharField(max_length=100, help_text="Action taken by maintainer")
    last_maintained_field = models.ForeignKey(EquipmentMaintenance, on_delete=models.CASCADE)
    maintained_on = models.DateTimeField(null=True, blank=True)
    created = models.DateTimeField(null=True,)

    def __str__(self):
        return self.details

class QrCodeIp(models.Model):

  ip_address = models.CharField(max_length=100 ,null=True, blank=True)
  

  def __str__(self):
        return self.ip_address
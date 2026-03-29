from django.db import models
from django.utils import timezone
import datetime
from django.template.defaultfilters import slugify
from django.contrib.auth.models import User
from decimal import Decimal
from configuration.models import EquipmentList
# Create your models here.


class alarmlog(models.Model):
    ACK_CHOICES = (
   ('Y','Acknowledged'),
   ('N', 'Pending'))

    type = models.CharField(max_length=20)
    zone = models.CharField(max_length = 15)
    i_o = models.CharField(max_length = 5)
    name = models.CharField(max_length = 150)
    priority = models.CharField(max_length = 5)
    starttime = models.DateTimeField(default=timezone.now)
    endtime = models.DateTimeField(null =True)
    active = models.BooleanField(default=False)
    acknowledged = models.CharField(max_length = 20 , default="Pending")

    def get_ack_details(self):
        try:
            data = UserAlarmLogs.objects.get(alarmlog=self)
            return UserAlarmLogs.objects.get(alarmlog=self)
        except:
            pass

class alarmlist(models.Model):
    type = models.CharField(max_length=20,blank=True,null=True)
    zone = models.CharField(max_length = 15)
    i_o = models.CharField(max_length = 5)
    name = models.CharField(max_length = 150)
    priority = models.CharField(max_length = 5)



# class UserAlarmLogs(models.Model):
#       alarmlog = models.ForeignKey(alarmlog, on_delete=models.CASCADE)
#       user  = models.ForeignKey(User, on_delete=models.CASCADE, related_name="custom_user_chaged_alarm")
#       action = models.CharField(max_length=1000, null=False)
#       changed_zone = models.CharField(max_length=100, null=True, blank=True)
#       changed_priority = models.CharField(max_length=100, null=True, blank=True)
#       created =  models.DateTimeField(default=timezone.now)

#       def save(self, *args, **kwargs):
#         ''' On save, update cerated and mofied '''
#         if not self.id:
#             self.created = datetime.datetime.now()
#         return super(UserAlarmLogs, self).save(*args, **kwargs)

#       def __Unicode__(self):
#           return self.user.first_name

class RepairTime(models.Model):
      mttr = models.DecimalField(max_digits=6, decimal_places=2)
      mtbf = models.DecimalField(max_digits=6, decimal_places=2)
      created =  models.DateTimeField(default=timezone.now)



      def __Unicode__(self):
          return self.created


class PlantEquipmentData(models.Model):

    equip_id = models.ForeignKey(EquipmentList,on_delete=models.CASCADE, null=True, blank=True)
    temperature =models.DecimalField(max_digits=20,decimal_places=2,default=Decimal('000.00'), null=True, blank=True)
    vibration = models.DecimalField(max_digits=20,decimal_places=2,default=Decimal('000.00'), null=True, blank=True)
    frequency = models.DecimalField(max_digits=20,decimal_places=2,default=Decimal('000.00'), null=True, blank=True)
    current = models.DecimalField(max_digits=20,decimal_places=2,default=Decimal('000.00'), null=True, blank=True)

    date = models.DateTimeField(auto_now_add=True, null=True)

    def save(self, *args, **kwargs):
        ''' On save, update cerated and mofied '''
        if not self.id:
            self.created = datetime.datetime.now()
        return super(PlantEquipmentData, self).save(*args, **kwargs)

    def __str__(self):
        return self.equip_id.name


class Equipment_maintenance_schedule(models.Model):
    equip_id = models.ForeignKey(EquipmentList,on_delete=models.CASCADE, null=True, blank=True)
    user =  models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name="custom_user_scheduled_maintainance")
    activity = models.CharField(max_length=100, help_text="Activity of plant equipment")
    daily = models.BooleanField(default=False)
    weekly = models.BooleanField(default=False)
    monthly = models.BooleanField(default=False)
    yearly = models.BooleanField(default=False)
    created = models.DateTimeField(editable=True)

    def save(self, *args, **kwargs):
        ''' On save, update cerated and mofied '''
        self.modified = datetime.datetime.now()
        if not self.id:
            self.created = datetime.datetime.now()
        return super(Equipment_maintenance_schedule, self).save(*args, **kwargs)

    def __str__(self):
        return self.activity

class Equipment_maintenance_history(models.Model):
    maintained_by = models.CharField(max_length=100, help_text="Activity of plant equipment maintained by user")
    details = models.CharField(max_length=100, help_text="Action taken by maintainer")
    last_maintained_field = models.ForeignKey(Equipment_maintenance_schedule, on_delete=models.CASCADE)
    maintained_on = models.DateTimeField(null=True, blank=True)
    created = models.DateTimeField(null=True,)

    def __str__(self):
        return self.details
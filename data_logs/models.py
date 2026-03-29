from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from configuration.models import EquipmentList , AlarmList,EquipTagsList,FacilityName,ProjectName
from decimal import Decimal
import datetime, requests

# Create your models here.
class AlarmLog(models.Model):
    ACK_CHOICES = (
   ('Y','Acknowledged'),
   ('N', 'Pending'))

    type = models.CharField(max_length=200)
    # zone = models.CharField(max_length = 150)
    i_o = models.CharField(max_length = 50)
    name = models.CharField(max_length = 150)
    priority = models.CharField(max_length = 50)
    starttime = models.DateTimeField(default=timezone.now)
    endtime = models.DateTimeField(null =True)
    active = models.BooleanField(default=False)
    acknowledged = models.CharField(max_length = 200 , default="Pending")
    facility = models.ForeignKey(FacilityName, on_delete=models.CASCADE, null=True, blank=True)

    # def get_ack_details(self):
    #     try:
    #         data = UserAlarmLogs.objects.get(alarmlog=self)
    #         return UserAlarmLogs.objects.get(alarmlog=self)
    #     except Exception as e:
    #         pass
    def __str__(self):
        return self.name   
class EquipmentDataLog(models.Model):
    tag_address = models.ForeignKey(EquipTagsList,on_delete=models.CASCADE)
    value = models.CharField(max_length=200, null=True, blank=True)
    equip_id = models.ForeignKey(EquipmentList,on_delete=models.CASCADE)
    facility = models.ForeignKey(FacilityName, on_delete=models.CASCADE)
    project_name = models.ForeignKey(ProjectName,on_delete=models.CASCADE)
    equip_name=models.CharField(max_length=500, null=True, blank=True)
    active = models.BooleanField(default=False)
    logged_at = models.CharField(max_length=200, null=True, blank=True)
    logged_at_date = models.DateTimeField(null =True)
    def __str__(self):
        return self.equip_id.equip_id       


class UserActivityLog(models.Model):
    user = models.CharField(max_length=500, null=True, blank=True)
    activity = models.CharField(max_length=1000, null=True, blank=True)
    tag = models.CharField(max_length=300, null=True, blank=True)
    created_on = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.activity

class ScriptLog(models.Model):
    script_name = models.CharField(max_length=300, null=True, blank=True)
    status = models.BooleanField(default=False)
    created_on = models.DateTimeField(default=timezone.now)
    last_logged_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.script_name

class UserAlarmLog(models.Model):
      alarmlog = models.ForeignKey(AlarmLog, on_delete=models.CASCADE)
      user  = models.ForeignKey(User, on_delete=models.CASCADE)
      action = models.CharField(max_length=1000, null=False)
      changed_zone = models.CharField(max_length=100, null=True, blank=True)
      changed_priority = models.CharField(max_length=100, null=True, blank=True)
      created =  models.DateTimeField(default=timezone.now)


      def save(self, *args, **kwargs):
        ''' On save, update cerated and mofied '''
        if not self.id:
            self.created = datetime.datetime.now()
        return super(UserAlarmLog, self).save(*args, **kwargs)

      def __str__(self):
        return self.action   

      def __Unicode__(self):
          return self.user.first_name


class ExportReportLogs(models.Model):
    generated_for = models.CharField(max_length=200, default='', blank=True)
    generated_by = models.CharField(max_length=200, default='', blank=True)
    generated_on = models.DateTimeField(default=timezone.now)
    generated_report = models.FileField(upload_to='uploads/reports/', null=True, blank=True)

    def __str__(self):
        return self.generated_for

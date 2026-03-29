from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
import datetime
# Create your models here.
# class alarmlog(models.Model):
#     ACK_CHOICES = (
#    ('Y','Acknowledged'),
#    ('N', 'Pending'))

#     type = models.CharField(max_length=20)
#     zone = models.CharField(max_length = 15)
#     i_o = models.CharField(max_length = 5)
#     name = models.CharField(max_length = 150)
#     priority = models.CharField(max_length = 5)
#     starttime = models.DateTimeField(default=timezone.now)
#     endtime = models.DateTimeField(null =True)
#     active = models.BooleanField(default=False)
#     acknowledged = models.CharField(max_length = 20 , default="Pending")

#     def get_ack_details(self):
#         try:
#             data = UserAlarmLogs.objects.get(alarmlog=self)
#             return UserAlarmLogs.objects.get(alarmlog=self)
#         except Exception as e:
#             pass

class alarmlist(models.Model):
    type = models.CharField(max_length=20,blank=True,null=True)
    zone = models.CharField(max_length = 15)
    i_o = models.CharField(max_length = 5)
    name = models.CharField(max_length = 150)
    priority = models.CharField(max_length = 5)



class UserAlarmLogs(models.Model):
    #   alarmlog = models.ForeignKey(alarmlog, on_delete=models.CASCADE)
      user  = models.ForeignKey(User, on_delete=models.CASCADE)
      action = models.CharField(max_length=1000, null=False)
      changed_zone = models.CharField(max_length=100, null=True, blank=True)
      changed_priority = models.CharField(max_length=100, null=True, blank=True)
      created =  models.DateTimeField(default=timezone.now)

      def save(self, *args, **kwargs):
        ''' On save, update cerated and mofied '''
        if not self.id:
            self.created = datetime.datetime.now()
        return super(UserAlarmLogs, self).save(*args, **kwargs)

      def __Unicode__(self):
          return self.user.first_name

class RepairTime(models.Model):
      mttr = models.DecimalField(max_digits=6, decimal_places=2)
      mtbf = models.DecimalField(max_digits=6, decimal_places=2)
      created =  models.DateTimeField(default=timezone.now)



      def __Unicode__(self):
          return self.created

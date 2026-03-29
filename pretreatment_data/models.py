from django.db import models
import datetime

# Create your models here.

class pus_111(models.Model):
    equip_id = models.CharField(max_length=15)
    temperature =models.IntegerField()
    vibration = models.IntegerField()
    frequency = models.IntegerField()
    current = models.IntegerField()
    date = models.DateTimeField()

class puc_111(models.Model):
    equip_id = models.CharField(max_length=15)
    temperature =models.IntegerField()
    vibration = models.IntegerField()
    frequency = models.IntegerField()
    current = models.IntegerField()
    date = models.DateTimeField()

# class Pozyx_log(models.Model):
#     name = models.CharField(max_length=15)
#     p1_scantime = models.IntegerField(blank=True, null=True)
#     p1_operationtime = models.IntegerField(blank=True,null=True)
#     p2_scantime = models.IntegerField(blank=True, null=True)
#     p2_operationtime = models.IntegerField(blank=True,null=True)
#     p3_scantime = models.IntegerField(blank=True, null=True)
#     p3_operationtime = models.IntegerField(blank=True,null=True)
#     p4_scantime = models.IntegerField(blank=True, null=True)
#     p4_operationtime = models.IntegerField(blank=True,null=True)
#     p5_scantime = models.IntegerField(blank=True, null=True)
#     p5_operationtime = models.IntegerField(blank=True,null=True)
#     p6_scantime = models.IntegerField(blank=True, null=True)
#     p6_operationtime = models.IntegerField(blank=True,null=True)
#     cycle_count = models.IntegerField(blank=True,null=True)
#     recorded = models.DateTimeField(default = datetime.datetime.now())

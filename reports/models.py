from django.db import models
from django.utils import timezone


# Create your models here.

class oee(models.Model):
    date = models.DateTimeField(default=timezone.now)
    avb_planned_time = models.IntegerField(default=480)
    avb_breakdown_time = models.IntegerField()
    avb_stop_time = models.IntegerField()
    avb_runt_time = models.IntegerField()
    qc_good_count = models.IntegerField(default=1848)
    qc_total_count = models.IntegerField(default=1927)
    per_ideal_cycle = models.FloatField(default=20.0)


class consumptionReport(models.Model):
    # tag_address  = models.CharField(default="", max_length=200, null=True, blank=True)
    # tag_address_des  = models.CharField(default="", max_length=1000, null=True, blank=True)
    # si_unit = models.CharField(default="", max_length=200, null=True, blank=True)
    water_daily = models.CharField(default="", max_length=200, null=True, blank=True)
    water_weekly = models.CharField(default="", max_length=200, null=True, blank=True)
    water_monthly = models.CharField(default="", max_length=200, null=True, blank=True)
    water_yearly = models.CharField(default="", max_length=200, null=True, blank=True)
    
    gas_daily = models.CharField(default="", max_length=200, null=True, blank=True)
    gas_weekly = models.CharField(default="", max_length=200, null=True, blank=True)
    gas_monthly = models.CharField(default="", max_length=200, null=True, blank=True)
    gas_yearly = models.CharField(default="", max_length=200, null=True, blank=True)
    
    electricity_daily = models.CharField(default="", max_length=200, null=True, blank=True)
    electricity_weekly = models.CharField(default="", max_length=200, null=True, blank=True)
    electricity_monthly = models.CharField(default="", max_length=200, null=True, blank=True)
    electricity_yearly = models.CharField(default="", max_length=200, null=True, blank=True)

    panel_name = models.CharField(default="", max_length=200, null=True, blank=True)
    line_name = models.CharField(default="", max_length=200, null=True, blank=True)
    plc_ip_address = models.CharField(default="", max_length=200, null=True, blank=True)
    kep_ip_address =  models.CharField(default="", max_length=200, null=True, blank=True)
    date  = models.DateTimeField(default=timezone.now)
    

    def __Unicode__(self):
        return self.tag_address


class shiftsTable(models.Model):
    shiftName = models.CharField(default="", max_length=200, null=True, blank=True)
    shift_start = models.TimeField(auto_now=False, auto_now_add=False)
    shift_end = models.TimeField(auto_now=False, auto_now_add=False, null=True, blank=True)

    def __str__(self):
        return self.shiftName        
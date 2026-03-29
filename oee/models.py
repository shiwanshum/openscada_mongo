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

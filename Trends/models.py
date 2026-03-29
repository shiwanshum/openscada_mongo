from django.db import models
from django.utils import timezone
import datetime
# Create your models here.
class Trends(models.Model):
    fac_name = models.CharField(max_length=50)
    fac_tag_name = models.CharField(max_length=100)
    fac_tag_add = models.CharField(max_length=100)
    created =  models.DateTimeField(default=timezone.now)

    def save(self, *args, **kwargs):
        ''' On save, update cerated and mofied '''
        if not self.id:
           self.created = datetime.datetime.now()
        return super(Trends, self).save(*args, **kwargs)

    def __str__(self):
        return self.fac_name + ' ' + self.fac_tag_add


class TrendsData(models.Model):
    facility = models.ForeignKey(Trends, on_delete=models.CASCADE)
    tag_name = models.CharField(max_length=100)
    data = models.DecimalField(max_digits=15, decimal_places=8)
    created =  models.DateTimeField(default=timezone.now)

    def save(self, *args, **kwargs):
        ''' On save, update cerated and mofied '''
        if not self.id:
            self.created = datetime.datetime.now()
        return super(TrendsData, self).save(*args, **kwargs)

    def __str__(self):
        return self.facility.fac_name

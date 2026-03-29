from django.db import models
from django.utils import timezone
import datetime
from django.template.defaultfilters import slugify
from django.contrib.auth.models import User
from decimal import Decimal

# Create your models here.
class Log(models.Model):
    name = models.CharField(max_length=30)
    temperature = models.IntegerField()
    # Timestamp = models.DateTimeField(default=timezone.now)


class Plantfacility(models.Model):
    facility_name = models.CharField(max_length=150)
    client_name = models.CharField(max_length=150)
    createdon = models.DateTimeField(auto_now_add=True, null=True)


    def __str__(self):
        return self.facility_name



class PlantEquipments(models.Model):
    name = models.CharField(max_length=180)
    slug = models.SlugField(max_length=60,blank=True, help_text="Will be auto-filled", db_index=True)
    facility = models.ForeignKey(Plantfacility, on_delete=models.CASCADE, null=True)
    zone_of_facility = models.CharField(max_length=60, blank=True)
    type = models.CharField(max_length=60, blank=True)
    active = models.BooleanField(default=False)
    equip_name = models.CharField(max_length=180, null=True, blank=True)
    qr_image = models.ImageField(upload_to='plant/equip/qr',null=True, blank=True)
    qr_image_cdn = models.URLField(null=True, blank=True)
    image = models.ImageField(upload_to='plant/equip/image',null=True, blank=True)
    image_cdn = models.URLField(null=True, blank=True)
    des = models.CharField(max_length=1000, help_text="Equipment Description", default='')
    spec = models.CharField(max_length=1000,help_text="Specifications of the equipment", default='')
    acc = models.CharField(max_length=1000, help_text="Accesories of the equipment", default='')
    model = models.CharField(max_length=50, help_text="Model Number", default='')
    manf = models.CharField(max_length=100, help_text="Equipment Manufactured by", default='')
    agent = models.CharField(max_length=200, help_text="Supplier of equipment", default='')
    made_in = models.CharField(max_length=25, help_text="Manufacturer country name fill <strong> Local / Imported </strong>", default='')
    width = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    height = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    length = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    volume = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True, null=True)

    def save(self, *args, **kwargs):
        ''' On save, update cerated and mofied '''
        if not self.id:
            self.created = datetime.datetime.now()
        if not self.slug:
            self.slug = slugify(self.name)
        return super(PlantEquipments, self).save(*args, **kwargs)

    def __str__(self):
        return self.name


# class PlantEquipmentData(models.Model):
#     equip_id = models.ForeignKey(PlantEquipments,on_delete=models.CASCADE)
#     temperature =models.DecimalField(max_digits=20,decimal_places=2,default=Decimal('000.00'), null=True, blank=True)
#     vibration = models.DecimalField(max_digits=20,decimal_places=2,default=Decimal('000.00'), null=True, blank=True)
#     frequency = models.DecimalField(max_digits=20,decimal_places=2,default=Decimal('000.00'), null=True, blank=True)
#     current = models.DecimalField(max_digits=20,decimal_places=2,default=Decimal('000.00'), null=True, blank=True)

#     date = models.DateTimeField(auto_now_add=True, null=True)

#     def save(self, *args, **kwargs):
#         ''' On save, update cerated and mofied '''
#         if not self.id:
#             self.created = datetime.datetime.now()
#         return super(PlantEquipmentData, self).save(*args, **kwargs)

#     def __str__(self):
#         return self.equip_id.name




class Spececdata(models.Model):
    equip_fac = models.CharField(max_length=100,default='')
    equip_equip = models.CharField(max_length=100,default='')
    equip_code = models.CharField(max_length=100,default='')
    equip_des = models.CharField(max_length=1000,default='')
    equip_spec = models.CharField(max_length=1000,default='')
    equip_acc = models.CharField(max_length=1000,default='')
    equip_model = models.CharField(max_length=1000,default='')
    equip_manf = models.CharField(max_length=100,default='')
    equip_agent = models.CharField(max_length=100,default='')
    equip_portion = models.CharField(max_length=100,default='')
    equip_width = models.CharField(max_length=100,default='')
    equip_height = models.CharField(max_length=100,default='')
    equip_length = models.CharField(max_length=100,default='')
    equip_volume = models.CharField(max_length=100,default='')

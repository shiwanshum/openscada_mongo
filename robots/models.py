from django.db import models
import datetime
from django.db.models import F
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.template.defaultfilters import slugify
# Create your models here.


def update_ccv(sender, instance, **kwargs):
    
    for x in range(0, int(instance.no_of_valve)):
        
        try:
            robot_ccv = RobotsCCV.objects.filter(robot=instance).latest('id')
            if (x+1)%2 == 0:
                RobotsCCV.objects.create(name= "CCV" + str(x+1), robot = instance, x_cord = robot_ccv.x_cord, y_cord = robot_ccv.y_cord - 868.2287997, color = robot_ccv.color, color_hex = "#fff", active = True)
            else:
                RobotsCCV.objects.create(name= "CCV" + str(x+1), robot = instance, x_cord = robot_ccv.x_cord + 52.9166693, y_cord = robot_ccv.y_cord + 868.2287997, color = robot_ccv.color, color_hex = "#fff", active = True)    

        except:
            RobotsCCV.objects.create(name= "CCV" + str(x+1), robot= instance, x_cord = 7.6004767, y_cord = -2.9232603, color = "green", color_hex = "#fff", active = True)

#   transform="translate(7.6004767,-2.9232603)">

#   translate(60.517146,-2.9232603)

#   matrix(1,0,0,-1,0,-774.42829)
#   matrix(1,0,0,-1,7.6004767,-871.15206)


class PlantPaintBooth(models.Model):
    plant_name = models.CharField(max_length=80, default = '')
    craeted_on = models.DateTimeField(editable=False, auto_now=True)

    def save(self, *args, **kwargs):
        ''' On save, update cerated and mofied '''
        self.modified = datetime.datetime.now()
        if not self.id:
            self.created_on = datetime.datetime.now()
        return super(PlantPaintBooth, self).save(*args, **kwargs)

    def __str__(self):
        return self.plant_name



class Booths(models.Model):
    name = models.CharField(max_length=80, default = '')
    plant = models.ForeignKey(PlantPaintBooth, on_delete=models.CASCADE)
    slug = models.SlugField(max_length=60,blank=True, help_text="Will be auto-filled", db_index=True)
    craeted_on = models.DateTimeField(editable=False, auto_now=True)

    def save(self, *args, **kwargs):
        ''' On save, update cerated and mofied '''
        self.modified = datetime.datetime.now()
        if not self.id:
            self.created_on = datetime.datetime.now()
        if not self.slug:
            self.slug = slugify(self.name)
        return super(Booths, self).save(*args, **kwargs)
 
    def __str__(self):
        return self.name


class Robot(models.Model):
    booth = models.ForeignKey(Booths,on_delete=models.CASCADE)
    name = models.CharField(max_length = 200, default = '')
    slug = models.SlugField(max_length=60,blank=True, help_text="Will be auto-filled", db_index=True)
    manufactured_by = models.CharField(max_length = 100, null =True, blank =True)
    no_of_valve = models.CharField(max_length = 100,null =True, blank =True )
    active = models.BooleanField(default=False)


    def save(self, *args, **kwargs):
        ''' On save, update cerated and mofied '''
        if not self.slug:
            self.slug = slugify(self.name)
        return super(Robot, self).save(*args, **kwargs)

    def __str__(self):
        return self.name + ' ' + self.booth.name

    

post_save.connect(update_ccv, sender=Robot)



                    

class RobotsCCV(models.Model):
    robot = models.ForeignKey(Robot, on_delete=models.CASCADE)
    name  = models.CharField(max_length=25, default='')
    x_cord = models.FloatField(null =True, blank =True )
    y_cord = models.FloatField(null =True, blank =True )
    color = models.CharField(max_length=100)
    color_hex = models.CharField(max_length=100)
    active = models.BooleanField(default=False)

        
    def __str__(self):
        return self.name + ' ' + self.robot.name       

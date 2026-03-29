from django.contrib import admin
from robots.models import *

# Register your models here.
class RobotAdmin(admin.ModelAdmin):
    list_display = ['name', 'booth'] 
   
class RobotsCCVAdmin(admin.ModelAdmin):
    list_display = ['name', 'active'] 

admin.site.register(PlantPaintBooth)
admin.site.register(Booths)
admin.site.register(Robot, RobotAdmin)
admin.site.register(RobotsCCV, RobotsCCVAdmin)



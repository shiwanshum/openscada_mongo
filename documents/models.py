from django.db import models
from django.contrib.auth.models import User
from configuration.models import EquipmentList,FacilityName,ProjectName

# Create your models here.
class Documents(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    equipment_name = models.ForeignKey(EquipmentList,null=True, blank=True,on_delete=models.CASCADE)
    facility_name = models.ForeignKey(FacilityName,null=True, blank=True,on_delete=models.CASCADE)
    project_name = models.ForeignKey(ProjectName,null=True, blank=True,on_delete=models.CASCADE)
    problem = models.CharField(max_length=500,default='')
    description = models.TextField(max_length=1000,default='')
    document = models.FileField(upload_to='documents/')
    created = models.DateTimeField(editable=False,auto_now_add=True)
    modified = models.DateTimeField(editable=False, auto_now=True)

    def __unicode__(self):
        return self.zone

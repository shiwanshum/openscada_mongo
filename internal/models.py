from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.models import Group
# Create your models here.



class ProjectDetailsModel(models.Model):
	project_name = models.CharField(max_length=100, blank=True, null=True)
	project_code = models.CharField(max_length=10, blank=True, null=True)
	project_loc = models.CharField(max_length=50, blank=True, null=True)

	def __str__(self):
		return self.project_name

	def save(self, *args, **kwargs):
		Group.objects.get_or_create(name=self.project_name)

		return super(ProjectDetailsModel, self).save(*args, **kwargs)




class FacilityDetailsModel(models.Model):
    project_name = models.ForeignKey(ProjectDetailsModel, on_delete=models.CASCADE, blank=True, null=True)
    facility_name = models.CharField(max_length=50, null=True, blank=True)
    ip_address = models.CharField(max_length=30, null=True, blank=True)
    remote_network = models.BooleanField(default=False)

class UserAccess(models.Model):
    user = models.OneToOneField(User, on_delete=False)
    email = models.EmailField(default='', max_length=254, blank=True, null=True)


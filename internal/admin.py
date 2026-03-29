from django.contrib import admin
from .models import ProjectDetailsModel, FacilityDetailsModel
# Register your models here.

class ProjectDetailsModelAdmin(admin.ModelAdmin):
	list_display =['project_name','project_code','project_loc']

admin.site.register(ProjectDetailsModel, ProjectDetailsModelAdmin)

class FacilityDetailsModelAdmin(admin.ModelAdmin):
	list_display =['project_name','facility_name','ip_address', 'remote_network']

admin.site.register(FacilityDetailsModel, FacilityDetailsModelAdmin)
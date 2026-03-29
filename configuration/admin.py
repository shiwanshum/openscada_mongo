from django.contrib import admin
from configuration.models import EquipmentList, FacilityName, ProjectName, AlarmList, EquipTagsList ,EquipTagSP ,KepwareModel
import csv
from django.http import HttpResponse
# Register your models here.
# admin.site.register(Tag)
# admin.site.register(PlantAlertConfiguration)
class ExportCsvMixin:
    def export_as_csv(self, request, queryset):
        meta = self.model._meta
        field_names = [field.name for field in meta.fields]
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename={}.csv'.format(meta)
        writer = csv.writer(response)
        writer.writerow(field_names)
        for obj in queryset:
            row = writer.writerow([getattr(obj, field) for field in field_names])
        return response
    export_as_csv.short_description = 'Export Selected'


class ProjectNameAdmin(admin.ModelAdmin,ExportCsvMixin):
    list_display =['project_name','tm_no'] 
    actions =  ["export_as_csv"]


class FacilityNameAdmin(admin.ModelAdmin,ExportCsvMixin):
    list_display =['facility_name','project_name','ip_address','remote_network'] 
    actions =  ["export_as_csv"]

class AlarmListAdmin(admin.ModelAdmin, ExportCsvMixin):
    list_display =['alarm_type','facility_name','equip_id','tag_address', 'alarm_text', 'priority', 'project_name'] 
    actions =  ["export_as_csv"]

class EquipTagsListAdmin(admin.ModelAdmin,ExportCsvMixin):
    list_display =['tag_address','tag_description','tag_slug','data_type','status_type', 'equip_id', 'facility_name','project_name','status','start_stop','control_type'] 
    search_fields = ('tag_address', )
    actions = ["export_as_csv"]

class KepwareAdmin(admin.ModelAdmin):
    list_display =['iot_license', 'mitsubishi_license','ip_address' ] 

class EquipmentListAdmin(admin.ModelAdmin, ExportCsvMixin):
    search_fields = ('equip_id',)
    actions = ["export_as_csv"]

admin.site.register(EquipmentList, EquipmentListAdmin)
admin.site.register(ProjectName,ProjectNameAdmin)
admin.site.register(FacilityName, FacilityNameAdmin)
admin.site.register(AlarmList, AlarmListAdmin)
admin.site.register(EquipTagsList, EquipTagsListAdmin)
admin.site.register(EquipTagSP)
admin.site.register(KepwareModel,KepwareAdmin)

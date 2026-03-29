from django.contrib import admin
import csv
from django.http import HttpResponse
from data_logs.models import AlarmLog, EquipmentDataLog, ScriptLog ,UserAlarmLog, ExportReportLogs

class ExportCsvMixin:
    def export_as_csv(self, request, queryset, batch_size=5000000):
        queryset = queryset[:batch_size]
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

class AlarmLogAdmin(admin.ModelAdmin):
    list_display =['type','facility','i_o','name','priority','starttime','endtime','active','acknowledged']
    search_fields = ('facility__facility_name', 'i_o')


class EquipDataLogAdmin(admin.ModelAdmin, ExportCsvMixin):
    list_display =['tag_address','value','equip_id','facility','project_name','equip_name','active','logged_at_date',] 
    search_fields = ('tag_address__tag_address', 'tag_address__data_type')
    actions = ["export_as_csv"]

# Register your models here.
admin.site.register(AlarmLog,AlarmLogAdmin)
admin.site.register(EquipmentDataLog,EquipDataLogAdmin)
admin.site.register(ScriptLog)
admin.site.register(UserAlarmLog)
admin.site.register(ExportReportLogs)

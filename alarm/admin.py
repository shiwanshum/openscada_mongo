from django.contrib import admin
from .models import alarmlist,UserAlarmLogs,RepairTime

# Register your models here.
def make_active(modeladmin, request, queryset):
    queryset.update(active=True)
    make_active.short_description = "Mark selected alarms as Active"

# class alarmlogAdmin(admin.ModelAdmin):
#     list_display =['type', 'zone', 'name', 'priority', 'active', 'acknowledged']
#     ordering =['starttime']
#     actions =[make_active]

# class UserAlarmLogsAdmin(admin.ModelAdmin):
#     list_display =['alarmlog', 'user', 'action', 'changed_zone', 'changed_priority', 'created']
#     ordering =['created']

class RepairTimeAdmin(admin.ModelAdmin):
    list_display =['mttr', 'mtbf', 'created']

# admin.site.register(alarmlog, alarmlogAdmin)
admin.site.register(alarmlist)
# admin.site.register(UserAlarmLogs, UserAlarmLogsAdmin)
admin.site.register(RepairTime, RepairTimeAdmin)

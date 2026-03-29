from django.contrib import admin
from alert.models import Alert


# Register your models here.

class AlertDataAdmin(admin.ModelAdmin):
    list_display=['tag_address','tag_description','min_value','max_value','sms','sms_level','email','email_level','push']

admin.site.register(Alert,AlertDataAdmin)

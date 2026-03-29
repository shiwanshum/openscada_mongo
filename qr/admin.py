from django.contrib import admin
from qr.models import EquipmentMaintenance,EquipmentMaintenanceHistory,QrCodeIp

# Register your models here.

admin.site.register(EquipmentMaintenance)
admin.site.register(EquipmentMaintenanceHistory)
admin.site.register(QrCodeIp)
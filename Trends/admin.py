from django.contrib import admin
from .models import Trends, TrendsData

# Register your models here.
class TrendsAdmin(admin.ModelAdmin):
      list_display = ('fac_name', 'fac_tag_name', 'fac_tag_add')
admin.site.register(Trends,TrendsAdmin)
admin.site.register(TrendsData)

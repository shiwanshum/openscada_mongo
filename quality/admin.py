from django.contrib import admin
from .models import bodydata
from .models import model_cat, model_parts, parts_reasons

# Register your models here.
admin.site.register(bodydata)
admin.site.register(model_cat)
admin.site.register(model_parts)
admin.site.register(parts_reasons)

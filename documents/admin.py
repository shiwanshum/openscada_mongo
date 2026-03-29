from django.contrib import admin
from documents.models import Documents



class DocumentsAdmin(admin.ModelAdmin):
    class Meta:
        model = Documents
        feilds = ['project_name','facility_name','tag_address']
        search_fields = ['project_name','facility_name','tag_address','description','problem', 'user',]
        save_as = True
        save_on_top = True
    # actions = [mark_inactive, mark_active]
# Register your models here.
admin.site.register(Documents, DocumentsAdmin)

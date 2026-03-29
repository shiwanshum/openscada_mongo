from django.contrib import admin
from accounts.models import *
# Register your models here.

class ChatMessage(admin.TabularInline):
    model = ChatMessage
    

class ThreadAdmin(admin.ModelAdmin):
    inlines = [ChatMessage]
    class Meta:
        model = Thread 
         
class UserLevelAdmin(admin.ModelAdmin):
      list_display=['user_level']

admin.site.register(UserLevel,UserLevelAdmin)
admin.site.register(Thread, ThreadAdmin)
admin.site.register(UserProfile)
admin.site.register(LoginData)
admin.site.register(Departments)


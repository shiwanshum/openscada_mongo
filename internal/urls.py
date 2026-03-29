from django.urls import re_path
from internal import views
from internal.views import CreateTemplate, SvgEdit


app_name = "internal"

urlpatterns = [ 
		re_path(r'^create_template/$', CreateTemplate.as_view(), name='create_template'),
		re_path(r'^svgedit/$', SvgEdit.as_view(), name='svgedit'),

       

]

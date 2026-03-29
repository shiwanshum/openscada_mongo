"""openscada URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.urls import re_path, include
# from Dashboard import views
# from Configuration import views
# from accounts import views
# from documents import views
# from quality import views
# from pretreatment_data import views
# from reports import views
# from Trends import views
# from landingpage import views
from django.contrib.staticfiles.urls import staticfiles_urlpatterns, static
from django.conf import settings
admin.autodiscover()
import qr,alert


urlpatterns = [
    re_path(r'^api/', include('api.urls')),
    # re_path(r'^test/',include('testapp.urls')),
    re_path(r'^admin/', admin.site.urls),
    re_path(r'^',include('Dashboard.urls')),
    re_path(r'^', include('accounts.urls')),
    #re_path(r'^ajax_load_data/$', views.ajax_dashboard, name='ajax_dashboard'),
    #re_path(r'^data/$',views.data_change,name='data'),
    re_path(r'^', include('configuration.urls')),
    re_path(r'^', include('TagDatabase.urls')),
    re_path(r'^', include('alarm.urls')),
    re_path(r'^', include('reports.urls')),
    re_path(r'^', include('documents.urls')),
    re_path(r'^', include('quality.urls')),
    # re_path(r'^Robot/', include('robots.urls')),
    re_path(r'^scada/', include('scada.urls')),
    # re_path(r'^', include('PlantMimics.urls')),
    # re_path(r'^', include('sample_echart_filter.urls')),
    # re_path(r'^',include('pretreatment_data.urls')),
    re_path(r'^api-auth/', include('rest_framework.urls')),
    #re_path(r'^trends/', include('Trends.urls')),
    re_path(r'^qr/',include('qr.urls')),
    # re_path(r'^oee/',include('oee.urls')),
    re_path(r'^data_logs/',include('data_logs.urls')),
    re_path(r'^alert/',include('alert.urls')),





]   



urlpatterns += staticfiles_urlpatterns()
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

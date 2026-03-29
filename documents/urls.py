from django.urls import re_path
from documents import views



app_name = "documents"

urlpatterns = [
    re_path(r'^documents/$', views.documents, name='documents'),
    re_path(r'^user_manual/$', views.pdf_view, name='user_manual'),
    re_path(r'^documents/insert/$', views.documentsinsert, name='documents_insert'),
]

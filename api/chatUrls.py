from django.urls import re_path, include
from api import chatViews
urlpatterns = [
    re_path(r'^filter/$', chatViews.ChatFilter.as_view()),

]
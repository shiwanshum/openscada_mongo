from django.urls import re_path
from Dashboard import views
from django.contrib.auth.views import LoginView
from accounts import views
from accounts import utils
from accounts.authentication import JWTAuthLoginView
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy

app_name = "accounts"

urlpatterns = [
    re_path(r'^login/$', JWTAuthLoginView.as_view(template_name="accounts/login.html"), name='login'),
    # re_path(r'^login/$', views.login_auth, name='login'),

    re_path(r'^profile/(?P<username>\w+)/$', views.user_profile, name='profile'),
    re_path(r'^logout/$', views.user_logout, name='logout'),
    re_path(r'^chat/$', views.user_chat_room, name='chat'),
    re_path(r"^chat/(?P<username>[\w.@+-]+)", views.ThreadView, name="messages"),
    re_path(r'^layout/$', views.layout_customize, name='layout'),
    re_path(r'^dashboard/template1/$', views.layout_theme1, name='theme1'),
    re_path(r'^edit/dashboard/template1/$',
        views.edit_layout_theme1, name='edit_theme1'),
    re_path(r'^delete/dashboard/template1/$',
        views.delete_layout_theme1, name='edit_theme1'),    
    re_path(r'^dashboard/template2/$', views.layout_theme2, name='theme2'),
    re_path(r'^dashboard/template3/$', views.layout_theme3, name='theme3'),
    re_path(r'^get_fac/(?P<proj_name>[\w\-]+)/$', views.get_fac, name='get_fac'),
    re_path(r'^newuser/$', views.create_user, name='newuser'),
    re_path(r'^user_data/$', views.UserData.as_view(), name='Userdata'),
    re_path(r'^username/$', views.Update_user, name='Username'),
    re_path(r'^user_d/$', views.delete_user, name='User_d'),
    re_path(r'^user_e/$', views.email, name='User_e'),
    re_path(r'^user_m/$', views.mobile, name='User_m'),
    re_path(r'^otp/$', views.otp, name='otp'),
    
    re_path(r'^password_reset/$', auth_views.PasswordResetView.as_view(template_name='registration/password_reset_form.html',success_url=reverse_lazy('accounts:password_reset_done')), name='password_reset'),
    re_path(r'^password_reset/done/$', auth_views.PasswordResetDoneView.as_view(template_name='registration/password_reset_done.html'), name='password_reset_done'),
    re_path(r'^reset/(?P<uidb64>[0-9A-Za-z]+)-(?P<token>.+)/$', auth_views.PasswordResetConfirmView.as_view(template_name='registration/password_reset_confirm.html',success_url=reverse_lazy('accounts:password_reset_complete')),name='password_reset_confirm'),
    re_path(r'^reset/done/$', auth_views.PasswordResetCompleteView.as_view(template_name='registration/password_reset_complete.html'), name='password_reset_complete')




]

from django.contrib.auth.models import User
from django.contrib.auth.signals import user_logged_in, user_login_failed
from django.dispatch import receiver

def disable_update_last_login(sender, request, user, **kwargs):
    pass

def disable_login_failed(sender, credentials, **kwargs):
    pass

# Disconnect the update_last_login signal handler
try:
    from django.contrib.auth.models import update_last_login
    user_logged_in.disconnect(update_last_login, dispatch_uid='update_last_login')
except Exception:
    pass

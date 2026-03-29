from django.contrib.auth.models import User

def run():
    u = User.objects.get(username='dev_tips')
    u.set_password('dev@123456')
    u.save()

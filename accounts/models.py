from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
import datetime, sys
from PIL import Image
from io import BytesIO
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.db.models import Q
from Dashboard.models import TemplateName

# Create your models here.
class UserLevel(models.Model):
    user_level = models.CharField(max_length=50, blank=True, null=True)
    def __str__(self):
        return self.user_level

class Departments(models.Model):
    dept_name = models.CharField(max_length=200, null=True, blank=True)

    def __str__(self):
        if self.dept_name:
            return self.dept_name

class UserProfile(models.Model):
    user = models.OneToOneField(User,  on_delete=models.CASCADE)
    email = models.EmailField(default='', max_length=254, blank=True, null=True)
    phone = models.CharField(max_length=11,default='', blank=True, null=True)
    city = models.CharField(max_length=100,default='', blank=True, null=True)
    department = models.CharField(max_length=100,default='', blank=True, null=True)
    organisation = models.CharField(max_length=100,default='', blank=True, null=True)
    profile_photo = models.ImageField(upload_to='images/user/', null=True, blank=True)
    level = models.ForeignKey(UserLevel,on_delete=models.CASCADE, blank=True, null=True)
    logged_in = models.BooleanField(default=False)
    admin = models.BooleanField(default=False)
    created = models.DateTimeField(editable=False)
    modified = models.DateTimeField(editable=False)
    

    template = models.ForeignKey(TemplateName,on_delete=models.CASCADE, blank=True, null=True)


    def save(self, *args, **kwargs):
        ''' On save, update cerated and mofied '''
        self.modified = datetime.datetime.now()
        if not self.id:
            self.created = datetime.datetime.now()
        if self.profile_photo:
            im = Image.open(self.profile_photo)
            print (im.width)
            
            # print (im.height)
            print("opened")
            output = BytesIO()
            im = im.resize( (600,600) )
            print (im)
            print("resizexd")
            im.save(output, format='JPEG', quality=100)
            output.seek(0)
            self.profile_photo = InMemoryUploadedFile(output,'ImageField', "%s.jpg" %self.profile_photo.name.split('.')[0], 'image/jpeg', sys.getsizeof(output), None)
        return super(UserProfile, self).save(*args, **kwargs)

    def __str__(self):
        if self.user.email:
            return self.user.email
        else:
            return "Some user"







def create_profile(sender, **kwwargs):
    try:
        if kwwargs['created']:
            user = kwwargs['instance']
            if user and user.id:
                UserProfile.objects.get_or_create(user=user)
    except Exception:
        pass


try:
    post_save.connect(create_profile, sender=User)
except Exception:
    pass



class LoginData(models.Model):
    user_name = models.CharField(max_length=50, blank=True, null=True)
    user_device = models.CharField(max_length=50, blank=True, null=True)
    user_os = models.CharField(max_length=50, blank=True, null=True)
    user_ip = models.CharField(max_length=50, blank=True, null=True)
    user_login_time = models.CharField(max_length=50, blank=True, null=True)
    user_logout_time = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.user_name



class ThreadManager(models.Manager):
    def by_user(self, user):
        qlookup = Q(first=user) | Q(second=user)
        qlookup2 = Q(first=user) & Q(second=user)
        qs = self.get_queryset().filter(qlookup).exclude(qlookup2).distinct()
        return qs

    def get_or_new(self, user, other_username): # get_or_create
        username = user.username
        if username == other_username:
            return None
        qlookup1 = Q(first__username=username) & Q(second__username=other_username)
        qlookup2 = Q(first__username=other_username) & Q(second__username=username)
        qs = self.get_queryset().filter(qlookup1 | qlookup2).distinct()
        if qs.count() == 1:
            return qs.first(), False
        elif qs.count() > 1:
            return qs.order_by('timestamp').first(), False
        else:
            Klass = user.__class__
            print("********1-1-11-**************")
            print(other_username)
            print("**********************")
            user2 = Klass.objects.get(username=other_username)
            if user != user2:
                obj = self.model(
                        first=user, 
                        second=user2
                    )
                obj.save()
                return obj, True
            return None, False


class Thread(models.Model):
    first        = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chat_thread_first')
    second       = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chat_thread_second')
    updated      = models.DateTimeField(auto_now=True)
    timestamp    = models.DateTimeField(auto_now_add=True)
    
    objects      = ThreadManager()

    @property
    def room_group_name(self):
        return f'chat_{self.id}'

    def broadcast(self, msg=None):
        if msg is not None:
            broadcast_msg_to_chat(msg, group_name=self.room_group_name, user='admin')
            return True
        return False


class ChatMessage(models.Model):
    thread      = models.ForeignKey(Thread, null=True, blank=True, on_delete=models.SET_NULL)
    user        = models.ForeignKey(User, verbose_name='sender', on_delete=models.CASCADE)
    message     = models.TextField()
    timestamp   = models.DateTimeField(auto_now_add=True)
from django.shortcuts import render
from django.contrib.auth import  logout
from django.urls import reverse
from django.contrib.auth.models import User
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from accounts.models import *
from django.contrib.auth import  password_validation
from accounts.serializers import UserProfileSerializer
from django.contrib.auth.decorators import login_required
import json, requests, threading
from django import forms
from rest_framework.views import APIView
from rest_framework.response import Response
from django.forms.models import model_to_dict
from configuration.models import FacilityName,ProjectName
from .utils import get_equip_tags, send_sms_to_client 
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from Dashboard.models import *
from Dashboard.views import getChartData



def layout_customize(request):
    context = {}
    return render(request, 'layout.html', context)

def get_fac(request,proj_name):
    facility = FacilityName.objects.filter(project_name__project_name=proj_name).values('facility_name')
    fac_list = list(facility)
    return JsonResponse(fac_list, safe=False)


@csrf_exempt
def layout_theme1(request):
    context = {}
    context['facility'] = FacilityName.objects.all()
    context['project'] = ProjectName.objects.all()
    get_url = request.path.split('/')
    context['url'] = get_url[-2]
    print(context['url'])
    if request.method == "POST":
        html_snippet = request.POST.get('page_data')
        template = request.POST.get('template_name')
        temp_card_ids = request.POST.getlist('some1[]')

        graph_card1 = request.POST.get('graph_1')
        graph_card2 = request.POST.get('graph_2')
        graph_card3 = request.POST.get('graph_3')
        # pie_1 = request.POST.get('pie_1')
        # pie_2 = request.POST.get('pie_2')
        # pie_3 = request.POST.get('pie_3')
        graph_ids = {}
        graph_ids.update({'graph_1': graph_card1,
                          'graph_2': graph_card2,
                          'graph_3': graph_card3,
                        #   'pie_chart_1': pie_1,
                        #   'pie_chart_2': pie_2,
                        #   'pie_chart_3': pie_3,
                          })

        if TemplateName.objects.filter(template_name=template):
            print("IFFFFFFFFFFFFFFFF")
            template_name_objs = TemplateName.objects.get(
                template_name=template)
            template_name_objs.dashboard_html = html_snippet
            template_name_objs.template_name = template
            template_name_objs.temp_cards = temp_card_ids
            template_name_objs.save()
            for key, value in graph_ids.items():
                # template_field_obj_ins = TemplateName.objects.get(
                #     template_name=template)    
                template_field_objs = TemplateFields()
                template_field_objs.template = template_name_objs
                template_field_objs.card_name = key
                template_field_objs.card_ids = value
                template_field_objs.save()

        else:
            print("ELSEEEEEEEEEEEEEEEEEEEEEEEEEEE")
            template_name_objs = TemplateName()
            template_name_objs.dashboard_html = html_snippet
            template_name_objs.template_name = template
            template_name_objs.temp_cards = temp_card_ids
            template_name_objs.save()
            for key, value in graph_ids.items():
                template_field_obj_ins = TemplateName.objects.get(
                    template_name=template)
                template_field_objs = TemplateFields()
                template_field_objs.template = template_field_obj_ins
                template_field_objs.card_name = key
                template_field_objs.card_ids = value
                template_field_objs.save()

        template_obj_ins = TemplateName.objects.get(template_name=template)

        user_profile = UserProfile.objects.get(user=request.user)
        user_profile.template = template_obj_ins
        user_profile.save()
        return HttpResponseRedirect('/dashboard/template1/')
    return render(request, 'theme1.html', context)

@csrf_exempt
def delete_layout_theme1(request):
    context = {}
    context['facility'] = FacilityName.objects.all()
    context['project'] = ProjectName.objects.all()
    get_url = request.path.split('/')
    context['url'] = get_url[-2]
    if request.method == "POST":
        html_snippet = request.POST.get('page_data')
        template = request.POST.get('template_name')
        if  TemplateName.objects.get(template_name=template):
                template_obj_ins = TemplateName.objects.get(template_name=template)
                template_field_objs = TemplateFields.objects.filter(template=template_obj_ins).delete()
               
                

                user_profile = UserProfile.objects.get(user=request.user)
                user_profile.template=None
                user_profile.save()
                template_obj_ins.delete()
               
        return render(request, 'layout.html', context)        


@csrf_exempt
def edit_layout_theme1(request):
    # print(request.POST,'**************************************')
    context = {}
    context['facility'] = FacilityName.objects.all()
    context['project'] = ProjectName.objects.all()
    get_url = request.path.split('/')
    context['url'] = get_url[-2]
    print(context['url'])
    if request.method == "POST":
        print(request.POST, '****************************************************')
        html_snippet = request.POST.get('page_data')
        template = request.POST.get('template_name')
        temp_card_ids = request.POST.getlist('card1[]')

        graph_card1 = request.POST.get('graph_1')
        graph_card2 = request.POST.get('graph_2')
        graph_card3 = request.POST.get('graph_3')

        # pie_1 = request.POST.get('pie_1')
        # pie_2 = request.POST.get('pie_2')
        # pie_3 = request.POST.get('pie_3')
        graph_ids = {}
        graph_ids.update({'graph_1': graph_card1,
                          'graph_2': graph_card2,
                          'graph_3': graph_card3,
                        #   'pie_chart_1': pie_1,
                        #   'pie_chart_2': pie_2,
                        #   'pie_chart_3': pie_3,
                          })
        print(graph_ids)

        if TemplateName.objects.filter(template_name=template):
            template_name_objs = TemplateName.objects.get(
                template_name=template)
            template_name_objs.dashboard_html = html_snippet
            template_name_objs.template_name = template
            template_name_objs.temp_cards = temp_card_ids
            template_name_objs.save()
            print(template_name_objs.id, 'if ****************')
            for key, value in graph_ids.items():
                template_field_obj_ins = TemplateFields.objects.get(
                    template__template_name=template, card_name=key)
                template_field_obj_ins.card_name = key
                template_field_obj_ins.card_ids = value
                template_field_obj_ins.save()

        else:
            template_name_objs = TemplateName()
            template_name_objs.dashboard_html = html_snippet
            template_name_objs.template_name = template
            template_name_objs.temp_cards = temp_card_ids
            template_name_objs.save()
            print(template_name_objs, 'else ****************')
            for key, value in graph_ids.items():
                # template_field_obj_ins = TemplateName.objects.get(template_name=template)
                template_field_objs = TemplateFields()
                template_field_objs.template = template
                template_field_objs.card_name = key
                template_field_objs.card_ids = value
                template_field_objs.save()
                print(template_field_obj_ins, 'else for ****************')

        template_obj_ins = TemplateName.objects.get(template_name=template)

        user_profile = UserProfile.objects.get(user=request.user)
        user_profile.template = template_obj_ins
        user_profile.save()
        return HttpResponseRedirect('/')
    return render(request, 'Dashboard/edit-dashboard.html', context)

@csrf_exempt
def layout_theme2(request):
    context = {}
    context['facility'] = FacilityName.objects.all()
    context['project'] = ProjectName.objects.all()
    return render(request, 'theme2.html', context)

@csrf_exempt
def layout_theme3(request):
    context = {}
    context['facility'] = FacilityName.objects.all()
    context['project'] = ProjectName.objects.all()
    return render(request, 'theme3.html', context)

# Create your views here.
def user_logout(request):
    logout(request)
    response = HttpResponseRedirect('/login/')
    response.delete_cookie('jwt_token')
    return response

@login_required(login_url='/login/')
def user_profile(request, username):
    context = {}
    context['profile'] = UserProfile.objects.get(user__username = request.user.username)
    if request.method == "POST":
        user_data = User.objects.get(id=request.user.id)
        user_data.first_name = request.POST.get('f_name')
        user_data.last_name = request.POST.get('l_name')
        if request.POST.get('password') != '':
            user_data.password = request.POST.get('password')
        user_data.save()
        context['profile'].email = request.POST.get('email')
        context['profile'].phone = request.POST.get('phone')
        context['profile'].city = request.POST.get('city')
        if 'profile_img' in request.FILES:
            context['profile'].profile_photo = request.FILES['profile_img']
        context['profile'].save()
        return HttpResponseRedirect('/profile/'+str(request.user.username))
    return render(request, 'accounts/profile.html', context)



# def login_success(request):
#     """
#     Redirects users based on whether they are in the admins group
#     """
#     if request.user.groups.filter(name="admins").exists():
#         # user is an admin
#         return render(request, 'accounts/profile.html', context)
#     else:
#         return redirect("other_view")

@login_required(login_url='/login/')
def user_chat_room(request):
    context = {}
    context['users'] = UserProfile.objects.all().exclude(user__id=request.user.id)
    for user in context['users']:
        last_message_to_me = ChatMessage.objects.filter(thread__first__username = request.user.username, thread__second__username = user.user.username)[:1]
        print(last_message_to_me)
    return render(request, 'accounts/chat.html', context)
    
@login_required(login_url='/login/')
def ThreadView(request, username):
    context = {}
    context['messages'] = []
    context['other_user'] = UserProfile.objects.get(user__username=username)
    context['users'] = UserProfile.objects.all().exclude(user__id=request.user.id)
    context['obj'], created    = Thread.objects.get_or_new(request.user, username)
    for data in context['obj'].chatmessage_set.all():
        print(data.thread.id)
        context['messages'].append({
            "message":data.message,
            "user_full_name": data.user.first_name + ' ' + data.user.last_name,
            "user":data.user.id,
            "thread_id": data.thread.id,
            "time": data.timestamp
        },)
    #     # print(data)
    #     # print("-------------------------")
    # # print(messages)
    #     return JsonResponse(messages,  safe=False)
    return render(request, 'accounts/detail-chat.html', context)    

def create_user(request):
    context = {}
    context['levels'] = UserLevel.objects.all()

    context['departments'] = Departments.objects.all()
    context['user_data']=UserProfile.objects.all()
    
    
    if request.method == "POST":
        

        user = User()
        user.username = request.POST.get('usernames')
        user.first_name = request.POST.get('first')
        user.last_name = request.POST.get('last')
        user.email = request.POST.get('email1')
        
       

        if request.POST.get('passwords') != '':
            user.set_password(request.POST.get('passwords'))
            
            
        user.save()
        user_p = UserProfile.objects.get(user__username= request.POST.get('usernames'))
        user_l = UserLevel.objects.get(user_level= request.POST.get('levels')) 
        user_p.email=request.POST.get('email1')
        user_d = Departments.objects.get_or_create(dept_name= request.POST.get('departments'))[0]
        user_p.phone=request.POST.get('mobile1')
        user_p.profile_photo=request.FILES.get('profile_pic')
        user_p.level=user_l
        user_p.department=request.POST.get('departments')
        if request.POST.get('admin'):
            user_p.admin=True
        user_p.save()
        sms_body = "Welcome to I-tips.Thank you for registrations \n\n I-Tips"
        sms = threading.Thread(target=send_sms_to_client, args=(sms_body,user_p.phone))
        sms.start()
    return render(request,'accounts/newuser.html',context)


class UserData(APIView):
       
        
       def post(self, request, format=None):
            # print("CHECK",request.POST)
            try:
                user = User()
                username = UserProfile.objects.get(user__username=request.POST.get('username'))
                user.username = request.POST.get('username')
                print(user)
                return Response(True)
            except:
                return Response(False)


def Update_user(request, format=None):
    print("CHECK",request.POST)
    
    user_n=request.POST.get('head1')
    print(user_n)
    user=User.objects.get(username=user_n)
    username = UserProfile.objects.get(user__username=user_n)
    print("hiii")
    # user_l = UserLevel.objects.get(user_level= request.POST.get('levels2'))
    if username :
        print("OKKK")
        user.email = request.POST.get('email2')
        user.save()
        print("OKKK")
        username.email=request.POST.get('email2')
        username.phone=request.POST.get('mobile2')
        print('kkkk',request.FILES.get('profile_pic1'))
        if request.FILES.get('profile_pic1')!=None:
            print('jijiji')
            username.profile_photo=request.FILES.get('profile_pic1') 
        print('kkkk',request.FILES.get('profile_pic2'))    
        if request.FILES.get('profile_pic1') ==None:
            print("jjjjjjjjj")
            username.profile_photo=username.profile_photo
       
        username.level=UserLevel.objects.get(user_level= request.POST.get('levels2'))
        username.department=request.POST.get('departments1')
        if request.POST.get('admin1'):
            username.admin=True
        else:
            username.admin=False
        username.save()
        print("OKKK",email)
    return HttpResponseRedirect('/newuser/')


def delete_user(request, format=None):
    user=User.objects.get(username=request.POST.get('usernames'))
    username = UserProfile.objects.get(user__username=request.POST.get('usernames'))
    user.delete()
    # username = UserProfile.objects.get(user__username=request.POST.get('usernames'))
    username.delete()
    print("delete")
    return HttpResponseRedirect('/newuser/')

def email(request):
    if request.method == "POST":
        try:
            User.objects.get(email=request.POST.get('email1'))
            print("EMAIL")
            form_error_message='This email address is already in use'
            return JsonResponse(form_error_message,safe=False)
        except:
            form_error_message=""
            return JsonResponse(form_error_message,safe=False)
def mobile(request):
    if request.method == "POST":
        try:
            UserProfile.objects.get(phone=request.POST.get('mobile'))
            print("EMAIL")
            form_error_message='This Phone address is already in use'
            return JsonResponse(form_error_message,safe=False)
        except:
            form_error_message=""
            return JsonResponse(form_error_message,safe=False)               

def otp(request):

    context = {}
    return render(request,'accounts/otp_page.html',context)


def login_auth(request):
    context = {}
    print("********------------***********")
    # customer_name = Client.objects.get(name=request.tenant.name).name
    # context['name'] = customer_name
    if request.method == "POST":
        username = request.POST.get('account_name')
        password = request.POST.get('password')
        print(username, password)
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user=user)
            print("Logged in")
            return redirect('/')
        else:
            context['err_msg'] = "You have Entered Wrong Username or Password, Please Check and Try Again"

    return render(request, 'accounts/login.html', context)    



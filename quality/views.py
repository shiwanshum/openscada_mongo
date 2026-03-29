from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import bodydata, model_cat, model_parts, parts_reasons
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json
from quality.serializers import BodyDataSerializer
# import win32com.client
from django.http import HttpResponse, HttpResponseRedirect



# Create your views here.
@login_required(login_url='/login/')
def quality(request):
    return render(request , 'Quality/quality.html')

@csrf_exempt
def preinspection(request):
    context = {}
    if request.POST.get('val_id') == None:
        model_id = 1
    else:
        model_id = request.POST.get('val_id')
    context['vin_no'] = bodydata.objects.all()
    context['model_parts'] = model_parts.objects.filter(model_id=str(model_id)).values('model_id','parts_name','model_id__model_name','parts_photo')

    # if request.method == "POST":
    #     data =  bodydata.objects.get(vinno = request.POST.get('vin_no'))
        
    #     return JsonResponse(data, safe=False)

    return render(request , 'Quality/preinspect.html', context)

@csrf_exempt
def Models(request):
    context = {}
    context['models'] = model_cat.objects.all()
    if request.method == "POST" and 'add' in request.POST:
        model = model_cat()
        model.model_name = request.POST.get('name')
        model.model_photo = request.FILES.get('image')
        model.save()
        return HttpResponseRedirect('/model/')

    if request.method == "POST" and 'delete' in request.POST:
        model = model_cat.objects.filter(id=request.POST.get('id')).delete()
        return HttpResponseRedirect('/model/')

    if request.method == "POST" and 'update' in request.POST:

        try:
            m = model_cat.objects.get(id=request.POST.get('update'))
            m.model_name = request.POST.get('name')
            m.model_photo = request.FILES.get('image')
            m.save()
        except Exception as e:
            raise e
        return HttpResponseRedirect('/model/')

    return render(request , 'Quality/model.html', context)

@csrf_exempt
def modelPartUpdate(request):
    context = {}

    if request.method == "POST" and 'id' in request.POST:
        part = model_parts.objects.get(id=request.POST.get('id'))
        delete = part.delete()

    if request.method == "POST" and 'add-part' in request.POST:
        parent_model = model_cat.objects.get(model_name= request.POST.get('part-model'))
        part = model_parts()
        part.parts_name = request.POST.get('add-part')
        part.model = parent_model
        part.parts_photo = request.FILES.get('image')
        part.save()
        reasons = request.POST.getlist('reason[]')
        for reason in reasons:
            part_reason = parts_reasons()
            part_reason.reason_name = reason
            part_reason.parts_name_fk = part
            part_reason.save()


    if request.method == "POST" and 'update-part' in request.POST:
        part = model_parts.objects.get(id=request.POST.get('update-part'))
        part.parts_name = request.POST.get('part-name')
        part.parts_photo = request.FILES.get('part-image')
        part.save()
        reasons = request.POST.getlist('reason[]')
        for reason in reasons:
            part_reason = parts_reasons.objects.get(reason_name=request.POST.getlist('reason[0]'))
            print(reason)
        try:
            print(part_reason)
        except:
            pass
    # if request.method == "GET":
    return HttpResponseRedirect('/model/')

# @csrf_exempt
# def inspection1(request):
#     if request.method == "POST":
#         vinno = request.POST.get('vinno')
#         print(vinno)
#         model_name = request.POST.get('model')
#         dump = bodydata.objects.filter(vinno=vinno)
#         data = []
#         parts_1 = []
#         for a in dump:
#             data.append({
#             # "image":parts.model.model_photo,
#             "model":a.model,
#             "color":a.color,
#             "vinno":a.vinno,
#             "ptzone1temp":a.ptzone1temp,
#             "ptzone2temp":a.ptzone2temp,
#             "ptzone3temp":a.ptzone3temp,
#             "ptzone4temp":a.ptzone4temp,
#             "ptzone5temp":a.ptzone5temp,
#             "dryofftempin":a.dryofftempin,
#             "dryofftempout":a.dryofftempout,
#             "paintboothtempin":a.paintboothtempin,
#             "paintboothtempout":a.paintboothtempout,
#             "paintboothhumidityin":a.paintboothhumidityin,
#             "paintboothhumidityout":a.paintboothhumidityout,
#             })

#             parts = model_parts.objects.filter(model__model_name=a.model)


#             for b in parts:

#                 parts_1.append({
#                 "parts_name":b.parts_name,
#                 "image":b.parts_photo.url,
#                 "id": b.id
#                 })

#         return JsonResponse({'data':data , 'parts':parts_1}, safe=False)

@csrf_exempt
def bodycheck(request):
    
    # if request.is_ajax():
    #     pythoncom.CoInitialize()
    #     client = win32com.client.Dispatch('OpcLabs.EasyOpc.DataAccess.EasyDAClient')
    #     trigger = client.ReadItemValue('', 'Kepware.KEPServerEX.V6', '_System._Time_Second')

    #     c = {'trigger': trigger}
    #     return JsonResponse(c)

    # else:

    return render(request, 'Quality/preinspect.html', context)

@csrf_exempt
def partsreason(request):
    if request.method == "POST":
        part_name_ajax = request.POST.get('butid')
        print(part_name_ajax)
        dump = parts_reasons.objects.filter(parts_name_fk__id=part_name_ajax)
        print(dump)
        data = []
        for a in dump:
            data.append({"reason_name":a.reason_name,
                         "reason_id":a.id,})
            print(a.id)
        return JsonResponse({'data':data }, safe=False)







@csrf_exempt
@login_required(login_url='/login/')
def trace(request):
    data = bodydata.objects.all()
    return render(request , 'Quality/trace.html' , {'data': data})


@csrf_exempt
def inspection_new_data(request):
    print("Enetered new data method")
    context = {}
    if request.method == "POST":
        vinno = request.POST.get('vin_no')
        data = bodydata.objects.get(vinno=vinno)
        serializer =  BodyDataSerializer(data)
        print(serializer.data)
        context['data'] = serializer.data
        return JsonResponse(json.loads(serializer.data), safe=False)
    return render(request,'Quality/trace.html' , context )

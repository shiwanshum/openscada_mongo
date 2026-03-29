from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from documents.models import Documents
from django.views.decorators.csrf import csrf_protect, csrf_exempt
import json
from urllib import parse
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from configuration.models import *
from django.http import FileResponse, Http404

# Create your views here.


def pdf_view(request):
    try:
        return FileResponse(open('db_data_csv/i-TIPS_Application_Manual.pdf', 'rb'), content_type='application/pdf')
    except FileNotFoundError:
        print("filenotfound")
        raise Http404()


@login_required(login_url='/login/')
def documents(request):
    context = {}
    context['docs'] = Documents.objects.all()
    context['project'] = ProjectName.objects.all()
    context['facility'] = FacilityName.objects.all()
    return render(request, "Documents/view_all.html", context)




@csrf_exempt
# @login_required(login_url='/login/')
def documentsinsert(request):

    if request.method == "POST":
        if 'id' in request.POST:
            docu = Documents.objects.get(id=request.POST.get("id"))
            if 'project' in request.POST:
                docu.project_name=ProjectName.objects.get(project_name=request.POST.get("project"))
            if 'facility' in request.POST:
                docu.facility_name =FacilityName.objects.get(facility_name=request.POST.get("facility"),
                                                            project_name__project_name=request.POST.get("project"))
            if 'equip_id' in request.POST:
                docu.equipment_name =EquipmentList.objects.get(facility__facility_name=request.POST.get("facility"),
                                                                equip_id=request.POST.get('equip_id'))
            if 'problem' in request.POST:
                docu.problem = request.POST.get("problem")
            if 'description' in request.POST:
                docu.description = request.POST.get("description")
            if 'file' in request.FILES:
                docu.document = request.FILES.get("file")
            docu.save()    
        else:
            doc = Documents()
            doc.user = request.user 
            doc.project_name=ProjectName.objects.get(project_name=request.POST.get("project"))
            doc.facility_name =FacilityName.objects.get(facility_name=request.POST.get("facility"),
                                                        project_name__project_name=request.POST.get("project"))
            doc.equipment_name =EquipmentList.objects.get(facility__facility_name=request.POST.get("facility"),
                                                                equip_id=request.POST.get('equip_id'))
            doc.problem = request.POST.get("problem")
            doc.description = request.POST.get("description")
            doc.document = request.FILES.get("file")
            doc.save()
        return HttpResponseRedirect('/documents/')

    if request.method == "DELETE":
        doc_row = dict(parse.parse_qs(request.body.decode('utf-8')))
        delete_doc = Documents.objects.get(id=' '.join(doc_row['id'])).delete()


    return render(request, "Documents/view_all.html")

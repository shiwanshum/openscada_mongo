from django.shortcuts import render
from .forms import TagInsert
from .models import TagData
from django.core.exceptions import ObjectDoesNotExist

# Create your views here.
from django.contrib.auth.decorators import login_required
@login_required(login_url='/login/')
def InserTags(request):
    Taghtml = TagInsert()
    fields = TagData.objects.all().order_by('id')
    if request.method == "POST":
        server_name = request.POST.get('Server' or None)
        group_name = request.POST.get('Group' or None)
        tag_name = request.POST.get('Tag' or None)

        try:
            check = TagData.objects.get(TagName=tag_name)
            return render(request, "TagDatabase/taginsert.html", {"message":"Duplicate Entry is Provided"})
        except ObjectDoesNotExist:
            EnterData = TagData(ServerName=server_name , GroupName=group_name , TagName = tag_name)
            EnterData.save()



    context={
        "Taghtml": Taghtml,
        "fields": fields
    }
    return render(request, "TagDatabase/taginsert.html", context)

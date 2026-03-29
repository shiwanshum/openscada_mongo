from django.shortcuts import render
from django.views import View
from .models import FacilityDetailsModel
# Create your views here.


class CreateTemplate(View):
    def get(self, request):
    	context = {}
    	context['facilities']= FacilityDetailsModel.objects.all()
    	print("dafdsgdsg", context['facilities'])
    	return render(request,'internal/config.html', context)


class SvgEdit(View):
    def get(self, request):
    	context = {}
    	return render(request,'internal/svgedit.html', context)
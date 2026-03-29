from django.db import models
from configuration.models import ProjectName,FacilityName

# Create your models here.

class ProjectFacProcessFlow(models.Model):
	project_name = models.ForeignKey(ProjectName, on_delete=models.CASCADE, blank=True, null=True)
	facility_name = models.ForeignKey(FacilityName, on_delete=models.CASCADE, blank=True, null=True)
	svg_html = models.TextField(null=True, blank=True)

	def __str__(self):
		return str(self.facility_name)

class TemplateName(models.Model):

	template_name = models.CharField(max_length=100,blank=True, null=True)
	dashboard_html = models.TextField(null=True, blank=True)
	temp_cards = models.TextField(null=True, blank=True)

	def __str__(self):
		return self.template_name

class TemplateFields(models.Model):

	template = models.ForeignKey(TemplateName, on_delete=models.CASCADE, blank=True, null=True)
	card_name = models.CharField(max_length=100, blank=True, null=True)
	card_ids =models.TextField(null=True, blank=True)
	# graph_card1 = models.TextField(null=True, blank=True)
	# graph_card2 = models.TextField(null=True, blank=True)
	# graph_card3 = models.TextField(null=True, blank=True)
	# pie_card1 = models.TextField(null=True, blank=True)
	# pie_card2 = models.TextField(null=True, blank=True)
	# pie_card3 = models.TextField(null=True, blank=True)
	# dashboard_pref = models.TextField(null=True, blank=True)



 #    dashboard_ids = models.TextField(null=True, blank=True)
 #    graph_ids = models.TextField(null=True, blank=True)



# from django.db import models

# # Create your models here.

# class TemplateName(models.Model):

# 	template_name = models.CharField(max_length=100,blank=True, null=True)
# 	dashboard_html = models.TextField(null=True, blank=True)
# 	temp_cards = models.TextField(null=True, blank=True)

# 	def __str__(self):
# 		return self.template_name

# class TemplateFields(models.Model):

# 	template = models.ForeignKey(TemplateName, on_delete=models.CASCADE, blank=True, null=True)
# 	card_name = models.CharField(max_length=100, blank=True, null=True)
# 	card_ids =models.TextField(null=True, blank=True)
# 	# graph_card1 = models.TextField(null=True, blank=True)
# 	# graph_card2 = models.TextField(null=True, blank=True)
# 	# graph_card3 = models.TextField(null=True, blank=True)
# 	# pie_card1 = models.TextField(null=True, blank=True)
# 	# pie_card2 = models.TextField(null=True, blank=True)
# 	# pie_card3 = models.TextField(null=True, blank=True)
# 	# dashboard_pref = models.TextField(null=True, blank=True)



#  #    dashboard_ids = models.TextField(null=True, blank=True)
#  #    graph_ids = models.TextField(null=True, blank=True)

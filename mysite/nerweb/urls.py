from django.urls import path
from django.urls import path

from . import views

urlpatterns = [
    path('get_ner_result', views.get_ner_result),
    path('submitData', views.submitData),
    path('load_model', views.load_model),
    path('get_model_list', views.get_model_list),
    path('get_caseId_list', views.get_caseId_list),
    path('get_mass_function_result', views.get_mass_function_result),
    path('save_prediction_syndrome', views.save_prediction_syndrome),
]

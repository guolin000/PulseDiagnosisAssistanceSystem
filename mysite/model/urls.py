from django.urls import path
from . import views

urlpatterns = [
    path('get_model_list', views.get_model_list),
    path('delete_model', views.delete_model),
    path('delete_result', views.delete_result),
    path('add_model', views.add_model),
    path('trainmodel', views.trainmodel),
    path('last_train_log', views.last_train_log),
    path('get_model_train_result_list', views.get_model_train_result_list),
    path("model_train_log_downLoad", views.model_train_log_downLoad)

]

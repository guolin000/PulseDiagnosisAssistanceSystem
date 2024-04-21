from django.contrib import admin
from .models import ModelTrain, ModelList, ModelTrainResult
from .views import model_train, model_List,model_train_result

admin.site.site_header = '智联脉语—脉诊学习体验平台'  # 设置header
admin.site.site_title = '智联脉语—脉诊学习体验平台'  # 此处设置页面头部标题


class ShowModelListAdmin(admin.ModelAdmin):

    def changelist_view(self, request, extra_content=None):  # 模型训练渲染页面重写
        return model_List(request)


admin.site.register(ModelList, ShowModelListAdmin)


class ModelTrainAdmin(admin.ModelAdmin):
    def changelist_view(self, request, extra_content=None):  # 模型训练渲染页面重写
        return model_train(request)


admin.site.register(ModelTrain, ModelTrainAdmin)


class ShowModelTrainResultAdmin(admin.ModelAdmin):
    def changelist_view(self, request, extra_content=None):  # 模型训练结果展示页面重写
        return model_train_result(request)


admin.site.register(ModelTrainResult, ShowModelTrainResultAdmin)

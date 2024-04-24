from django.contrib import admin  # 引入Django的admin模块
# 从当前包中引入entityType和annotationDataManagement模型
from .models import entityType, annotationDataManagement
# 从当前包中引入entityType_web和annotationDataManagement_web视图函数
from .views import entityType_web, annotationDataManagement_web


# from mysite.model import views
# 标注数据管理
admin.site.site_header = '智联脉语—脉诊学习体验平台'  # 设置header
admin.site.site_title = '智联脉语—脉诊学习体验平台'  # 此处设置页面头部标题

# ,ner_static
class entityTypeAdmin(admin.ModelAdmin):
    """ 定义entityType模型的管理器类 """
    def changelist_view(self, request, extra_content=None):  # 实体类型统计渲染页面重写
        """ 重写changelist_view方法，实现实体类型统计渲染页面 """
        return entityType_web(request)


admin.site.register(entityType, entityTypeAdmin)  # 注册entityType模型，并使用entityTypeAdmin作为管理器类


class annotationDataManagementAdmin(admin.ModelAdmin):
    """ 定义annotationDataManagement模型的管理器类 """
    def changelist_view(self, request, extra_content=None):  # 标注数据列表渲染页面重写
        """ 重写changelist_view方法，实现标注数据列表渲染页面 """
        return annotationDataManagement_web(request)


# 注册annotationDataManagement模型，并使用annotationDataManagementAdmin作为管理器类。实现了在后台系统中对模型进行管理的功能。
admin.site.register(annotationDataManagement, annotationDataManagementAdmin)

"""
该段代码主要实现了两个管理器类：entityTypeAdmin和annotationDataManagementAdmin。
这两个类继承了Django的ModelAdmin类，并重写了其中的changelist_view方法，用于实现实体类型统计和标注数据列表的渲染页面。
同时，通过调用admin.site.register方法，将这两个模型和对应的管理器类注册到Django的后台管理页面中。
"""

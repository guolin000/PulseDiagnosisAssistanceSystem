from django.contrib import admin
from .models import CaseDataManagement, CaseStatistics
# from .views import caseDataManagement_web, caseStatistics_web


class CaseDataManagementAdmin(admin.ModelAdmin):
    """ 定义CaseDataManagement模型的管理器类 """

    def changelist_view(self, request, extra_content=None):
        """ 重写changelist_view方法，实现病例数据管理渲染页面 """
        return caseDataManagement_web(request)


# 注册CaseDataManagement模型，并使用CaseDataManagementAdmin作为管理器类。实现了在后台系统中对模型进行管理的功能。
admin.site.register(CaseDataManagement, CaseDataManagementAdmin)


class CaseStatisticsAdmin(admin.ModelAdmin):
    """ 定义annotationDataManagement模型的管理器类 """

    def changelist_view(self, request, extra_content=None):
        """ 重写changelist_view方法，实现病例数据统计渲染页面 """
        return caseStatistics_web(request)


# 注册CaseStatistics模型，并使用CaseStatisticsAdmin作为管理器类。实现了在后台系统中对模型进行管理的功能。
admin.site.register(CaseStatistics, CaseStatisticsAdmin)

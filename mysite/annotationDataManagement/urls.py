from django.urls import path
from . import views, caseDataStatistics

urlpatterns = [
    # 获取电子病历列表
    path('get_medical_record_list', views.get_medical_record_list),
    # 获取命名实体统计
    # path('get_entity_statistics', views.get_entity_statistics),
    path('add_case', views.add_case),
    path('modify_case', views.modify_case),

    path('confirm_changes_case', views.confirm_changes_case),
    path('get_case_statistics', caseDataStatistics.merge_returns),
    # 通过record_id删除病历记录和实体记录
    path('delete_medical_record_Detail', views.delete_medical_record_Detail),
    # 通过record_id获取病历和实体详情
    path('get_medical_record_Detail', views.get_medical_record_Detail),
    # 更新实体标记的信息
    path('updateData', views.updateData),
    # 标注的电子病历下载
    # path('downLoad', views.downLoad),
    path('downLoad', caseDataStatistics.case_download),
    path('search_case_id', caseDataStatistics.search_case_id),

]

import sys

from django.shortcuts import render

sys.path.append("..")


# 将当前文件所在的目录的上一级目录加入Python模块搜索路径，这样就可以在当前文件中引用上一级目录中的模块了。


def entityType_web(request):
    """ 实体类型统计web页面 """
    return render(request, 'entityTypeSt1aticLyc.html')


def annotationDataManagement_web(request):
    """ 标注数据管理web页面 """
    return render(request, 'annotationDataManagement_web.html')

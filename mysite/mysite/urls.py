"""mysite URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls import include

urlpatterns = [
    path('admin/', admin.site.urls),  # admin.site.urls 是 Django 自带的管理后台 URL 配置，它包含了一系列的 URL 规则，用于管理后台相关的操作。
    # path('nerweb/', include('nerweb.urls')),
    path('annotationDataManagement/', include('annotationDataManagement.urls')),
    # path('annotationDataManagement/', include('caseDataOperation.urls')),
    # path('model/', include('model.urls')),
    path('nerweb/', include('nerweb.urls')),
    path('model/', include('model.urls')),
]

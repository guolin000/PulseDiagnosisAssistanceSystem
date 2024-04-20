from django.db import models
from django.contrib.auth.models import User  # 引入Django内置的用户模型
# 文件包含了用于定义数据库模型的 Python 类，可以定义数据表中的各个字段和属性，并通过 Django 提供的 API 来实现对数据库的访问和操作。


class CaseDataManagement(models.Model):
    """ 病例数据管理的数据库模型，用于定义需要保存的数据类型和结构。 """
    name = models.CharField('病例数据管理de模型1', max_length=100)  # 字符串类型的name字段，用于存储实体类型的名称

    class Meta:
        verbose_name = "病例数据管理"  # 模型在Django后台中显示的名称
        verbose_name_plural = verbose_name  # 模型名称的复数形式，用于显示在Django后台中的菜单中


class CaseStatistics(models.Model):
    """ 病例数据统计的数据库模型，用于定义需要保存的数据类型和结构。 """
    name = models.CharField('病例数据统计de模型2', max_length=100)  # 字符串类型的name字段，用于存储实体类型的名称

    class Meta:
        verbose_name = "病例数据统计"  # 模型在Django后台中显示的名称
        verbose_name_plural = verbose_name  # 模型名称的复数形式，用于显示在Django后台中的菜单中

from django.db import models  # 引入Django的models模块
from django.contrib.auth.models import User  # 引入Django内置的用户模型


# 定义模型，在系统左侧的该应用目录下显示
class entityType(models.Model):
    """ 定义实体类型模型，用于实体数据统计 """
    # 字符串类型的name字段，用于存储实体类型的名称
    name = models.CharField('模型1', max_length=100)

    class Meta:
        verbose_name = "病例数据统计"  # 模型在Django后台中显示的名称
        verbose_name_plural = verbose_name  # 模型名称的复数形式，用于显示在Django后台中的菜单中


class annotationDataManagement(models.Model):
    """ 定义标注数据管理模型，用于标注病历展示 """
    # 字符串类型的name字段，用于存储标注数据的名称
    name = models.CharField('模型2', max_length=100)

    class Meta:
        verbose_name = "病例数据管理"    # 模型在Django后台中显示的名称
        verbose_name_plural = verbose_name   # 模型名称的复数形式，用于显示在Django后台中的菜单中


"""
该段代码定义了两个Django模型类：entityType和annotationDataManagement。
其中，entityType模型类包含了一个字符串类型的name字段，用于存储实体类型的名称；
annotationDataManagement模型类也包含了一个字符串类型的name字段，用于存储标注数据的名称。

在每个模型类中，通过Meta类定义了该模型在Django后台中的显示名称和复数形式名称。
这些名称用于在系统左侧的应用目录下显示，以方便用户快速找到相关功能。
"""
from django.db import models
from django.contrib.auth.models import User


class ner(models.Model):
    # name = models.CharField('模型', max_length=100)
    class Meta:
        verbose_name = "中医证型诊断"
        # 单数形式显示的字段
        verbose_name_plural = verbose_name

class nerStatic(models.Model):
    # name = models.CharField('模型', max_length=100)
    class Meta:
        verbose_name = "命名实体统计"
        # 单数形式显示的字段
        verbose_name_plural = verbose_name




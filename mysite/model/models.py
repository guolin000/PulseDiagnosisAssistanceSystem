from django.db import models
from django.contrib.auth.models import User


class ModelList(models.Model):
    # # name = models.CharField('模型名称', max_length=100)
    # model_name = models.CharField('模型名称', max_length=100)
    # is_active = models.CharField('是否已经训练', max_length=10, default='否',)
    # add_user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='添加用户')
    # # created_time，我们使用了DateTimeField字段，添加了一个auto_now_add参数，自动获取添加时间！
    # created_time = models.DateTimeField('添加时间', auto_now_add=True)

    class Meta:
        verbose_name = "模型列表展示"
        # 单数形式显示的字段
        verbose_name_plural = verbose_name
        # 复数形式显示字段，默认admin后台显示复数形式


class ModelTrain(models.Model):
    class Meta:
        verbose_name = "模型训练与测试"
        # 单数形式显示的字段
        verbose_name_plural = verbose_name
        # 复数形式显示字段，默认admin后台显示复数形式


class ModelTrainResult(models.Model):
    # model_name = models.CharField('模型名称', max_length=100)
    # model_params = models.CharField('模型参数', max_length=100)
    # model_train_result = models.CharField('训练和测试结果', max_length=100)
    # add_user = models.ForeignKey(Us er, on_delete=models.CASCADE, verbose_name='训练用户')
    # # created_time，我们使用了DateTimeField字段，添加了一个auto_now_add参数，自动获取添加时间！
    # created_time = models.DateTimeField('创建时间', auto_now_add=True)
    class Meta:
        verbose_name = "模型训练结果展示"
        # 单数形式显示的字段
        verbose_name_plural = verbose_name
        # 复数形式显示字段，默认admin后台显示复数形式

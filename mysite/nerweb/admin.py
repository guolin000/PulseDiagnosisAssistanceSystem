from django.contrib import admin
from .models import ner, nerStatic
# from mysite.model import views
from .views import ner_web


class nerAdmin(admin.ModelAdmin):
    def changelist_view(self, request, extra_content=None):  # 命名实体识别页面渲染页面重写
        return ner_web(request)


admin.site.register(ner, nerAdmin)


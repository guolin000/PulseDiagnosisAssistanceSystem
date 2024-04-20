from django.apps import AppConfig


class CasedataoperationConfig(AppConfig):
    """
    Django 应用程序配置。
    此配置类可用于自定义应用程序的各个方面，例如数据库设置、URL 配置等。
    当此应用程序包含在 Django 项目中时，会自动加载 AppConfig 实例并应用其设置。
    """
    default_auto_field = 'django.db.models.BigAutoField'  # 设置默认的自动增长字段为BigAutoField
    name = 'caseDataOperation'      # name 指定了应用的名称，必须与应用目录的名称相同。
    verbose_name = '病例数据操作'  # 应用的中文名称.verbose_name 属性指定了应用在 Django 后台系统中显示的名称，可以是任何字符串。

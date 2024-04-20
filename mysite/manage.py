#!/usr/bin/env python
""" Django 用于管理任务的命令行实用程序。 """
import os  # 导入os模块，用于与操作系统交互
import sys  # 导入sys模块，用于访问与Python解释器相关的变量和函数


def main():   # 定义主函数
    """
    运行管理任务。
    """
    # 设置DJANGO_SETTINGS_MODULE环境变量，默认值为'mysite.settings'
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)   # 使用execute_from_command_line函数执行命令行参数


if __name__ == '__main__':
    main()

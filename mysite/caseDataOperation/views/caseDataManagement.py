"""
# -*- coding: utf-8 -*-
@Time    : 2023/4/24 17:36
@Author  : LIU_Y.CH.
@File    : caseDataManagement.py
病例数据管理。对病例进行增删改查操作。
"""
import datetime
import json
from mysite.mysite.utils.connectToDatabase import connect_database
import pymysql
from django.db import connection
from django.views.decorators.csrf import csrf_exempt


def delete_case_data(request):  # 删
    """ 通过病历记录 ID 删除病历记录. """
    record_id = request.GET.get("patient_id")  # 获取前端传递的记录 ID
    cursor = connection().cursor()  # 连接数据库
    # 根据病历记录 ID 删除病历记录的sql语句
    sql_delete = """
        delete from hypertension_case_data where id = %s
    """
    try:
        cursor.execute(sql_delete, record_id)
        connection.commit()  # 提交事务
    except Exception as e:
        connection.rollback()  # 回滚事务
        print(e)
    finally:
        cursor.close()  # 关闭游标
        connection.close()  # 关闭数据库连接


def add_case_data(request):  # 增
    """ 添加病例记录 """
    clinical_diagnosis_and_treatment_information = request.POST.get("clinical_diagnosis_and_treatment_information")
    # syndrome_class = request.POST.get("syndrome_class")  # 新添加的病例数据，高血压证型默认为 0
    # 获取当前日期
    today = datetime.datetime.today()
    date_str = today.strftime('%Y-%m-%d')
    create_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()

    create_user_id = request.POST["create_user_id"]

    cursor = connection.cursor()  # 连接数据库
    sql_insert = """
        insert into hypertension_case_data (clinical_diagnosis_and_treatment_information, syndrome_class, create_date, create_user_id)
        values (%s, %s, %s, %s)
    """
    try:
        cursor.execute(sql_insert,
                       (clinical_diagnosis_and_treatment_information, 1, create_date, create_user_id))
        connection.commit()  # 提交事务
    except Exception as e:
        connection.rollback()  # 回滚事务
        print(e)
    finally:
        cursor.close()  # 关闭游标
        connection.close()  # 关闭数据库连接


@csrf_exempt
def update_case_data(request):  # 改
    """ 根据病历记录 ID 更新病历记录. """
    record_id = request.POST["patient_id"]
    clinical_diagnosis_and_treatment_information = request.POST["clinical_diagnosis_and_treatment_information"]
    syndrome_class = request.POST["syndrome_class"]
    # 获取当前日期
    today = datetime.datetime.today()
    date_str = today.strftime('%Y-%m-%d')
    create_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
    create_user_id = request.POST["create_user_id"]

    cursor = connection.cursor()  # 连接数据库
    sql_update = """
        update hypertension_case_data 
        set clinical_diagnosis_and_treatment_information = %s, syndrome_class = %s, create_date = %s, create_user_id = %s
        where id = %s
    """
    try:
        cursor.execute(sql_update, (
            clinical_diagnosis_and_treatment_information, syndrome_class, create_date, create_user_id, record_id))
        connection.commit()  # 提交事务
    except Exception as e:
        connection.rollback()  # 回滚事务
        print(e)
    finally:
        cursor.close()  # 关闭游标
        connection.close()  # 关闭数据库连接


def query_case_data(request):  # 查
    """ 根据病例id查询病例记录. """
    record_id = request.POST["patient_id"]
    # syndrome_class = request.GET.get("syndrome_class", "")
    # start_date = request.GET.get("start_date", "")
    # end_date = request.GET.get("end_date", "")

    cursor = connection.cursor(cursor=pymysql.cursors.DictCursor)  # 连接数据库，并设置以字典方式获取结果
    query_sql = """
        select * from hypertension_case_data where id = %s
    """
    try:
        cursor.execute(query_sql, record_id)
        records = cursor.fetchall()
    except Exception as e:
        print(e)
        records = []
    finally:
        cursor.close()  # 关闭游标
        connection.close()  # 关闭数据库连接
    # 将records转换为json格式的字符串
    json_str = json.dumps(records)
    return json_str


def get_case_list(request):
    """ 获取病例列表 """
    # 获取前端传递的 currentPage 和 pageSize 参数
    currentPage = int(request.GET.get("currentPage"))
    pageSize = int(request.GET.get("pageSize"))
    # 获取一个游标对象，以字典的方式获取查询结果
    cursor = connection.cursor(cursor=pymysql.cursors.DictCursor)
    # 构建 SQL 查询语句，查询病历数据
    sql_query = """
    
    """
    pass

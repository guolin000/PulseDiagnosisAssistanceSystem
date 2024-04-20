"""
# -*- coding: utf-8 -*-
@Time    : 2023/4/24 20:59
@Author  : LIU_Y.CH.
@File    : caseDataStatistics.py
病例数据统计
"""
from mysite.mysite.utils.connectToDatabase import connect_database
from django.http import HttpResponse
import json


# 以下四行制作一个虚拟'request'
# from django.test import RequestFactory
# import os
# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.mysite.settings')
# request1 = RequestFactory().get('/', {'user_id': '1'})


def case_data_statistics_in_the_current_system():
    """ 当前系统中 总共病例数据统计 """
    try:
        with connect_database().cursor() as cursor:  # 连接MySQL数据库
            sql_data_number = "SELECT COUNT(*) FROM hypertension_case_data;"
            cursor.execute(sql_data_number)
            result_data_number = cursor.fetchone()  # 是JSON格式了，但是被包裹在一个元组中
            total_number_of_cases = result_data_number[0]  # 4597
            sql_syndrome_class_distributed = \
                "SELECT syndrome_class, COUNT(*) as count FROM hypertension_case_data GROUP BY syndrome_class;"
            cursor.execute(sql_syndrome_class_distributed)
            result_syndrome_class = cursor.fetchall()
            # result_syndrome_class = ((4, 1121), (1, 1195), (2, 1209), (3, 1072), (0, 1))
            value_of_4 = result_syndrome_class[0][1]
            value_of_1 = result_syndrome_class[1][1]
            value_of_2 = result_syndrome_class[2][1]
            value_of_3 = result_syndrome_class[3][1]
            value_of_0 = result_syndrome_class[4][1]
            system_case_data_statistics = {
                'TOTAL': total_number_of_cases,
                'A': value_of_1,
                'B': value_of_2,
                'C': value_of_3,
                'D': value_of_4,
                'UNKNOWN': value_of_0
            }
            return json.dumps(system_case_data_statistics)  # 将字典对象转换为JSON格式
    except Exception as e:
        print("获取当前系统中总共病例数据统计 失败：case%s" % e)
        return {'error': str(e)}
    finally:
        cursor.close()
        connect_database().close()


def statistical_case_data_by_user_id(request):
    """ 根据用户id统计病例数据 """
    if 'user_id' not in request.GET:
        return {'error': '缺少参数：user_id'}
    user_id = str(request.GET["user_id"])  # 获取前端传递的 user_id 参数
    sql_statistics_user_contribution = \
        "SELECT COUNT(*) from hypertension_case_data where create_user_id = %s"
    try:
        with connect_database().cursor() as cursor:  # 连接MySQL数据库
            cursor.execute(sql_statistics_user_contribution, user_id)
            user_contribution_data_number = cursor.fetchone()  # 是JSON格式了，但是被包裹在一个元组中
            total_number_of_cases = user_contribution_data_number[0]  # 4597
            sql_syndrome_class_distributed = \
                "SELECT syndrome_class, COUNT(*) as count FROM hypertension_case_data where create_user_id = %s GROUP BY syndrome_class;"
            cursor.execute(sql_syndrome_class_distributed, user_id)
            result_syndrome_class = cursor.fetchall()
            # result_syndrome_class = ((4, 1121), (1, 1195), (2, 1209), (3, 1072), (0, 1))
            value_of_4 = result_syndrome_class[0][1]
            value_of_1 = result_syndrome_class[1][1]
            value_of_2 = result_syndrome_class[2][1]
            value_of_3 = result_syndrome_class[3][1]
            value_of_0 = result_syndrome_class[4][1]
            system_case_data_statistics = {
                'user_TOTAL': total_number_of_cases,
                'user_A': value_of_1,
                'user_B': value_of_2,
                'user_C': value_of_3,
                'user_D': value_of_4,
                'user_UNKNOWN': value_of_0
            }
            return json.dumps(system_case_data_statistics)  # 将字典对象转换为JSON格式
    except Exception as e:
        print("获取当前用户id统计病例数据 失败：case%s" % e)
        return {'error': str(e)}
    finally:
        cursor.close()
        connect_database().close()


def merge_returns(request):
    system_json = json.loads(case_data_statistics_in_the_current_system())  # 直接将其解析为字典类型的 JSON 数据
    user_json = json.loads(statistical_case_data_by_user_id(request))
    merged_json = system_json.copy()
    merged_json.update(user_json)
    return HttpResponse(json.dumps(merged_json))


def search_case_id(request):

    pass


def main():
    # print(case_data_statistics_in_the_current_system())
    # print(statistical_case_data_by_user_id(request1))
    # {"TOTAL": 4598, "A": 1195, "B": 1209, "C": 1072, "D": 1121, "UNKNOWN": 1}
    # print(merge_returns(request1))  # <HttpResponse status_code=200, "text/html; charset=utf-8">
    # print(merge_returns(request1).content)
    # b'{"TOTAL": 4603, "A": 1196, "B": 1210, "C": 1073, "D": 1122, "UNKNOWN": 2,
    # "user_TOTAL": 4598, "user_A": 1195, "user_B": 1209, "user_C": 1072, "user_D": 1121, "user_UNKNOWN": 1}'
    pass


if __name__ == "__main__":
    main()

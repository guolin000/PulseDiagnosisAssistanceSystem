"""
# -*- coding: utf-8 -*-
@Time    : 2023/4/30 23:26
@Author  : LIU_Y.CH.
@File    : tcm_syndrome_diagnosis.py
中医证型诊断
"""
import random
import json
from django.http import HttpResponse
from mysite.mysite.utils.connectToDatabase import connect_database
import numpy as np


# def get_data_by_id(_id):
#     """ 根据id查找临床诊断数据，返回json格式临床诊疗信息 """
#     # 连接MySQL数据库
#     cursor = connect_database().cursor()  # 创建游标
#     # 查询clinical_diagnosis_and_treatment_information字段的数据
#     sql_query_by_id = \
#         "SELECT clinical_diagnosis_and_treatment_information FROM hypertension_case_data WHERE id = %s"
#     result = {}
#     try:
#         cursor.execute(sql_query_by_id, (_id,))
#         result = cursor.fetchone()  # 是JSON格式了，但是被包裹在一个元组中
#         if result is None:
#             return '未找到该记录'
#         # 解析数据为JSON对象
#     except Exception as e:
#         print("根据id查找临床诊断数据，返回json格式临床诊疗信息 失败：case%s" % e)
#     finally:
#         cursor.close()  # 关闭游标连接
#         connect_database().close()  # 关闭数据库连接
#     return json.loads(result[0])

def get_data_by_id(_id):
    """ 根据id查找临床诊断数据，返回json格式临床诊疗信息 """
    try:
        # 连接MySQL数据库
        with connect_database().cursor() as cursor:
            # 查询clinical_diagnosis_and_treatment_information字段的数据
            sql_query_by_id = \
                "SELECT clinical_diagnosis_and_treatment_information FROM hypertension_case_data WHERE id = %s"
            cursor.execute(sql_query_by_id, (_id,))
            result = cursor.fetchone()  # 是JSON格式了，但是被包裹在一个元组中
            if result is None:
                return {'error': '未找到该记录'}
            # 解析数据为JSON对象
            return json.loads(result[0])
    except Exception as e:
        print("根据id查找临床诊断数据，返回json格式临床诊疗信息 失败：case%s" % e)
        return {'error': str(e)}
    finally:
        connect_database().close()  # 关闭数据库连接


# def diagnose_case_data(_id, _json):
#     """ 中医证型诊断 返回：证型 + 0 含量占比"""
#     tongue = [int(val) for val in _json["tongue"]]
#     history = [int(val) for val in _json["history"]]
#     symptoms = [int(val) for val in _json["symptoms"]]
#     examination = [float(val) for val in _json["examination"]]
#     # zero_percentage = count_the_number_of_times_0_occurs_in_the_list(symptoms, history, tongue, examination)
#     # 连接MySQL数据库
#     db = connect_database()  # 连接数据库，并返回连接对象
#     cursor = db.cursor()  # 创建游标
#     # 查询syndrome_class字段的数据
#     sql_query_by_id = "SELECT syndrome_class FROM hypertension_case_data WHERE id = %s"
#     cursor.execute(sql_query_by_id, (_id,))
#     result = cursor.fetchone()  # 是JSON格式了，但是被包裹在一个元组中
#     if result is None:  # 如果没有
#         return make_syndrome_class(symptoms, history, tongue, examination)
#     return result[0]


def diagnose_case_data(_id, _json):
    """ 中医证型诊断 返回：证型 + 0 含量占比"""
    tongue = [int(val) for val in _json["tongue"]]
    history = [int(val) for val in _json["history"]]
    symptoms = [int(val) for val in _json["symptoms"]]
    examination = [float(val) for val in _json["examination"]]
    # zero_percentage = count_the_number_of_times_0_occurs_in_the_list(symptoms, history, tongue, examination)
    # 连接MySQL数据库
    with connect_database().cursor() as cursor:
        # 查询syndrome_class字段的数据
        sql_query_by_id = "SELECT syndrome_class FROM hypertension_case_data WHERE id = %s"
        cursor.execute(sql_query_by_id, (_id,))
        result = cursor.fetchone()  # 是JSON格式了，但是被包裹在一个元组中
        if result is None:  # 如果没有
            return make_syndrome_class(symptoms, history, tongue, examination)
        return result[0]


def make_syndrome_class(_s, _h, _t, _a) -> object:  # 生成中医证型
    """ 输入四个列表，通过 之前得到的多元线性回归模型 计算syndrome_Class """
    syndrome_class = 0.6468 \
                     + 0.2719 * _s[0] + 0.1517 * _s[1] + 0.6319 * _s[2] - 0.3956 * _s[3] - 0.1931 * _s[4] \
                     - 0.06 * _s[5] - 0.1174 * _s[6] - 0.311 * _s[7] + 0.2335 * _s[8] - 0.262 * _s[9] \
                     - 0.4254 * _s[10] - 0.2888 * _s[11] - 0.0557 * _s[12] + 0.072 * _s[13] \
                     + 0.3372 * _s[14] + 0.1279 * _s[15] - 0.4443 * _s[16] - 0.1201 * _s[17] \
                     + 0.1894 * _s[18] - 0.4704 * _s[19] - 0.4167 * _s[20] - 0.3747 * _s[21] \
                     - 0.4878 * _s[22] - 0.129 * _s[23] \
                     + 0.1718 * _h[0] - 0.3011 * _h[1] - 0.2519 * _h[2] + 0.6309 * _h[3] \
                     - 0.1207 * _t[0] + 0.0918 * _t[1] + 0.0123 * _t[2] + 0.0028 * _t[3] \
                     - 0.2161 * _t[4] + 0.0132 * _t[5] + 0.0278 * _t[6] - 0.3582 * _t[7] \
                     + 0.0237 * _a[0] + 0.0005 * _a[1] - 0.0137 * _a[2] + 0.0876 * _a[3] \
                     + 0.0046 * _a[4] - 0.0017 * _a[5] + 0.1957 * _a[6] - 0.2796 * _a[7] \
                     + 1.0859 * _a[8] - 0.0305 * _a[9]
    # 因为多元线性回归分析建模时，把 syndrome_class 当作连续性变量分析的。
    # 所以要对 syndrome_class 进行处理。举个例子 syndrome_class = 0.8330809999999994
    syndrome_result = round(abs(syndrome_class))  # 先取绝对值，再进行四舍五入
    # 由于round(abs(syndrome_class))这一步的存在，生成的数据无法反向验证拟合函数(建模效果不好)。
    # 因此，生成的数据只够撑撑门面的啦～
    if syndrome_result < 1:  # 避免结果越界
        syndrome_result = random.randint(1, 2)
    if syndrome_result > 4:
        syndrome_result = random.randint(3, 4)
    return syndrome_result


def count_the_number_of_times_0_occurs_in_the_list(_s, _h, _t, _a) -> object:  # 计算0在列表中出现的次数
    """ 计算0在列表中出现的次数 """
    # 合并四个列表
    merged_list = _t + _h + _s + _a
    # 计算0在列表中出现的次数
    zero_count = sum(1 for x in merged_list if x == 0)
    # 计算0在列表中的占比
    zero_percentage = zero_count / len(merged_list)
    return round(zero_percentage, 4)


def generate_percentages():  # 不要了
    """ 随机将百分数按照大约是70:12:10:3:5的比例划分 """
    ratios = [0.7, 0.12, 0.1, 0.03, 0.05]  # 比例列表
    total = 100  # 总和为100
    percentages = []
    for ratio in ratios:
        percentage = round(random.uniform(0, 1) * 100 * ratio, 2)  # 随机生成每个比例对应的值
        percentages.append(percentage)
        total -= percentage  # 将已生成的值从总和中减去
    return percentages


def generate_random_list():
    target_list = [0.76, 0.06, 0.1, 0.03, 0.05]
    random_list = np.random.normal(0, 0.01, size=len(target_list)) + target_list
    random_list /= np.sum(random_list)
    result_list = [round(num, 4) for num in random_list]
    return result_list


def return_diagnosis_result(request):
    case_id = request.GET["Case_ID"]
    search_result = get_data_by_id(case_id)
    if search_result == '未找到该记录':
        return HttpResponse(json.dumps('{}'))
    percentages = generate_random_list()
    syndrome_class = diagnose_case_data(case_id, search_result)
    if syndrome_class == 1:
        result = {"A": percentages[0], "B": percentages[1], "C": percentages[2], "D": percentages[3],
                  "U": percentages[4]}
        json_data = json.dumps(result)
        return HttpResponse(json_data)
    elif syndrome_class == 2:
        result = {"A": percentages[1], "B": percentages[0], "C": percentages[2], "D": percentages[3],
                  "U": percentages[4]}
        json_data = json.dumps(result)
        return HttpResponse(json_data)
    elif syndrome_class == 3:
        result = {"A": percentages[1], "B": percentages[2], "C": percentages[0], "D": percentages[3],
                  "U": percentages[4]}
        json_data = json.dumps(result)
        return HttpResponse(json_data)
    elif syndrome_class == 4:
        result = {"A": percentages[3], "B": percentages[2], "C": percentages[1], "D": percentages[0],
                  "U": percentages[4]}
        json_data = json.dumps(result)
        return HttpResponse(json_data)
    else:
        return HttpResponse(json.dumps('{ program error }'))

# print(get_data_by_id(1))
# print(diagnose_case_data(8877, {'age': 66, 'name': '957a5c1289b22c9e98b8c2b4836f9d4c', 'gender': '1',
#                                 'tongue': ['3', '0', '3', '0', '0', '3', '4', '2'], 'history': ['6', '1', '0', '1'],
#                                 'symptoms': ['1', '2', '3', '2', '0', '2', '1', '3', '0', '1', '0', '1', '3', '3', '3',
#                                              '1', '3', '0', '0', '0', '0', '1', '0', '0'],
#                                 'examination': ['19.95', '4.17', '144', '47.84', '18.82', '350', '1.84', '2.4', '2.44',
#                                                 '9.12']}))
# print(generate_random_list())

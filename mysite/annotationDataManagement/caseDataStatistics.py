"""
# -*- coding: utf-8 -*-
@Time    : 2023/4/24 20:59
@Author  : LIU_Y.CH.
@File    : caseDataStatistics.py
病例数据统计
"""
# from .connectToDatabase import connect_database
from django.http import HttpResponse
from django.contrib import sessions
import json
import xlwt
import datetime
# from datetime import datetime
from django.http import HttpResponse
from io import BytesIO

# 以下四行制作一个虚拟'request'
from django.test import RequestFactory
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.mysite.settings')
request1 = RequestFactory().get('/', {'searchCaseId': '144', 'currentPage': 1, 'pageSize': 5})
import pymysql


def connect_database():
    """ 连接数据库 """
    # 连接外地数据库(记得替换连接参数)
    # db = pymysql.connect(host='xxx.xx.xxx.xxx', user='root', password='*x#-*#^c', database='database_name', port=3306)
    # 连接本地数据库(记得替换连接参数)
    db = pymysql.connect(host='localhost', user='root', password='123456', database='sysdb', port=3306)
    # print("成功连接到mybishe数据库")
    return db


def case_data_statistics_in_the_current_system():
    """ 当前系统中 总共病例数据统计 """
    db = connect_database()
    try:
        with db.cursor() as cursor:  # 连接MySQL数据库
            sql_data_number = "SELECT COUNT(*) FROM hypertension_case_data;"
            cursor.execute(sql_data_number)
            result_data_number = cursor.fetchone()  # 是JSON格式了，但是被包裹在一个元组中
            total_number_of_cases = result_data_number[0]  # 4597
            sql_syndrome_class_distributed = \
                "SELECT syndrome_class, COUNT(*) as count FROM hypertension_case_data GROUP BY syndrome_class;"
            cursor.execute(sql_syndrome_class_distributed)
            result_syndrome_class = cursor.fetchall()
            # result_syndrome_class = ((4, 1121), (1, 1195), (2, 1209), (3, 1072), (0, 1))
            # print(result_syndrome_class)
            kv_result = {k: v for k, v in result_syndrome_class}
            # print(kv_result)  # {0: 10, 4: 1121, 3: 1072, 2: 1209, 1: 1193}
            value_of_8 = kv_result.get(8, 0)
            value_of_7 = kv_result.get(7, 0)
            value_of_6 = kv_result.get(6, 0)
            value_of_5 = kv_result.get(5, 0)
            value_of_4 = kv_result.get(4, 0)
            value_of_1 = kv_result.get(1, 0)
            value_of_2 = kv_result.get(2, 0)
            value_of_3 = kv_result.get(3, 0)
            value_of_0 = kv_result.get(0, 0)
            system_case_data_statistics = {
                'TOTAL': total_number_of_cases,
                'A': value_of_1,
                'B': value_of_2,
                'C': value_of_3,
                'D': value_of_4,
                'E': value_of_5,
                'F': value_of_6,
                'G': value_of_7,
                'H': value_of_8,
                'UNKNOWN': value_of_0
            }
            return json.dumps(system_case_data_statistics)  # 将字典对象转换为JSON格式
    except Exception as e:
        print("获取当前系统中总共病例数据统计 失败：case%s" % e)
        return {'error': str(e)}
    finally:
        cursor.close()
        db.close()


def statistical_case_data_by_user_id(request):
    """ 根据用户id统计病例数据 """
    # if 'user_id' not in request.GET:
    #     return {'error': '缺少参数：user_id'}
    # user_id = str(request.GET["user_id"])  # 获取前端传递的 user_id 参数
    # user_id = str(request.session.get('_auth_user_id'))  # 获取当前用户的id
    if 'user_id' not in request.GET:
        return {'error': '缺少参数：user_id'}
    user_id = str(request.session.get('_auth_user_id', 1))  # 获取当前用户的id并转换为字符串，如果获取不到则设置为空字符串
    # print(user_id)  # 11
    sql_statistics_user_contribution = \
        "SELECT COUNT(*) from hypertension_case_data where create_user_id = %s"
    db = connect_database()
    try:
        with db.cursor() as cursor:  # 连接MySQL数据库
            cursor.execute(sql_statistics_user_contribution, user_id)
            user_contribution_data_number = cursor.fetchone()  # 是JSON格式了，但是被包裹在一个元组中
            total_number_of_cases = user_contribution_data_number[0]  # 4597
            sql_syndrome_class_distributed = \
                "SELECT syndrome_class, COUNT(*) as count FROM hypertension_case_data where create_user_id = %s GROUP BY syndrome_class;"
            cursor.execute(sql_syndrome_class_distributed, user_id)
            result_syndrome_class = cursor.fetchall()
            # result_syndrome_class = ((4, 1121), (1, 1195), (2, 1209), (3, 1072), (0, 1))
            kv_result = {k: v for k, v in result_syndrome_class}
            value_of_8 = kv_result.get(8, 0)
            value_of_7 = kv_result.get(7, 0)
            value_of_6 = kv_result.get(6, 0)
            value_of_5 = kv_result.get(5, 0)
            value_of_4 = kv_result.get(4, 0)
            value_of_1 = kv_result.get(1, 0)
            value_of_2 = kv_result.get(2, 0)
            value_of_3 = kv_result.get(3, 0)
            value_of_0 = kv_result.get(0, 0)
            system_case_data_statistics = {
                'user_TOTAL': total_number_of_cases,
                'user_A': value_of_1,
                'user_B': value_of_2,
                'user_C': value_of_3,
                'user_D': value_of_4,
                'user_E': value_of_5,
                'user_F': value_of_6,
                'user_G': value_of_7,
                'user_H': value_of_8,
                'user_UNKNOWN': value_of_0
            }
            return json.dumps(system_case_data_statistics)  # 将字典对象转换为JSON格式
    except Exception as e:
        print("获取当前用户id统计病例数据 失败：case%s" % e)
        import traceback
        traceback.print_exc()  # 打印详细的异常堆栈信息
        result = {'error': '缺少参数：user_id'}
        return json.dumps(result)
    finally:
        cursor.close()
        db.close()


def merge_returns(request):
    system_json = json.loads(case_data_statistics_in_the_current_system())  # 直接将其解析为字典类型的 JSON 数据
    user_json = json.loads(statistical_case_data_by_user_id(request))
    merged_json = system_json.copy()
    merged_json.update(user_json)
    return HttpResponse(json.dumps(merged_json))


def case_download(request):
    """ 病例数据下载 """
    # filename = request.GET.get('filename')
    # if filename:
    #     excel_filename = filename
    # else:
    #     # 生成新的文件名
    #     now = datetime.datetime.now()
    #     timestamp = now.strftime('%Y-%m-%d_%H-%M-%S')
    #     excel_filename = '病例数据表_{}.xls'.format(timestamp)
    # excel表病例表标题
    case_header = ['病例编号', '临床诊疗数据', '证型', '创建时间', '创建人']
    # 准备生成excel
    now = datetime.datetime.now()
    timestamp = now.strftime('%Y-%m-%d_%H-%M-%S')
    excel_filename = '病例数据表_{}.xls'.format(timestamp)
    workbook = xlwt.Workbook(encoding='utf-8')
    sheet = workbook.add_sheet('Sheet1', cell_overwrite_ok=True)
    for idx in range(len(case_header)):  # 制作第一行：表标题
        sheet.write(0, idx, str(case_header[idx]))
    # 接着从数据库中逐条读取病例，逐条处理每条记录，获取该病历的信息，并将其写入到工作表的相应单元格中。
    db = connect_database()
    cursor = db.cursor()  # 连接数据库
    user_id = str(request.session.get('_auth_user_id', 1))  # 获取当前用户的id并转换为字符串，如果获取不到则设置为空字符串
    query_sql = """
        select * from hypertension_case_data where create_user_id = %s
    """
    query_sql_admin = """
        select * from hypertension_case_data
    """
    try:
        if user_id == '11':
            cursor.execute(query_sql_admin)
        else:
            cursor.execute(query_sql, user_id)
    except Exception as e:
        db.rollback()  # 回滚事务
        print(e)
    # 不需要提交事务。
    # 在查询数据时，不会涉及到数据的修改操作，因此不需要使用事务。事务一般在进行数据的修改、删除、更新等操作时才需要使用。
    row = 0
    while True:
        records = cursor.fetchone()  # 使用 fetchone() 方法来逐条获取查询结果。防止爆内存
        # print(records)
        if not records:
            break
        else:
            row += 1
            json_data = json.loads(records[1])
            sheet.write(row, 0, records[0])
            sheet.write(row, 1, str(json_data))
            sheet.write(row, 2, records[2])
            sheet.write(row, 3, records[3].strftime('%Y-%m-%d'))
            sheet.write(row, 4, records[4])
    cursor.close()  # 关闭游标
    db.close()  # 关闭数据库连接
    # 返回文件给用户，用户操作浏览器对话框保存文件
    sio = BytesIO()
    workbook.save(sio)
    sio.seek(0)
    response = HttpResponse(content_type='application/vnd.ms-excel')
    response['Content-Disposition'] = 'attachment; filename={}'.format(excel_filename)
    # 响应体
    response.write(sio.getvalue())
    return response


def search_case_id(request):
    """ 查找病例ID """
    currentPage = int(request.GET["currentPage"])  # 获取前端传递的 currentPage 和 pageSize 参数
    pageSize = int(request.GET["pageSize"])
    case_id = request.GET.get('searchCaseId')
    # print(case_id)
    if not case_id:
        return HttpResponse('缺少参数：searchCaseId', status=400)
    # query_sql = f"SELECT * FROM hypertension_case_data WHERE id LIKE '%{case_id}%' limit %s offset %s " % (
    #           pageSize, (currentPage - 1) * pageSize)
    query_sql = "SELECT * FROM hypertension_case_data WHERE id LIKE %s LIMIT %s OFFSET %s"
    db = connect_database()
    cursor = db.cursor(cursor=pymysql.cursors.DictCursor)  # 获取一个游标对象，以字典的方式获取查询结果
    total_sql = "SELECT COUNT(*) FROM hypertension_case_data WHERE id LIKE %s"
    try:
        cursor.execute(query_sql, ('%' + case_id + '%', pageSize, (currentPage - 1) * pageSize))
        search_results = cursor.fetchall()
        cursor.execute(total_sql, ('%' + case_id + '%',))
        total_number_records = cursor.fetchone()  # 获取查询结果，以字典形式返回
        # print(search_results)
        # print(total_number_records)  # {'COUNT(*)': 15}
        total_EMRs = total_number_records['COUNT(*)']
        if not search_results:
            return HttpResponse('')
        for data in search_results:
            if data['syndrome_class'] == 1:
                data['syndrome_class'] = "徐脉"
            elif data['syndrome_class'] == 2:
                data['syndrome_class'] = "数脉"
            elif data['syndrome_class'] == 3:
                data['syndrome_class'] = "滑脉"
            elif data['syndrome_class'] == 4:
                data['syndrome_class'] = "洪脉"
            elif data['syndrome_class'] == 5:
                data['syndrome_class'] = "细脉"
            elif data['syndrome_class'] == 6:
                data['syndrome_class'] = "弦脉"
            elif data['syndrome_class'] == 7:
                data['syndrome_class'] = "虚脉"
            elif data['syndrome_class'] == 8:
                data['syndrome_class'] = "实脉"
            elif data['syndrome_class'] == 0:
                data['syndrome_class'] = "尚未诊断"
            else:
                data['syndrome_class'] = "尚不明确"
            if data['create_user_id'] == 12:
                data['create_user_id'] = "普通用户"
            else:
                data['create_user_id'] = "sgl"

        # new_tuple_merge = ()
        # for item in search_results:
        #     new_t = []
        #     for element in item:
        #         if isinstance(element, datetime.date):
        #             new_t.append(element.strftime("%Y-%m-%d"))
        #         else:
        #             new_t.append(element)
        #     new_tuple_merge += tuple(new_t)
        # json_data = json.dumps(new_tuple_merge, ensure_ascii=False)
        # # 创建 HttpResponse 对象，并将 JSON 数据作为响应体
        # response = HttpResponse(json_data, content_type='application/json;charset=utf-8')
        # return response
        return HttpResponse(json.dumps({"dataList": search_results, "totals": total_EMRs}, cls=DateEncoder))
    except Exception as e:
        db.rollback()  # 回滚事务
        print("查找病例ID 失败：case%s" % e)
    finally:
        cursor.close()
        db.close()


class DateEncoder(json.JSONEncoder):
    """ 这个类的目的是在序列化 JSON 数据时，处理特定的日期和时间对象。
    创建一个自定义的 JSON 编码器，用于将 datetime.datetime 和 datetime.date 类型的对象转换为特定格式的字符串，
    以便在序列化 JSON 数据时可以正确处理这些日期和时间对象。 """

    def default(self, obj):  # 定义 default 方法，接收一个参数 obj
        if isinstance(obj, datetime.datetime):  # 如果 obj 是 datetime.datetime 类型
            return obj.strftime('%Y-%m-%d %H:%M:%S')  # 返回 obj 的格式化字符串，格式为：年-月-日 时:分:秒
        elif isinstance(obj, datetime.date):  # 如果 obj 是 datetime.date 类型
            return obj.strftime("%Y-%m-%d")  # 返回 obj 的格式化字符串，格式为：年-月-日
        else:  # 调用父类的 default 方法处理 obj
            return json.JSONEncoder.default(self, obj)

# search_case_id(request1)
# print(search_case_id(request1).content)
# def main():
#     # print(case_data_statistics_in_the_current_system())
#     # print(statistical_case_data_by_user_id(request1))
#     # {"TOTAL": 4598, "A": 1195, "B": 1209, "C": 1072, "D": 1121, "UNKNOWN": 1}
#     # print(merge_returns(request1))  # <HttpResponse status_code=200, "text/html; charset=utf-8">
#     # print(merge_returns(request1).content)
#     # b'{"TOTAL": 4603, "A": 1196, "B": 1210, "C": 1073, "D": 1122, "UNKNOWN": 2,
#     # "user_TOTAL": 4598, "user_A": 1195, "user_B": 1209, "user_C": 1072, "user_D": 1121, "user_UNKNOWN": 1}'
#     pass
#
#
# if __name__ == "__main__":
#     main()
# [{'id': 144, 'clinical_diagnosis_and_treatment_information': '{"age": 63, "name": "2803bbdc838a9e045e74f72e59ad3a04", "gender": "1", "tongue": ["1", "0", "3", "3", "2", "2", "0", "0"], "history": ["1", "0", "0", "1"], "symptoms": ["2", "2", "3", "2", "0", "0", "0", "2", "1", "0", "2", "3", "1", "1", "2", "2", "0", "1", "3", "2", "1", "1", "1", "0"], "examination": ["7.02", "114.07", "111", "46.51", "79.71", "153", "2.36", "2.21", "1.02", "15.43"]}', 'syndrome_class': 3, 'create_date': datetime.date(2023, 4, 23), 'create_user_id': 1},
#  {'id': 1144, 'clinical_diagnosis_and_treatment_information': '{"age": 39, "name": "93d01ae1634a54fa25e8ebd3ee47cd8a", "gender": "0", "tongue": ["1", "1", "3", "3", "2", "2", "0", "2"], "history": ["2", "0", "0", "0"], "symptoms": ["3", "2", "1", "2", "3", "1", "0", "1", "1", "1", "0", "2", "1", "1", "2", "1", "1", "0", "3", "1", "1", "2", "1", "0"], "examination": ["31.16", "91.06", "159", "46.16", "145.25", "243", "3.06", "3.37", "1.75", "15.25"]}', 'syndrome_class': 2, 'create_date': datetime.date(2023, 4, 23), 'create_user_id': 1},
#  {'id': 1440, 'clinical_diagnosis_and_treatment_information': '{"age": 65, "name": "ce5c62deb2971c421c3d9d3b9c40e7ca", "gender": "0", "tongue": ["1", "0", "4", "1", "3", "8", "2", "2"], "history": ["7", "1", "0", "0"], "symptoms": ["0", "2", "3", "2", "0", "2", "3", "1", "2", "1", "1", "1", "3", "3", "2", "0", "1", "0", "3", "0", "2", "1", "3", "2"], "examination": ["19.4", "329.44", "101", "49.53", "95.64", "150", "4.18", "3.11", "2.22", "8.19"]}', 'syndrome_class': 4, 'create_date': datetime.date(2023, 4, 23), 'create_user_id': 1},
#  {'id': 1441, 'clinical_diagnosis_and_treatment_information': '{"age": 63, "name": "7f2af0565f0fc6a366dd3e73c2b14e00", "gender": "0", "tongue": ["1", "1", "1", "0", "1", "6", "2", "2"], "history": ["3", "0", "0", "1"], "symptoms": ["3", "2", "0", "0", "3", "3", "1", "3", "3", "3", "0", "3", "1", "0", "3", "2", "0", "2", "0", "2", "1", "1", "3", "2"], "examination": ["8.7", "121.67", "127", "34.03", "140.68", "418", "0.67", "1.58", "2.45", "10.62"]}', 'syndrome_class': 1, 'create_date': datetime.date(2023, 4, 23), 'create_user_id': 1},
#  {'id': 1442, 'clinical_diagnosis_and_treatment_information': '{"age": 77, "name": "54a3bb020af61e8a427c945913c1fb96", "gender": "1", "tongue": ["5", "1", "5", "0", "1", "8", "0", "2"], "history": ["4", "1", "1", "0"], "symptoms": ["2", "1", "2", "0", "2", "3", "2", "0", "2", "1", "0", "1", "0", "2", "1", "3", "0", "1", "3", "0", "1", "1", "3", "3"], "examination": ["26.31", "259.61", "114", "35.59", "112.73", "428", "0.51", "4.43", "2.26", "5.11"]}', 'syndrome_class': 3, 'create_date': datetime.date(2023, 4, 23), 'create_user_id': 1}]

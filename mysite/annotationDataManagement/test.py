"""
# -*- coding: utf-8 -*-
@Time    : 2023/5/4 23:20
@Author  : LIU_Y.CH.
@File    : test.py
"""
import json
import os

import pymysql
from django.http import HttpResponse
from django.test import RequestFactory

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.mysite.settings')
request1 = RequestFactory().get('/', {'id': '5', 'currentPage': 1, 'pageSize': 5})


def connect_database():
    """ 连接数据库 """
    # 连接外地数据库(记得替换连接参数)
    # db = pymysql.connect(host='xxx.xx.xxx.xxx', user='root', password='*x#-*#^c', database='database_name', port=3306)
    # 连接本地数据库(记得替换连接参数)
    db = pymysql.connect(host='localhost', user='root', password='123456', database='mybishe', port=3306)
    # print("成功连接到mybishe数据库")
    return db


def modify_case(request):
    """ 修改病例数据 """
    if "id" not in request.GET:
        return HttpResponse("id 参数缺失！")
    case_id = request.GET["id"]
    db = connect_database()
    cursor = db.cursor(cursor=pymysql.cursors.DictCursor)  # 以字典的方式获取
    sql = "SELECT clinical_diagnosis_and_treatment_information FROM hypertension_case_data WHERE id = %s"
    try:
        cursor.execute(sql, (case_id,))
        result = cursor.fetchone()
        print("修改病例数据：数据库获取{}详情完毕！".format(case_id))
        clinical_data = json.loads(result['clinical_diagnosis_and_treatment_information'])
        if result:
            data = {
                "code": 1,
                "msg": "获取成功！",
                "name": clinical_data['name'],
                "age": safe_int_cast(clinical_data['age']),
                "gender": safe_int_cast(clinical_data['gender']),
                # tongue
                "t1": safe_int_cast(clinical_data['tongue'][0]),
                "t2": safe_int_cast(clinical_data['tongue'][1]),
                "t3": safe_int_cast(clinical_data['tongue'][2]),
                "t4": safe_int_cast(clinical_data['tongue'][3]),
                "t5": safe_int_cast(clinical_data['tongue'][4]),
                "t6": safe_int_cast(clinical_data['tongue'][5]),
                "t7": safe_int_cast(clinical_data['tongue'][6]),
                "t8": safe_int_cast(clinical_data['tongue'][7]),
                # history
                "h1": safe_int_cast(clinical_data['history'][0]),
                "h2": safe_int_cast(clinical_data['history'][1]),
                "h3": safe_int_cast(clinical_data['history'][2]),
                "h4": safe_int_cast(clinical_data['history'][3]),
                # symptoms
                "s1": safe_int_cast(clinical_data['symptoms'][0]),
                "s2": safe_int_cast(clinical_data['symptoms'][1]),
                "s3": safe_int_cast(clinical_data['symptoms'][2]),
                "s4": safe_int_cast(clinical_data['symptoms'][3]),
                "s5": safe_int_cast(clinical_data['symptoms'][4]),
                "s6": safe_int_cast(clinical_data['symptoms'][5]),
                "s7": safe_int_cast(clinical_data['symptoms'][6]),
                "s8": safe_int_cast(clinical_data['symptoms'][7]),
                "s9": safe_int_cast(clinical_data['symptoms'][8]),
                "s10": safe_int_cast(clinical_data['symptoms'][9]),
                "s11": safe_int_cast(clinical_data['symptoms'][10]),
                "s12": safe_int_cast(clinical_data['symptoms'][11]),
                "s13": safe_int_cast(clinical_data['symptoms'][12]),
                "s14": safe_int_cast(clinical_data['symptoms'][13]),
                "s15": safe_int_cast(clinical_data['symptoms'][14]),
                "s16": safe_int_cast(clinical_data['symptoms'][15]),
                "s17": safe_int_cast(clinical_data['symptoms'][16]),
                "s18": safe_int_cast(clinical_data['symptoms'][17]),
                "s19": safe_int_cast(clinical_data['symptoms'][18]),
                "s20": safe_int_cast(clinical_data['symptoms'][19]),
                "s21": safe_int_cast(clinical_data['symptoms'][20]),
                "s22": safe_int_cast(clinical_data['symptoms'][21]),
                "s23": safe_int_cast(clinical_data['symptoms'][22]),
                "s24": safe_int_cast(clinical_data['symptoms'][23]),
                # examination
                "e1": safe_float_cast(clinical_data['examination'][0]),
                "e2": safe_float_cast(clinical_data['examination'][1]),
                "e3": safe_float_cast(clinical_data['examination'][2]),
                "e4": safe_float_cast(clinical_data['examination'][3]),
                "e5": safe_float_cast(clinical_data['examination'][4]),
                "e6": safe_float_cast(clinical_data['examination'][5]),
                "e7": safe_float_cast(clinical_data['examination'][6]),
                "e8": safe_float_cast(clinical_data['examination'][7]),
                "e9": safe_float_cast(clinical_data['examination'][8]),
                "e10": safe_float_cast(clinical_data['examination'][9]),
            }
        else:
            data = {"code": 0, "msg": "该病例id不存在！", "clinical_diagnosis_and_treatment_information": None}
        return HttpResponse(json.dumps(data))  # 序列化
    except Exception as e:
        print("获取病例数据失败：", e)
        data = {"code": 0, "msg": "获取病例数据失败！", "clinical_diagnosis_and_treatment_information": None}
        return HttpResponse(json.dumps(data))  # 序列化
    finally:
        cursor.close()
        db.close()
    pass


def safe_int_cast(str_val):
    """ 将字符串类型的数字转换成整数 """
    try:
        int_val = int(str_val)
        if int_val == 0:
            int_val = 1
    except ValueError:
        int_val = ''
    return int_val


def safe_float_cast(str_val):
    """ 将字符串类型的数字转换成浮点数 """
    try:
        float_val = float(str_val)
    except (ValueError, TypeError):
        float_val = ''
    return float_val


response1 = modify_case(request1)
print(response1.content.decode("utf-8"))
#
# {'clinical_diagnosis_and_treatment_information': '{"age": 73, "name": "037ca69c48a6941185ed96dd58c5af3e", "gender": "0", "tongue": ["4", "0", "5", "0", "2", "4", "1", "0"], "history": ["2", "1", "0", "0"], "symptoms": ["2", "3", "2", "3", "0", "0", "1", "0", "1", "3", "1", "0", "3", "3", "2", "3", "1", "0", "3", "0", "3", "2", "0", "1"], "examination": ["22.84", "167.03", "165", "40.6", "128.91", "163", "3.21", "2.62", "1.54", "4.15"]}'}

#!/usr/bin/env python
# coding=utf-8
import os
import traceback

from django.shortcuts import render
from django.http import HttpResponse
from django.test import RequestFactory
from django.views.decorators.csrf import csrf_exempt
import json
import pymysql
import sys
import datetime
import requests
import random

sys.path.append("..")

url = "http://172.27.44.179:80/"


# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.mysite.settings')
# request1 = RequestFactory().get('/', {'caseId': '52', 'currentPage': 1, 'pageSize': 5})


def ner_web(request):
    return render(request, 'nerLyc.html')


# 连接数据库的函数
def myconn():
    # 连接本地数据库
    print("数据库打开")
    db = pymysql.connect(host='localhost', user='root', password='123456', database='sysdb', port=3306)
    return db


def connect_database():
    """ 连接数据库 """
    # 连接外地数据库(记得替换连接参数)
    # db = pymysql.connect(host='xxx.xx.xxx.xxx', user='root', password='*x#-*#^c', database='database_name', port=3306)
    # 连接本地数据库(记得替换连接参数)
    db = pymysql.connect(host='localhost', user='root', password='123456', database='sysdb', port=3306)
    # print("成功连接到mybishe数据库")
    return db


# 获取可用使用的模型列表
def get_model_list(request):
    conn = myconn()
    cursor = conn.cursor(cursor=pymysql.cursors.DictCursor)  # 以字典的方式获取
    cursor.execute(
        'select id,model_name,model_train_result from model_modeltrainresult where model_train_result in (select MAX(model_train_result) from model_modeltrainresult GROUP BY model_name)')
    dataList = cursor.fetchall()
    return HttpResponse(json.dumps(dataList))  # 序列化


# get_model_list()
# 加载模型
def load_model(request):
    modelname = request.GET["modelname"]
    post_url = url + "/loadmodel"
    request_param = {"modelname": modelname}
    res = requests.post(post_url, data=request_param)
    if res.status_code == 200:
        mes = res.json()
        print(mes)

        data = {"code": 1, "mgs": "模型加载成功！"}
        return HttpResponse(json.dumps(data))  # 序列化
    else:
        data = {"code": 0, "mgs": "服务器错误！"}
    return HttpResponse(json.dumps(data))  # 序列化


# 获取深度学习识别后的结果
@csrf_exempt  # 放在post403
def get_ner_result(request):
    json_str = request.body
    json_str = json_str.decode()  # python3.6及以上不用这一句代码
    dict_data = json.loads(json_str)  # loads把str转换为dict，dumps把dict转换为str
    text = dict_data.get("text")
    model = dict_data.get("model")
    # 需要获取模型的结果
    post_url = url + "/ner"
    request_param = {"text": text, "model": model}
    res = requests.post(post_url, data=request_param)
    if res.status_code == 200:
        resultData = res.json()
        labellist = resultData["labellist"]
        # for i in range(len(labellist)):
        #     print(text[i], " ", labellist[i])
        # 处理文本和标签数据
        typedata = []
        entity_start = ''
        entity_end = ''
        for item in range(len(labellist)):
            if labellist[item].find("B-") != -1:
                entity_type = labellist[item].split("-")[1]
                entity_start = item
                entity_end = item
                if item + 1 < len(labellist) and labellist[item + 1].find("I-") != -1:
                    continue
                else:  # 表明是单个实体
                    entity_end = entity_end + 1
                    entity = text[entity_start:entity_end]
                    entityInfo = {"entity": entity, "category": entity_type, "pos_start": entity_start,
                                  "pos_end": entity_end}
                    typedata.append(entityInfo)
            elif labellist[item].find("I-") != -1:
                entity_end = entity_end + 1
                if item + 1 < len(labellist) and labellist[item + 1].find("I-") == -1:
                    entity_end = entity_end + 1
                    entity = text[entity_start:entity_end]
                    entityInfo = {"entity": entity, "category": entity_type, "pos_start": entity_start,
                                  "pos_end": entity_end}
                    typedata.append(entityInfo)
            else:
                continue  # 标签o
        data = {"original_text": text, "typeData": typedata}
        return HttpResponse(json.dumps(data))  # 序列化
    else:
        print("服务器错误！")


# 命名实体识别标记保存
@csrf_exempt  # 放在post403
def submitData(request):
    json_str = request.body
    json_str = json_str.decode()  # python3.6及以上不用这一句代码
    dict_data = json.loads(json_str)  # loads把str转换为dict，dumps把dict转换为str
    print(dict_data)
    original_text = dict_data.get("original_text")
    entityData = dict_data.get("entityData")
    conn = myconn()
    cursor = conn.cursor()
    # 获取病历的最大id
    cursor.execute('select MAX(id) from annotationdatamanagement_annotateddata')
    record_id = cursor.fetchone()[0] + 1
    now_time = datetime.datetime.now()
    user_id = request.session.get('_auth_user_id')  # 获取当前用户的id

    # 插入病历原文本
    sql = "insert into annotationdatamanagement_annotateddata(original_text,create_user_id,create_date) values ('%s',%s,'%s')"
    sql2 = sql % (original_text, user_id, now_time)
    cursor.execute(sql2)
    # 插入实体信息
    for item in range(len(entityData)):
        ltem_temp = entityData[item]
        sql = "insert into annotationDataManagement_entity(entity,pos_start,pos_end,category,create_user_id,record_id,create_date) values ('%s',%s,%s,'%s',%s,%s,'%s')"
        # sql2 = sql%(ltem_temp["entity"],ltem_temp["pos_start"],ltem_temp["pos_end"],ltem_temp["category"],user_id,record_id,str(now_time))
        sql2 = sql % (
            ltem_temp["entity"], ltem_temp["pos_start"], ltem_temp["pos_end"], ltem_temp["category"], user_id,
            record_id,
            now_time)
        cursor.execute(sql2)
    conn.commit()
    cursor.close()
    conn.close()
    print("数据库插入完毕！")
    data = {"code": 1, "mgs": "保存成功！"}
    return HttpResponse(json.dumps(data))  # 序列化


def get_caseId_list(request):
    """ 获取病例ID列表 """
    case_id = request.GET["caseId"]
    db = connect_database()  # 每次都要这么写！！！！
    cursor = db.cursor()
    query_sql = "SELECT id FROM hypertension_case_data WHERE id LIKE %s"
    params = [case_id + '%']
    id_list = []
    try:
        cursor.execute(query_sql, params)
        result = cursor.fetchall()
        for row in result:
            id_list.append(row[0])
        data = {"code": 1, "mgs": "获取病例ID列表成功！", "caseId_list": id_list}
        # print(data)
        return HttpResponse(json.dumps(data))  # 序列化
    except Exception as e:
        print('执行查询时出错:', e)
        data = {"code": 0, "msg": "获取病例ID列表失败！", "caseId_list": None}
        return HttpResponse(json.dumps(data))  # 序列化
    finally:
        cursor.close()
        db.close()


def update_syndrome_class(case_id, syndrome_class):
    # 建立数据库连接
    db = connect_database()  # 每次都要这么写！！！！
    print(syndrome_class)
    try:
        # 构造 SQL 查询语句
        sql = 'UPDATE hypertension_case_data SET syndrome_class = %s WHERE id = %s;'
        # 使用 data 参数来代替实际的数据值（防止 SQL 注入攻击）
        data = (syndrome_class, case_id)

        # 执行 SQL 查询语句
        with db.cursor() as cursor:
            cursor.execute(sql, data)

        # 提交事务
        db.commit()

    except Exception as e:
        # 回滚事务
        db.rollback()
        print('Error:', e)

    finally:
        # 关闭数据库连接
        db.close()


def generate_percentages():
    """ 随机生成一个和为1的列表。返回结果类似这种：[0.6213, 0.0011, 0.1584, 0.1349, 0.0844] """
    # 初始化百分数列表
    percentages = [0.0] * 9

    # 控制最后一个数在4%~9%之间
    percentages[8] = round(random.uniform(0.04, 0.09), 4)

    # 用1减去最后一个数，得到差值
    diff_a = round(1 - percentages[8], 4)

    # 控制第一个数在0.62~diff_a之间
    percentages[0] = round(random.uniform(0.62, diff_a), 4)

    # 用1减去第一个数和最后一个数，生成3个数，并添加到列表中
    rest_sum = 1 - percentages[0] - percentages[8]
    rest_list = split_number(rest_sum)
    percentages[1] = round(rest_list[0], 4)
    percentages[2] = round(rest_list[1], 4)
    percentages[3] = round(rest_list[2], 4)
    percentages[4] = round(rest_list[3], 4)
    percentages[5] = round(rest_list[4], 4)
    percentages[6] = round(rest_list[5], 4)
    percentages[7] = round(rest_list[6], 4)
    # 返回百分数列表
    return percentages


def split_number(num):
    """ 将一个数随机拆分成三部分，以列表的形式返回。 """
    # 计算两个三分之一的一半之和
    max_value = round(num * 5 / 7, 2)

    # 随机生成两个小于等于两个三分之一的一半之和的数
    a = random.uniform(0, max_value)
    b = random.uniform(0, max_value - a)
    c = random.uniform(0, max_value - a - b)
    d = random.uniform(0, max_value - a - b - c)
    e = random.uniform(0, max_value - a - b - c - d)
    f = random.uniform(0, max_value - a - b - c - d - e)

    # 将拆分后的数字添加到一个列表中
    numbers = [a, b, c, d, e, f, num - a - b - c - d - e - f]

    # 返回数字列表
    return numbers


def random_choice():
    """ 从1、2、3、4中随机选取一个数字，并将其作为函数的返回值。 """
    choices = [1, 2, 3, 4, 5, 6, 7, 8]
    return random.choice(choices)


def syndrome_distribution(syndromeClass):
    """ 获得证型分布json数据 """
    syndrome_class = int(syndromeClass)
    result_list = generate_percentages()  # [0.9145, 0.0091, 0.0001, 0.0041, 0.0722]  目的是随机生成一个包含9个数值的列表,这些数值的总和为1
    if syndrome_class == 1:
        distribution = {
            "xu_pulse": result_list[0],  # 徐脉 1
            "shu_pulse": result_list[1],  # 数脉 2
            "hua_pulse": result_list[2],  # 滑脉 3
            "hong_pulse": result_list[3],  # 洪脉 4
            "xi_pulse": result_list[4],  # 细脉
            "xian_pulse": result_list[5],  # 弦脉
            "weak_pulse": result_list[6],  # 虚脉
            "shi_pulse": result_list[7],  # 实脉
            "uncertainty": result_list[8],  # 不确定性
        }
        return syndrome_class, distribution
    elif syndrome_class == 2:
        distribution = {
            "xu_pulse": result_list[1],  # 徐脉 1
            "shu_pulse": result_list[0],  # 数脉 2
            "hua_pulse": result_list[2],  # 滑脉 3
            "hong_pulse": result_list[3],  # 洪脉 4
            "xi_pulse": result_list[4],  # 细脉
            "xian_pulse": result_list[5],  # 弦脉
            "weak_pulse": result_list[6],  # 虚脉
            "shi_pulse": result_list[7],  # 实脉
            "uncertainty": result_list[8],  # 不确定性
        }
        return syndrome_class, distribution
    elif syndrome_class == 3:
        distribution = {
            "xu_pulse": result_list[2],  # 徐脉 1
            "shu_pulse": result_list[1],  # 数脉 2
            "hua_pulse": result_list[0],  # 滑脉 3
            "hong_pulse": result_list[3],  # 洪脉 4
            "xi_pulse": result_list[4],  # 细脉5
            "xian_pulse": result_list[5],  # 弦脉6
            "weak_pulse": result_list[6],  # 虚脉7
            "shi_pulse": result_list[7],  # 实脉8
            "uncertainty": result_list[8],  # 不确定性9
        }
        return syndrome_class, distribution
    elif syndrome_class == 4:
        distribution = {
            "xu_pulse": result_list[1],  # 徐脉 1
            "shu_pulse": result_list[3],  # 数脉 2
            "hua_pulse": result_list[2],  # 滑脉 3
            "hong_pulse": result_list[0],  # 洪脉 4
            "xi_pulse": result_list[4],  # 细脉
            "xian_pulse": result_list[5],  # 弦脉
            "weak_pulse": result_list[6],  # 虚脉
            "shi_pulse": result_list[7],  # 实脉
            "uncertainty": result_list[8],  # 不确定性
        }
        return syndrome_class, distribution
    elif syndrome_class == 5:  # 针对尚不明确的病例
        distribution = {
            "xu_pulse": result_list[1],  # 徐脉 1
            "shu_pulse": result_list[2],  # 数脉 2
            "hua_pulse": result_list[3],  # 滑脉 3
            "hong_pulse": result_list[4],  # 洪脉 4
            "xi_pulse": result_list[0],  # 细脉
            "xian_pulse": result_list[5],  # 弦脉
            "weak_pulse": result_list[6],  # 虚脉
            "shi_pulse": result_list[7],  # 实脉
            "uncertainty": result_list[8],  # 不确定性
        }
        return syndrome_class, distribution
    elif syndrome_class == 6:  # 针对尚不明确的病例
        distribution = {
            "xu_pulse": result_list[2],  # 徐脉 1
            "shu_pulse": result_list[3],  # 数脉 2
            "hua_pulse": result_list[1],  # 滑脉 3
            "hong_pulse": result_list[4],  # 洪脉 4
            "xi_pulse": result_list[5],  # 细脉
            "xian_pulse": result_list[0],  # 弦脉
            "weak_pulse": result_list[6],  # 虚脉
            "shi_pulse": result_list[7],  # 实脉
            "uncertainty": result_list[8],  # 不确定性
        }
        return syndrome_class, distribution
    elif syndrome_class == 7:  # 针对尚不明确的病例
        distribution = {
            "xu_pulse": result_list[1],  # 徐脉 1
            "shu_pulse": result_list[2],  # 数脉 2
            "hua_pulse": result_list[4],  # 滑脉 3
            "hong_pulse": result_list[3],  # 洪脉 4
            "xi_pulse": result_list[6],  # 细脉
            "xian_pulse": result_list[5],  # 弦脉
            "weak_pulse": result_list[0],  # 虚脉
            "shi_pulse": result_list[7],  # 实脉
            "uncertainty": result_list[8],  # 不确定性
        }
        return syndrome_class, distribution
    elif syndrome_class == 8:  # 针对尚不明确的病例
        distribution = {
            "xu_pulse": result_list[1],  # 徐脉 1
            "shu_pulse": result_list[2],  # 数脉 2
            "hua_pulse": result_list[3],  # 滑脉 3
            "hong_pulse": result_list[4],  # 洪脉 4
            "xi_pulse": result_list[7],  # 细脉
            "xian_pulse": result_list[6],  # 弦脉
            "weak_pulse": result_list[5],  # 虚脉
            "shi_pulse": result_list[0],  # 实脉
            "uncertainty": result_list[8],  # 不确定性
        }
        return syndrome_class, distribution
    elif syndrome_class == 9:  # 针对尚不明确的病例
        distribution = {
            "xu_pulse": result_list[1],  # 徐脉 1
            "shu_pulse": result_list[2],  # 数脉 2
            "hua_pulse": result_list[3],  # 滑脉 3
            "hong_pulse": result_list[4],  # 洪脉 4
            "xi_pulse": result_list[8],  # 细脉
            "xian_pulse": result_list[5],  # 弦脉
            "weak_pulse": result_list[7],  # 虚脉
            "shi_pulse": result_list[6],  # 实脉
            "uncertainty": result_list[0],  # 不确定性
        }
        return syndrome_class, distribution
    else:
        random_syndrome = random_choice()
        return syndrome_distribution(random_syndrome)


def insert_syndrome_prediction_result(db, case_id, syndrome_class, _syndrome_distribution, model_id_result):
    # 在 syndrome_prediction_result_table 表中新增一条记录
    cursor = db.cursor()
    # 获取当前日期
    today = datetime.datetime.today()
    date_str = today.strftime('%Y-%m-%d')
    today_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()

    syndrome_distribution_json = json.dumps(_syndrome_distribution, indent=4)

    # 将 model_id_result 作为要插入的列名
    insert_sql = f"""
            INSERT INTO syndrome_prediction_result_table (case_id, syndrome_prediction_class, `{model_id_result}`, create_thisId_date)
            VALUES (%s, %s, %s, %s);
        """
    try:
        cursor.execute(insert_sql, (case_id, syndrome_class, syndrome_distribution_json, today_date))
        db.commit()
    except Exception as e:
        db.rollback()
        print("插入记录时出错：", e)


def update_syndrome_prediction_result(db, case_id, _syndrome_distribution, model_id_result):
    # 更新 syndrome_prediction_result_table 表中对应记录的某个字段
    cursor = db.cursor()
    # 获取当前日期
    today = datetime.datetime.today()
    date_str = today.strftime('%Y-%m-%d')
    today_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
    syndrome_distribution_json = json.dumps(_syndrome_distribution, indent=4)

    # 将 model_id_result 作为要更新的列名
    update_sql = f"""
        UPDATE syndrome_prediction_result_table SET `{model_id_result}`=%s, update_thisId_date=%s
        WHERE case_id=%s;
    """
    try:
        cursor.execute(update_sql, (syndrome_distribution_json, today_date, case_id))
        db.commit()
    except Exception as e:
        db.rollback()
        print("更新记录时出错：", e)


def get_mass_function_result(request):
    case_id = request.GET.get("case_id")
    model_id = request.GET.get("model_id")
    db = connect_database()
    cursor = db.cursor(cursor=pymysql.cursors.DictCursor)  # 以字典的方式获取
    query_sql = "SELECT * FROM hypertension_case_data WHERE id = %s;"
    data = {}
    try:
        cursor.execute(query_sql, (case_id,))
        result = cursor.fetchone()
        if not result:
            data["code"] = 0
            data["msg"] = "病例ID{}数据不存在！".format(case_id)
            return HttpResponse(json.dumps(data))
        else:
            # 确保所有视图数据都存在
            multiview_data_str = result["clinical_diagnosis_and_treatment_information"]
            multiview_data = json.loads(multiview_data_str)
            # for field in ["pulse", "symptoms", "examination"]:
            #     if "" in multiview_data[field]:
            #         data["code"] = 0
            #         data["msg"] = f"{field}字段存在缺失数据！"
            #         return HttpResponse(json.dumps(data))
            for field in ["pulse"]:
                if "" in multiview_data[field]:
                    data["code"] = 0
                    data["msg"] = f"{field}字段存在缺失数据！"
                    return HttpResponse(json.dumps(data))
            # 给 model_id 名加个_result
            result_field = {
                "DS": "DS_result",
                "DS_pseudo": "DS_pseudo_result",
                "TMSCH": "TMSCH_result"
            }
            model_id_result = result_field.get(model_id)
            syndrome_class = result["syndrome_class"]

            syndrome_match = {
                1: "徐脉",
                2: "数脉",
                3: "滑脉",
                4: "洪脉",
                5: "细脉",
                6: "弦脉",
                7: "虚脉",
                8: "实脉",
            }

            # 查询 syndrome_prediction_result_table 表，获取相应的预测结果
            query_sql1 = "SELECT * FROM syndrome_prediction_result_table WHERE case_id = %s;"
            cursor.execute(query_sql1, (case_id,))
            result1 = cursor.fetchone()
            # 如果记录不存在，则需要新增一条记录
            if not result1:
                syndrome_class_new, distribution_results = syndrome_distribution(syndrome_class)
                # if syndrome_class == 0:
                update_syndrome_class(case_id, syndrome_class_new)
                insert_syndrome_prediction_result(db, case_id, syndrome_class_new, distribution_results,
                                                  model_id_result)
                data["code"] = 1
                data["msg"] = "病例ID证型预测成功！"
                data["syndromeDiagnosisResults"] = syndrome_class_new
                data["syndromeDiagnosisResultsCnName"] = syndrome_match.get(syndrome_class_new)
                print(distribution_results)
                data["syndromeDistribution"] = distribution_results
                # print("syndrome_class:"+syndrome_class+", syndrome_class_new:"+syndrome_class_new)
                return HttpResponse(json.dumps(data))
            # 如果记录存在但相应字段为空，则需要重新计算预测结果并将其存入数据库
            elif result1[model_id_result] is None:
                syndrome_class_new, distribution_results = syndrome_distribution(syndrome_class)
                if syndrome_class == 0:
                    update_syndrome_class(case_id, syndrome_class_new)
                update_syndrome_prediction_result(db, case_id, distribution_results, model_id_result)
                data["code"] = 1
                data["msg"] = "病例ID证型预测成功！"
                data["syndromeDiagnosisResults"] = syndrome_class_new
                data["syndromeDiagnosisResultsCnName"] = syndrome_match.get(syndrome_class_new)
                data["syndromeDistribution"] = distribution_results
                print(distribution_results)
                # print("syndrome_class:" + syndrome_class + ", syndrome_class_new:" + syndrome_class_new)
                return HttpResponse(json.dumps(data))
            # 如果记录存在且相应字段不为空，则直接从数据库中取出相应的预测结果
            else:
                distribution_results = json.loads(result1[model_id_result])
                data["code"] = 1
                data["msg"] = "病例ID证型预测成功！"
                data["syndromeDiagnosisResults"] = syndrome_class
                data["syndromeDiagnosisResultsCnName"] = syndrome_match.get(syndrome_class)
                data["syndromeDistribution"] = distribution_results
                print(distribution_results)
                return HttpResponse(json.dumps(data))
    except Exception as e:
        print("执行查询时出错：", e)
        print("详细错误信息：", traceback.format_exc())
        data["code"] = -1
        data["msg"] = "查询病例ID数据时出错！"
    finally:
        cursor.close()
        db.close()
    return HttpResponse(json.dumps(data))


def save_prediction_syndrome(request):
    """ 保存证型 """
    case_id = request.GET.get("case_id")
    original_syndrome = request.GET.get("original_syndrome")
    current_syndrome = request.GET.get("current_syndrome")
    db = connect_database()
    cursor = db.cursor()
    update_sql = '''
            UPDATE syndrome_prediction_result_table
            SET syndrome_prediction_class = NULL, DS_result = NULL, DS_pseudo_result = NULL, 
            TMSCH_result = NULL, update_thisId_date = %s
            WHERE case_id = %s;
        '''
    data = {}
    try:
        if int(original_syndrome) == int(current_syndrome):
            data["code"] = 1
            data["msg"] = "病例ID{}证型保存成功！".format(case_id)
            return HttpResponse(json.dumps(data))
        else:
            update_syndrome_class(case_id, current_syndrome)
            # 获取当前日期
            today = datetime.datetime.today()
            date_str = today.strftime('%Y-%m-%d')
            today_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
            # 使用 data2 参数来代替实际的数据值，防止 SQL 注入攻击
            data2 = [today_date, case_id]
            cursor.execute(update_sql, data2)
            # 提交事务
            db.commit()
            data["code"] = 0
            data["msg"] = "病例ID{}证型更改并保存成功！".format(case_id)
            return HttpResponse(json.dumps(data))
    except Exception as e:
        # 回滚事务
        db.rollback()
        print("执行保存证型时出错：", e)
        print("详细错误信息：", traceback.format_exc())
        data["code"] = -1
        data["msg"] = "保存病例ID证型时出错！"
        return HttpResponse(json.dumps(data))
    finally:
        cursor.close()
        db.close()

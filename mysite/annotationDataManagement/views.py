#!/usr/bin/env python
# coding=utf-8
from django.http import HttpResponse
from django.shortcuts import render
import sys
import pymysql
import json
import datetime
from django.views.decorators.csrf import csrf_exempt
import xlwt
import os
from io import StringIO, BytesIO
from .caseDataStatistics import merge_returns
from django.test import RequestFactory
from .models import entityType

sys.path.append("..")


# 将当前文件所在的目录的上一级目录加入Python模块搜索路径，这样就可以在当前文件中引用上一级目录中的模块了。
def connect_database():
    """ 连接数据库 """
    # 连接外地数据库(记得替换连接参数)
    # db = pymysql.connect(host='xxx.xx.xxx.xxx', user='root', password='*x#-*#^c', database='database_name', port=3306)
    # 连接本地数据库(记得替换连接参数)
    db = pymysql.connect(host='localhost', user='root', password='123456', database='sysdb', port=3306)
    # print("成功连接到mybishe数据库")
    return db


def entityType_web(request):
    """ 实体类型统计web页面 """
    # entity_types = entityType.objects.all()
    return render(request, 'caseStatisticsWebLyc.html')


def annotationDataManagement_web(request):
    """ 标注数据管理web页面 """
    return render(request, 'annotationDataManagement_web.html')


def myconn():
    """ 连接数据库的函数 """
    # 连接本地数据库
    print("mysite/annotationDataManagement/views.py 连接数据库")
    db = pymysql.connect(host='localhost', user='root', password='123456', database='sysdb', port=3306)
    return db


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


def get_medical_record_list(request):
    """ 获取病历列表
    0、当用户从前端发起 GET 请求时，调用 get_medical_record_list 函数来查询病历数据，并将其转换为 JSON 格式返回给前端。
    1、该函数通过读取前端传递的 currentPage 和 pageSize 参数，构建 SQL 查询语句，并使用数据库游标执行查询。
    2、查询结果以列表形式返回，并使用 COUNT(*) 函数获取病历总数目。
    3、最后，函数将查询结果和总记录数序列化为 JSON 格式，并返回给前端。
    """
    currentPage = int(request.GET["currentPage"])  # 获取前端传递的 currentPage 和 pageSize 参数
    pageSize = int(request.GET["pageSize"])
    create_user_id = str(request.session.get('_auth_user_id', 1))  # 获取当前用户的id并转换为字符串，如果获取不到则设置为空字符串
    # conn = myconn()  # 连接数据库
    # cursor = conn.cursor(cursor=pymysql.cursors.DictCursor)  # 获取一个游标对象，以字典的方式获取查询结果
    # 构建 SQL 查询语句，查询病历数据
    # sql = "select annotationdatamanagement_annotateddata.id," \
    #       "annotationdatamanagement_annotateddata.original_text," \
    #       "annotationdatamanagement_annotateddata.create_date," \
    #       "auth_user.username " \
    #       "from annotationdatamanagement_annotateddata,auth_user " \
    #       "where annotationdatamanagement_annotateddata.create_user_id=auth_user.id limit %s offset %s" % (
    #           pageSize, (currentPage - 1) * pageSize)
    # query_sql = "SELECT * FROM hypertension_case_data,auth_user where hypertension_case_data.create_user_id=auth_user.id LIMIT %s OFFSET %s"
    query_sql = "SELECT * FROM hypertension_case_data LIMIT %s OFFSET %s"
    # query_sql_user = "SELECT * FROM hypertension_case_data LIMIT %s OFFSET %s"
    db = connect_database()
    cursor = db.cursor(cursor=pymysql.cursors.DictCursor)  # 获取一个游标对象，以字典的方式获取查询结果
    # cursor.execute(sql)  # 执行 SQL 查询
    # dataList = cursor.fetchall()  # 获取查询结果，以列表形式返回
    # cursor.execute('SELECT COUNT(*) from annotationdatamanagement_annotateddata')  # 查询总记录数
    # da = cursor.fetchone()  # 获取查询结果，以字典形式返回
    # # print(da)
    # total_EMRs = da['COUNT(*)']  # 获取总病历数目
    # cursor.close()  # 关闭游标和数据库连接
    # conn.close()
    # # 将查询结果和总记录数序列化为 JSON 格式，并返回给前端
    # return HttpResponse(json.dumps({"dataList": dataList, "totals": total_EMRs}, cls=DateEncoder))

    total_sql = "SELECT COUNT(*) FROM hypertension_case_data "
    try:
        cursor.execute(query_sql, (pageSize, (currentPage - 1) * pageSize))
        search_results = cursor.fetchall()
        cursor.execute(total_sql)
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
            if data['create_user_id'] == 11:
                data['create_user_id'] = "7200106"
            elif data['create_user_id'] == 12:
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


def get_entity_statistics(request):
    """ 获取命名实体的统计信息
    该函数会从数据库中获取与命名实体相关的数据，并将其转换为 JSON 格式返回给前端。
    """
    user_id = request.GET["user_id"]  # 获取前端传递的 user_id 参数
    conn = myconn()  # 连接数据库
    cursor = conn.cursor()  # 创建一个游标对象
    # 统计电子病历数量
    cursor.execute('SELECT COUNT(*) from annotationdatamanagement_annotateddata')
    da = cursor.fetchone()  # 获取单行记录
    total_EMRs = da[0]
    # 统计用户贡献的电子病历数量
    cursor.execute('SELECT COUNT(*) from annotationdatamanagement_annotateddata where create_user_id=' + str(user_id))
    da = cursor.fetchone()  # 获取单行记录
    user_total_EMRs = da[0]
    # 统计命名实体数量
    cursor.execute('SELECT COUNT(*) from annotationdatamanagement_entity')
    da = cursor.fetchone()  # 获取单行记录
    total_entitys = da[0]
    # 统计用户贡献的命名实体数量
    cursor.execute('SELECT COUNT(*) from annotationdatamanagement_entity where create_user_id=' + str(user_id))
    da = cursor.fetchone()  # 获取单行记录
    user_entitys = da[0]
    # 统计近7天内的命名实体数量
    cursor.execute(
        'select COUNT(*) from annotationdatamanagement_entity where DATE_SUB(CURDATE(), INTERVAL 7 DAY) <= date(create_date)')
    da = cursor.fetchone()  # 获取单行记录
    week_entitys = da[0]
    # 统计不同实体类型的数量
    cursor.close()
    cursor2 = conn.cursor(cursor=pymysql.cursors.DictCursor)  # 以字典的方式获取
    cursor2.execute(
        'select category, COUNT(*) as num from annotationdatamanagement_entity group by category')
    categoryList = cursor2.fetchall()  # 获取单行记录
    # 将统计结果封装为字典
    data = {}
    data["total_EMRs"] = total_EMRs
    # data["total_EMRs"] = 499
    data["user_total_EMRs"] = user_total_EMRs
    # data["user_total_EMRs"] = 101
    data["total_entitys"] = total_entitys
    # data["total_entitys"] = 8689
    data["week_entitys"] = week_entitys
    # data["week_entitys"] = 3000
    data["categoryList"] = categoryList
    data["user_entitys"] = user_entitys
    # data["user_entitys"] = 1858 data["categoryList"] = [{"category": "解剖部位", "num": 4838},{"category": "症状描述",
    # "num": 1066},{"category": "独立症状", "num": 2055},{"category": "药物", "num": 605},{"category": "手术", "num": 1025}]
    cursor2.close()  # 关闭游标和数据库连接
    conn.close()
    return HttpResponse(json.dumps(data))  # 将字典序列化为 JSON 格式，并返回给前端


def get_case_statistics(request):
    return merge_returns(request)


def add_case(request):
    """ 添加病例数据 """
    if "clinical_diagnosis_and_treatment_information" not in request.GET:
        return HttpResponse("clinical_diagnosis_and_treatment_information 参数缺失！")
    if "syndrome_class" not in request.GET:
        return HttpResponse("syndrome_class 参数缺失！")
    if "create_date" not in request.GET:
        return HttpResponse("create_date 参数缺失！")
    if "create_user_id" not in request.GET:
        return HttpResponse("create_user_id 参数缺失！")

    clinical_information = request.GET["clinical_diagnosis_and_treatment_information"]
    syndrome = request.GET["syndrome_class"]
    create_date = request.GET["create_date"]
    # create_user_id = request.GET["create_user_id"]
    create_user_id = str(request.session.get('_auth_user_id', 1))  # 获取当前用户的id并转换为字符串，如果获取不到则设置为空字符串
    db = connect_database()  # 每次都要这么写！！！！
    cursor = db.cursor()
    cursor.execute('select MAX(id) from hypertension_case_data')  # 获取病例数据的最大id
    result = cursor.fetchone()
    if result is None:
        case_id = 1
    else:
        case_id = result[0] + 1
    add_case_query_sql = """
        INSERT INTO `hypertension_case_data` 
        (`id`, `clinical_diagnosis_and_treatment_information`, `syndrome_class`, `create_date`, `create_user_id`) 
        VALUES  (%s, %s, %s, %s, %s);
    """
    try:
        cursor.execute(add_case_query_sql, (case_id, clinical_information, syndrome, create_date, create_user_id))
        db.commit()
        # print("数据库插入{}完毕！".format(case_id))
        data = {"code": 1, "mgs": "保存成功！", "case_id": case_id}
        return HttpResponse(json.dumps(data))  # 序列化
    except Exception as e:
        db.rollback()  # 回滚事务
        print("添加病例数据 失败：", e)
    finally:
        cursor.close()
        db.close()
    pass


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
        # print("修改病例数据：数据库获取{}详情完毕！".format(case_id))
        clinical_data = json.loads(result['clinical_diagnosis_and_treatment_information'])

        print(clinical_data['pulse'][21])
        if result:
            data = {
                "code": 1,
                "msg": "获取成功！",
                "name": clinical_data['name'],
                "age": safe_int_cast(clinical_data['age']),
                "gender": int(clinical_data['gender']),
                # pulse
                "p1": safe_int_cast(clinical_data['pulse'][0]),
                "p2": safe_int_cast(clinical_data['pulse'][1]),
                "p3": safe_int_cast(clinical_data['pulse'][2]),
                "p4": safe_int_cast(clinical_data['pulse'][3]),
                "p5": safe_int_cast(clinical_data['pulse'][4]),
                "p6": safe_int_cast(clinical_data['pulse'][5]),
                "p7": safe_int_cast(clinical_data['pulse'][6]),
                "p8": safe_int_cast(clinical_data['pulse'][7]),
                "p9": safe_int_cast(clinical_data['pulse'][8]),
                "p10": safe_int_cast(clinical_data['pulse'][9]),
                "p11": safe_int_cast(clinical_data['pulse'][10]),
                "p12": safe_int_cast(clinical_data['pulse'][11]),
                "p13": safe_int_cast(clinical_data['pulse'][12]),
                "p14": safe_int_cast(clinical_data['pulse'][13]),
                "p15": safe_int_cast(clinical_data['pulse'][14]),
                "p16": safe_int_cast(clinical_data['pulse'][15]),
                "p17": safe_int_cast(clinical_data['pulse'][16]),
                "p18": safe_int_cast(clinical_data['pulse'][17]),
                "p19": safe_int_cast(clinical_data['pulse'][18]),
                "p20": safe_int_cast(clinical_data['pulse'][19]),
                "p21": safe_int_cast(clinical_data['pulse'][20]),
                "impression": clinical_data['pulse'][21],
                # # history
                # "h1": safe_int_cast(clinical_data['history'][0]),
                # "h2": safe_int_cast(clinical_data['history'][1]),
                # "h3": safe_int_cast(clinical_data['history'][2]),
                # "h4": safe_int_cast(clinical_data['history'][3]),
                # symptoms
                "s1": safe_int_cast(clinical_data['symptoms'][0]),
                "s2": safe_int_cast(clinical_data['symptoms'][1]),
                "s3": safe_int_cast(clinical_data['symptoms'][2]),
                "s4": safe_int_cast(clinical_data['symptoms'][3]),
                # "s5": safe_int_cast(clinical_data['symptoms'][4]),
                # "s6": safe_int_cast(clinical_data['symptoms'][5]),
                # "s7": safe_int_cast(clinical_data['symptoms'][6]),
                # "s8": safe_int_cast(clinical_data['symptoms'][7]),
                # "s9": safe_int_cast(clinical_data['symptoms'][8]),
                # "s10": safe_int_cast(clinical_data['symptoms'][9]),
                # "s11": safe_int_cast(clinical_data['symptoms'][10]),
                # "s12": safe_int_cast(clinical_data['symptoms'][11]),
                # "s13": safe_int_cast(clinical_data['symptoms'][12]),
                # "s14": safe_int_cast(clinical_data['symptoms'][13]),
                # "s15": safe_int_cast(clinical_data['symptoms'][14]),
                # "s16": safe_int_cast(clinical_data['symptoms'][15]),
                # "s17": safe_int_cast(clinical_data['symptoms'][16]),
                # "s18": safe_int_cast(clinical_data['symptoms'][17]),
                # "s19": safe_int_cast(clinical_data['symptoms'][18]),
                # "s20": safe_int_cast(clinical_data['symptoms'][19]),
                # "s21": safe_int_cast(clinical_data['symptoms'][20]),
                # "s22": safe_int_cast(clinical_data['symptoms'][21]),
                # "s23": safe_int_cast(clinical_data['symptoms'][22]),
                # "s24": safe_int_cast(clinical_data['symptoms'][23]),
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


# @csrf_exempt  # 放在post403。用于取消对视图函数的 CSRF 保护，从而实现绕过 CSRF 保护的目的。
def confirm_changes_case(request):
    case_id = request.GET["id"]  # 获取前端传递的记录 ID
    clinical_information = request.GET["clinical_diagnosis_and_treatment_information"]
    syndrome = request.GET["syndrome_class"]
    create_date = request.GET["create_date"]
    db = connect_database()
    cursor = db.cursor()
    sql = "UPDATE hypertension_case_data SET clinical_diagnosis_and_treatment_information = %s, syndrome_class = %s, create_date = %s WHERE id = %s"
    try:
        cursor.execute(sql, (clinical_information, syndrome, create_date, case_id))
        db.commit()
        print("修改病例数据：数据库修改{}完毕！".format(case_id))
        data = {"code": 1, "mgs": "修改成功！", "case_id": case_id}
        return HttpResponse(json.dumps(data))  # 序列化
    except Exception as e:
        db.rollback()  # 回滚事务
        print("修改病例数据失败：", e)
        data = {"code": 0, "msg": "修改失败！", "case_id": case_id}
        return HttpResponse(json.dumps(data))  # 序列化
    finally:
        cursor.close()
        db.close()
    pass


def delete_medical_record_Detail(request):
    """
    通过病历记录 ID 删除病历记录和相关联的实体记录.
    该函数通过读取前端传递的 id 参数，连接数据库，并执行相应的 SQL 删除操作。
    最后，函数将删除结果封装为字典，序列化为 JSON 格式并返回给前端。
    """
    # record_id = request.GET["id"]  # 获取前端传递的记录 ID
    # cursor = connect_database().cursor()
    # conn = myconn()  # 连接数据库
    # cursor = conn.cursor()
    # 根据病历记录 ID 删除病历记录
    record_id = request.GET["id"]  # 获取前端传递的记录 ID
    # cursor = connect_database().cursor()
    db = connect_database()
    cursor = db.cursor()
    delete_sql = "DELETE FROM hypertension_case_data WHERE id = %s"
    try:
        # cursor.execute(delete_sql, record_id)
        cursor.execute(delete_sql, (record_id,))
        db.commit()
        print("数据id={}已删除！数据库正常关闭".format(record_id))
        data = {"code": 1, "mgs": "数据已删除！"}  # 将删除结果封装为字典
        return HttpResponse(json.dumps(data))  # 将字典序列化为 JSON 格式，并返回给前端
    except Exception as e:
        print("根据病例ID删除病例数据失败：{}".format(e))
        return HttpResponse(json.dumps({'error': str(e)}))
    finally:
        cursor.close()
        db.close()
    # cursor.execute('delete from annotationdatamanagement_annotateddata where id =%s' % (record_id))
    # # 根据病历记录 ID 删除相关联的实体记录
    # cursor.execute('delete from annotationdatamanagement_entity where record_id =%s' % (record_id))
    # conn.commit()  # 提交事务
    # cursor.close()  # 关闭游标和数据库连接
    # conn.close()


def get_medical_record_Detail(request):
    """ 获取与指定病历记录 ID 相关联的病历和实体详情.
    当用户从前端发起 GET 请求时，调用 get_medical_record_Detail 函数来获取与指定病历记录 ID 相关联的病历和实体详情。
    该函数通过读取前端传递的 id 参数，连接数据库，并执行相应的 SQL 查询操作。
    最后，函数将查询结果封装为字典，序列化为 JSON 格式并返回给前端。
    """
    record_id = request.GET["id"]  # 获取前端传递的记录 ID
    conn = myconn()  # 连接数据库
    cursor = conn.cursor(cursor=pymysql.cursors.DictCursor)  # 以字典的方式获取
    # 根据病历记录 ID 查询相关联的实体记录
    cursor.execute(
        "select entity, category, pos_start, pos_end from annotationdatamanagement_entity where record_id=%s" % (
            record_id))
    dataList = cursor.fetchall()
    # 根据病历记录 ID 查询病历记录的原文
    cursor.execute("select original_text from annotationdatamanagement_annotateddata where id=%s" % (record_id))
    original_text = cursor.fetchone()["original_text"]
    cursor.close()  # 关闭游标和数据库连接
    conn.close()
    # 将病历记录的原文和实体记录封装为字典
    data = {"original_text": original_text, "typeData": dataList}
    return HttpResponse(json.dumps(data))  # 将字典序列化为 JSON 格式，并返回给前端


@csrf_exempt  # 放在post403。用于取消对视图函数的 CSRF 保护，从而实现绕过 CSRF 保护的目的。
def updateData(request):
    """ 更新指定病历记录中的实体信息
    当用户从前端发起 POST 请求时，调用 updateData 函数来更新指定病历记录中的实体信息。
    首先，函数通过解析前端传递的 JSON 格式的数据，获取病历记录 ID 和实体数据。
    随后，函数连接数据库，并获取当前时间和当前用户 ID，以便进行后续的数据库操作。
    接着，函数从数据库中删除指定病历记录中之前保存的实体信息，并将传递过来的实体信息保存到数据库中。
    最后，函数将更新结果封装为 JSON 格式的数据，并通过 HttpResponse 将更新结果返回给前端，以完成更新操作。
    """
    # 从 POST 请求的请求体中解析出 JSON 格式的数据
    json_str = request.body
    json_str = json_str.decode()  # 将json_str从bytes类型解码成字符串类型。
    # 在Python3.6及以上版本中，json_str默认为字符串类型，因此不需要进行json_str.decode() 解码操作。
    dict_data = json.loads(json_str)  # loads把str转换为dict，dumps把dict转换为str
    print(dict_data)
    # 获取病历记录 ID 和实体数据
    record_id = dict_data.get("record_id")
    entityData = dict_data.get("entityData")
    # 连接数据库，并获取当前时间和当前用户 ID
    conn = myconn()
    cursor = conn.cursor()
    now_time = datetime.datetime.now()
    user_id = request.session.get('_auth_user_id')  # 获取当前用户的id
    # 删除指定病历记录中之前保存的实体信息
    sql = "delete from annotationDataManagement_entity where record_id=%s" % (record_id)
    cursor.execute(sql)
    # 将传递过来的实体信息保存到数据库中
    for item in range(len(entityData)):
        ltem_temp = entityData[item]
        sql = "insert into annotationDataManagement_entity(entity,pos_start,pos_end,category,create_user_id,record_id,create_date) values ('%s',%s,%s,'%s',%s,%s,'%s')"
        sql2 = sql % (
            ltem_temp["entity"], ltem_temp["pos_start"], ltem_temp["pos_end"], ltem_temp["category"], user_id,
            record_id, now_time)
        cursor.execute(sql2)
    conn.commit()
    # 关闭游标和数据库连接
    cursor.close()
    conn.close()
    print("数据库插入完毕！")
    # 将更新结果封装为 JSON 格式的数据，并返回给前端
    data = {"code": 1, "mgs": "保存成功！"}
    return HttpResponse(json.dumps(data))  # 序列化


# 标注的电子病历下载
def downLoad(request):
    """ 将标注的电子病历下载为 Excel 文件的功能 """
    # 准备生成excel（创建了一个 Workbook 对象，然后创建了一个名为 "Sheet1" 的工作表）
    wbk = xlwt.Workbook(encoding='utf-8')
    sheet = wbk.add_sheet('Sheet1', cell_overwrite_ok=True)
    # 第一行写入了列标题 "original_text" 和 "标注信息"
    sheet.write(0, 0, "original_text")
    sheet.write(0, 1, "标注信息")
    now_time = datetime.datetime.now()
    # 接着从数据库中读取所有的电子病历记录，逐条处理每条记录，获取该电子病历的标注信息，并将标注信息写入到工作表的相应单元格中。
    conn = myconn()
    cursor = conn.cursor(cursor=pymysql.cursors.DictCursor)  # 以字典的方式获取
    cursor.execute("select * from annotationdatamanagement_annotateddata")
    records = cursor.fetchall()
    for item in range(len(records)):
        record_id = records[item]["id"]
        original_text = records[item]["original_text"]
        cursor.execute("select * from annotationdatamanagement_annotateddata")
        cursor.execute(
            "select entity, category, pos_start, pos_end from annotationdatamanagement_entity where record_id=%s" % (
                record_id))
        entitysList = cursor.fetchall()
        sheet.write(item + 1, 0, original_text)
        sheet.write(item + 1, 1, str(entitysList))
    cursor.close()
    conn.close()
    # 返回文件给用户，用户操作浏览器对话框保存文件
    sio = BytesIO()
    wbk.save(sio)
    sio.seek(0)
    # http响应头告知浏览器，返回excel
    # 代码将生成的 Excel 文件写入内存流中，并通过 HttpResponse 对象将该 Excel 文件返回给用户，以供用户保存和下载。
    response = HttpResponse(content_type='application/vnd.ms-excel')
    response['Content-Disposition'] = 'attachment; filename=NER_dataSet.xls'
    # 响应体
    response.write(sio.getvalue())
    return response

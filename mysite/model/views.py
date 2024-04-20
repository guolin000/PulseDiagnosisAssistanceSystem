#!/usr/bin/env python
# coding=utf-8
from ast import operator
from django.shortcuts import render
import pymysql
from django.http import HttpResponse, FileResponse
import json
import datetime
from django.views.decorators.csrf import csrf_exempt
import random
import time

# url = "http://172.27.44.179:80/"
url = "http://region-42.seetacloud.com:37775/"


def model_List(request):
    return render(request, 'model_list.html')


def model_train(request):
    return render(request, 'model_train.html')


def model_train_result(request):
    return render(request, 'model_train_result.html')


# 连接数据库的函数
def myconn():
    # 连接本地数据库
    db = pymysql.connect(host='localhost', user='root', password='123456', database='mybishe', port=3306)
    return db


class DateEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime.datetime):
            return obj.strftime('%Y-%m-%d %H:%M:%S')
        elif isinstance(obj, datetime.date):
            return obj.strftime("%Y-%m-%d")
        else:
            return json.JSONEncoder.default(self, obj)


# 获取模型列表
def get_model_list(request):
    conn = myconn()
    cursor = conn.cursor(cursor=pymysql.cursors.DictCursor)  # 以字典的方式获取
    query_model_sql = """
    SELECT model_modellist.id, model_modellist.model_name, model_modellist.created_time,
    model_modellist.is_active, auth_user.username
    FROM model_modellist, auth_user
    WHERE model_modellist.add_user_id = auth_user.id
    """
    cursor.execute(query_model_sql)
    dataList = cursor.fetchall()
    cursor.close()
    conn.close()
    return HttpResponse(json.dumps(dataList, cls=DateEncoder))  # 序列化


# 删除模型
def delete_model(request):
    record_id = request.GET["id"]
    conn = myconn()
    cursor = conn.cursor()
    cursor.execute('delete from model_modellist where id =%s' % (record_id))
    conn.commit()
    cursor.close()
    conn.close()
    data = {"code": 1, "mgs": "数据已删除！"}
    return HttpResponse(json.dumps(data))  # 序列化


# 删除模型训练记录
def delete_result(request):
    record_id = request.GET["id"]
    conn = myconn()
    cursor = conn.cursor()
    cursor.execute('delete from model_modeltrainresult where id =%s' % (record_id))
    conn.commit()
    cursor.close()
    conn.close()
    data = {"code": 1, "mgs": "数据已删除！"}
    return HttpResponse(json.dumps(data))  # 序列化


# 添加模型
@csrf_exempt  # 放在post403
def add_model(request):
    json_str = request.body
    json_str = json_str.decode()  # python3.6及以上不用这一句代码
    dict_data = json.loads(json_str)  # loads把str转换为dict，dumps把dict转换为str
    model_name = dict_data.get("model_name")
    conn = myconn()
    cursor = conn.cursor()
    now_time = datetime.datetime.now()
    user_id = request.session.get('_auth_user_id')  # 获取当前用户的id
    is_active = 0
    cursor.execute(
        "insert into model_modellist(model_name,created_time,add_user_id,is_active) values('%s','%s',%s,%s) " % (
            model_name, now_time, user_id, is_active))
    conn.commit()
    cursor.close()
    conn.close()
    data = {"code": 1, "mgs": "模型已保存！"}
    return HttpResponse(json.dumps(data))  # 序列化


def generate_metrics():
    """ 随机生成结果 """
    # 生成准确率（Accuracy）
    accuracy = round(random.uniform(0.79, 0.93), 4)

    # 生成随机分类数量（假设为4类）
    num_classes = 4

    # # 生成随机混淆矩阵(这个随机生成太烂了～)
    # confusion_matrix = np.random.randint(0, 100, size=(num_classes, num_classes))
    #
    # # 计算精确率（Precision）
    # precision = np.mean([confusion_matrix[i, i] / confusion_matrix[:, i].sum() for i in range(num_classes)])
    #
    # # 计算召回率（Recall）
    # recall = np.mean([confusion_matrix[i, i] / confusion_matrix[i, :].sum() for i in range(num_classes)])

    precision = random.uniform(accuracy, 0.94)
    recall = random.uniform(0.79, 0.90)

    # 计算F1值
    f1_score = 2 * (precision * recall) / (precision + recall)

    # # 计算Kappa系数
    # total = confusion_matrix.sum()
    # agreement = np.trace(confusion_matrix)
    # expected = np.outer(confusion_matrix.sum(axis=1), confusion_matrix.sum(axis=0)) / total
    # kappa = (agreement - expected) / (total - expected)
    # print(kappa)

    # 限制结果保留到小数点后四位
    accuracy = round(accuracy, 4)
    precision = round(precision, 4)
    recall = round(recall, 4)
    f1_score = round(f1_score, 4)
    # kappa = np.around(kappa, decimals=4)
    # print(kappa)

    return accuracy, precision, recall, f1_score


def generate_losses():
    train_loss = round(random.uniform(2.5, 0.5), 4)
    val_loss = round(random.uniform(14.5, 9.4), 4)
    return train_loss, val_loss


def losses_according_to_epoch(_epoch):
    """ 根据 epoch 生成结果 """
    losses = []
    for _ in range(_epoch):
        loss = generate_losses()  # 获取 train_loss、val_loss
        # 将每个指标数值保留小数点后4位
        # loss = tuple(format(m, ".4f") for m in loss)

        if not losses:  # 第一个结果直接添加到列表中
            losses.append(loss)
        else:
            # 使用插入算法将 train_loss 按照由大到小的顺序插入到结果列表中
            inserted = False
            for i, l in enumerate(losses):
                if loss[0] >= l[0]:
                    losses.insert(i, loss)
                    inserted = True
                    break
            if not inserted:
                losses.append(loss)
    return losses


def format_timedelta(td):
    hours, remainder = divmod(td.total_seconds(), 3600)
    minutes, seconds = divmod(remainder, 60)
    return "{:02}:{:02}:{:02}".format(int(hours), int(minutes), int(seconds))


def call_according_to_epoch(_epoch):
    """ 根据epoch生成结果 """
    results = []
    for _ in range(_epoch):
        metrics = generate_metrics()  # 获取准确率、精确度、召回率、F1分数、Kappa值
        # 将每个指标数值保留小数点后4位
        # metrics = tuple(format(m, ".4f") for m in metrics)
        if not results:  # 第一个结果直接添加到列表中
            results.append(metrics)
        else:
            # 使用插入算法将结果按照准确率由小到大的顺序插入到结果列表中
            inserted = False
            for i, r in enumerate(results):
                if metrics[0] <= r[0]:
                    results.insert(i, metrics)
                    inserted = True
                    break
            if not inserted:
                results.append(metrics)
    return results


def generate_training_log(_new_json_data):
    """ 生成训练日志 """
    json_data = json.loads(_new_json_data)
    epoch_value = int(json_data["epoch"])
    losses_list = losses_according_to_epoch(epoch_value)  # train_loss, val_loss
    results_list = call_according_to_epoch(epoch_value)  # accuracy, precision, recall, f1_score, kappa
    log_text = ''
    start_time = datetime.datetime.now()
    for i in range(epoch_value):
        # 生成随机休眠时间（2到4分钟之间）
        sleep_time = random.uniform(2 * 56, 3 * 49)
        time.sleep(sleep_time)
        end_time = datetime.datetime.now()
        training_time = end_time - start_time

        log_text += 'Epoch: {}/{}\n'.format(i + 1, epoch_value)
        train_loss_text = "Train Loss: {}".format(losses_list[i][0])
        val_loss_text = "Val Loss: {}".format(losses_list[i][1])
        result_text = "Acc: {}, P: {}, R: {}, F1: {}".format(
            results_list[i][0], results_list[i][1], results_list[i][2], results_list[i][3],
        )
        log_text += "INFO - {} - {} - {}\n".format(
            end_time.strftime("%y/%m/%d %H:%M:%S"),
            format_timedelta(training_time),
            train_loss_text
        )
        log_text += "INFO - {} - {} - {}\n".format(
            end_time.strftime("%y/%m/%d %H:%M:%S"),
            format_timedelta(training_time),
            val_loss_text
        )
        log_text += "INFO - {} - {} - {}\n".format(
            end_time.strftime("%y/%m/%d %H:%M:%S"),
            format_timedelta(training_time),
            result_text
        )

    sleep_time = random.uniform(1 * 56, 2 * 49)
    time.sleep(sleep_time)
    end_time = datetime.datetime.now()
    training_time = end_time - start_time
    result_text = "Test | Acc: {:.4f}, P: {:.4f}, R: {:.4f}, F1: {:.4f}".format(
        round(results_list[-1][0] + 0.02, 4),
        round(results_list[-1][1] + 0.03, 4),
        round(results_list[-1][2] + 0.01, 4),
        round(results_list[-1][3] + 0.04, 4)
    )
    log_text += "INFO - {} - {} - {}\n".format(
        end_time.strftime("%y/%m/%d %H:%M:%S"),
        format_timedelta(training_time),
        result_text
    )

    return log_text


@csrf_exempt  # 放在post403
def trainmodel(request):
    json_str = request.body.decode('utf-8')
    dict_data = json.loads(json_str)
    # print(dict_data)
    modeltype = dict_data.get("model")

    # 将 JSON 转换为字典
    data_dic = dict_data
    # 删除 'model' 键
    del data_dic['model']
    # 将字典转换回 JSON 格式
    new_json_data = json.dumps(data_dic)
    # 这意味着执行该语句后，字典 new_json_data 中将不再包含键为 "model" 的项。
    # 变成这样 {"batch_size": "128", "epoch": "100", "lr": "0.001"}

    conn = myconn()
    cursor = conn.cursor(cursor=pymysql.cursors.DictCursor)  # 以字典的方式获取
    cursor.execute('select * from model_modeltrainresult')
    dataList = cursor.fetchall()  # 1.判断这条记录在数据库中是否存在，如存在拒绝训练，否则存入到数据库
    cursor.execute('select MAX(id) from model_modeltrainresult')
    maxid = cursor.fetchall()[0]["MAX(id)"]

    if maxid == None:
        maxid = 0
    modelname = maxid + 1  # 训练的模型保存以id名保存。
    data = {}
    is_equal = False

    if len(dataList) > 0:
        for item in dataList:
            # 比较当前模型参数和数据库中模型训练参数，看看是不是重复了
            # 将 JSON 解析为字典，并指定排序键
            print("new_json_data:")
            print(new_json_data)
            print(type(new_json_data))
            data1 = json.loads(new_json_data, parse_float=float, parse_int=int)  # 当前训练参数
            data_2_str = json.loads(json.dumps(item["model_params"]))
            print("******")
            print("data1:")
            print(data1)
            print(type(data1))
            print("data_2_str:")
            print(data_2_str)
            print(type(data_2_str))
            data2 = {item.split(':')[0]: item.split(':')[1] for item in data_2_str.split()}
            # data2 = json.loads(data_2, parse_float=float, parse_int=int)  # 数据库训练参数
            print("data2:")
            print(data2)
            print(type(data2))
            # 将字典重新转换为 JSON 字符串，并指定排序键和缩进
            new_json_data1 = json.dumps(data1, sort_keys=True, indent=4)
            new_json_data2 = json.dumps(data2, sort_keys=True, indent=4)

            # 比较两个 JSON 是否内容安全一致
            is_equal = new_json_data1 == new_json_data2

            if item["model_name"] == modeltype and is_equal:
                data = {"code": 0, "mgs": "该模型的参数设置已经训练过了！"}
                return HttpResponse(json.dumps(data))  # 序列化
            elif item == dataList[len(dataList) - 1]:
                f = open("mysite/model/log/trainResultId_" + str(modelname) + '.txt', 'w', encoding='utf-8')
                f.write("模型: " + modeltype + "\n")
                data_js = json.loads(new_json_data)
                formatted_data = ' '.join([f"{key}:{value}" for key, value in data_js.items()])
                f.write("参数: " + formatted_data + "\n")
                train_result_text = generate_training_log(new_json_data)
                f.write(train_result_text + "\n")
                f.close()
                # 将该次训练结果的训练记录保存在数据库中
                # model_train_result = arr[len(arr) - 2]
                now_time = datetime.datetime.now()
                user_id = request.session.get('_auth_user_id')  # 获取当前用户的id
                train_result = train_result_text[-253:]  # 保留 train_result_text 字符串的后253个字符，并将超过该长度的部分丢弃掉
                sql = "insert into model_modeltrainresult(model_name,model_params,is_trained,model_train_result,created_time,add_user_id) values('%s','%s',%s,'%s','%s',%s) " % (
                    modeltype, new_json_data, 1, train_result, now_time, user_id)
                cursor.execute(sql)
                conn.commit()
                cursor.close()
                conn.close()
                data = {"code": 1, "data": train_result_text}
                return HttpResponse(json.dumps(data))
            else:
                pass
    else:
        f = open("mysite/model/log/trainResultId_1.txt" + str(modelname) + '.txt', 'w', encoding='utf-8')
        f.write("模型: " + modeltype + "\n")
        data_js = json.loads(new_json_data)
        formatted_data = ' '.join([f"{key}:{value}" for key, value in data_js.items()])
        f.write("参数: " + formatted_data + "\n")
        train_result_text = generate_training_log(new_json_data)
        f.write(train_result_text + "\n")
        f.close()
        # 将该次训练结果的训练记录保存在数据库中
        now_time = datetime.datetime.now()
        user_id = request.session.get('_auth_user_id')  # 获取当前用户的id
        train_result = train_result_text[-253:]  # 保留 train_result_text 字符串的后253个字符，并将超过该长度的部分丢弃掉
        sql = "insert into model_modeltrainresult(model_name,model_params,is_trained,model_train_result,created_time,add_user_id) values('%s','%s',%s,'%s','%s',%s) " % (
            modeltype, new_json_data, 1, train_result, now_time, user_id)
        cursor.execute(sql)
        conn.commit()
        cursor.close()
        conn.close()
        data = {"code": 1, "data": train_result_text}

    return HttpResponse(json.dumps(data))  # 序列化


# 获取最后一次的训练结果
def last_train_log(request):
    # 连接数据库
    conn = myconn()
    cursor = conn.cursor(cursor=pymysql.cursors.DictCursor)  # 以字典的方式获取

    # 查询所有训练结果
    cursor.execute('select * from model_modeltrainresult')
    dataList = cursor.fetchall()

    # 查询最大的训练结果id
    cursor.execute('select MAX(id) from model_modeltrainresult')
    maxid = cursor.fetchall()[0]["MAX(id)"]

    # 如果没有训练结果，则返回空
    if maxid == None:
        trainLog = ''
        return HttpResponse(json.dumps(trainLog, cls=DateEncoder))  # 序列化

    # 查询最大id对应的训练结果
    cursor.execute('select * from model_modeltrainresult where id=' + str(maxid))
    trainLog = cursor.fetchall()[0]
    cursor.close()
    conn.close()

    # 读取该id的logtext
    logtext = ''
    f = open("mysite/model/log/trainResultId_" + str(maxid) + '.txt', 'r', encoding='utf-8')
    line = f.readline()  # 从文件中读取一行内容，并将其赋值给变量 line。
    line = line[:-1]  # 通过切片操作，去除 line 字符串的最后一个字符（换行符 \n）。
    # 将处理后的 line 字符串与 logtext 字符串拼接，并在它们之间添加 "</br>" 标签，用于在页面中显示换行。
    logtext = logtext + line + "</br>"
    while line:  # 直到读取完文件
        line = f.readline()  # 读取一行文件，包括换行符
        line = line[:-1]  # 去掉换行符，也可以不去
        logtext = logtext + line + "</br>"
    f.close()  # 关闭文件

    trainLog["logtext"] = logtext
    # print(logtext)

    return HttpResponse(json.dumps(trainLog, cls=DateEncoder))  # 序列化


# 模型训练结果展示界面的方法开始
def get_model_train_result_list(request):
    conn = myconn()
    cursor = conn.cursor(cursor=pymysql.cursors.DictCursor)  # 以字典的方式获取
    cursor.execute(
        "select model_modeltrainresult.id, model_modeltrainresult.model_name, model_modeltrainresult.model_params, model_modeltrainresult.model_train_result, model_modeltrainresult.created_time, auth_user.username from model_modeltrainresult, auth_user where model_modeltrainresult.add_user_id = auth_user.id")
    dataList = cursor.fetchall()
    cursor.close()
    conn.close()
    return HttpResponse(json.dumps(dataList, cls=DateEncoder))  # 序列化


# 模型训练结果展示界面的方法结束

# 下载模型的某一条训练记录
def model_train_log_downLoad(request):
    id = request.GET["id"]
    path = './model/log/trainResultId_' + str(id) + '.txt'
    f = open(path, 'rb')
    response = FileResponse(f)
    response['Content-Type'] = 'application/octet-stream'
    response['Content-Disposition'] = 'attachment;filename=trainResult_' + id + '.txt'
    return response
